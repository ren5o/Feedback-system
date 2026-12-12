import re

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.template import Context, Template
from django.test import SimpleTestCase, TestCase
from django.urls import reverse
from django.utils.html import escape

from .constants import default_topic_seeds
from .forms import FeedbackForm
from .models import Category, Feedback, Topic
from .template_tags import static_v
from .topics import create_topic, topic_choices, topic_groups, topic_slugs


class FeedbackStatisticsTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="marko", password="test-pass-123")
        self.other_user = User.objects.create_user(username="other", password="test-pass-123")
        # Oletusravintolat tulevat migraatiosta, joten niitä ei luoda uudelleen.
        self.category, _ = Category.objects.get_or_create(name="Restaurant Feedback")
        self.topic, _ = Topic.objects.get_or_create(
            category=self.category, name="Pippuri & Pannu"
        )

    def topic_stats(self, response, slug):
        """Return the results statistics of one topic."""
        return next(
            topic
            for topic in response.context["results_data"]["topics"]
            if topic["slug"] == slug
        )

    def test_category_name_is_unique(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Category.objects.create(name="Restaurant Feedback")

    def test_topic_name_is_unique_per_category(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Topic.objects.create(category=self.category, name="Pippuri & Pannu")

    def test_new_topic_is_created_in_the_restaurant_category(self):
        # Sovellus kerää palautetta vain ravintoloista, joten uusi aihe päätyy
        # aina ravintolakategoriaan.
        topic = create_topic("Uusi Ravintola")

        self.assertEqual(topic.category.name, "Restaurant Feedback")
        self.assertEqual(topic.slug, "uusi-ravintola")
        self.assertTrue(topic.is_active)

    def test_user_can_submit_once_per_topic(self):
        Feedback.objects.create(user=self.user, topic=self.topic, grade=4)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Feedback.objects.create(user=self.user, topic=self.topic, grade=5)

    def test_different_users_can_submit_to_same_topic(self):
        Feedback.objects.create(user=self.user, topic=self.topic, grade=4)
        Feedback.objects.create(user=self.other_user, topic=self.topic, grade=2)
        self.assertEqual(self.topic.feedbacks.count(), 2)

    def test_results_show_average_and_rating_distribution(self):
        for index, grade in enumerate((1, 2, 3, 4, 5)):
            user = get_user_model().objects.create_user(username=f"user-{index}")
            Feedback.objects.create(user=user, topic=self.topic, grade=grade)

        response = self.client.get(reverse("results"))
        stats = self.topic_stats(response, "pippuri-pannu")
        self.assertEqual(stats["average"], "3.00")
        self.assertEqual(stats["total"], 5)
        self.assertEqual(stats["distribution"], [1, 1, 1, 1, 1])

    def test_empty_topic_has_no_average_and_zero_distribution(self):
        response = self.client.get(reverse("results"))
        stats = self.topic_stats(response, "pippuri-pannu")
        self.assertIsNone(stats["average"])
        self.assertEqual(stats["total"], 0)
        self.assertEqual(stats["distribution"], [0, 0, 0, 0, 0])
        self.assertContains(response, ">No feedback<")

    def test_empty_results_placeholder_is_translated_by_the_language_file(self):
        # Tyhjä keskiarvo näytetään englanninkielisenä käännösavaimena, jonka
        # language.js kääntää valitulle kielelle. Suomea ei siis kirjoiteta
        # suoraan mallipohjaan tai JavaScriptiin, jotta teksti seuraa kieltä.
        response = self.client.get(reverse("results"))

        self.assertContains(response, ">No feedback<")
        self.assertNotContains(response, "Ei palautteita")

        language_js = (
            settings.BASE_DIR / "feedback" / "static" / "js" / "language.js"
        ).read_text(encoding="utf-8")
        self.assertIn('["No feedback", "Ei palautteita"', language_js)

        for relative_path in (
            "templates/feedback/feedback_results.html",
            "static/js/main.js",
        ):
            with self.subTest(source=relative_path):
                source = (settings.BASE_DIR / "feedback" / relative_path).read_text(
                    encoding="utf-8"
                )
                self.assertNotIn("Ei palautteita", source)

    def test_results_filter_offers_the_topics_that_can_be_given(self):
        # Suodattimen vaihtoehdot tulevat samasta lähteestä kuin
        # palautelomakkeen select, joten ne vastaavat annettavissa olevaa
        # palautetta myös tekstin osalta.
        response = self.client.get(reverse("results"))

        self.assertEqual(response.context["topic_groups"], topic_groups())

        for group in topic_groups():
            with self.subTest(optgroup=group["name"]):
                self.assertContains(
                    response, f'<optgroup label="{escape(group["name"])}">'
                )

        for slug, label in topic_choices():
            with self.subTest(slug=slug):
                self.assertContains(
                    response,
                    f'<option value="{escape(slug)}">{escape(label)}</option>',
                )

        # Kategorian nimi näytetään optgroup-otsikkona, ei joka rivillä.
        self.assertNotContains(response, "Restaurant Feedback / Pippuri")

    def test_results_filter_hides_topics_that_cannot_be_given(self):
        removed_topic = Topic.objects.create(
            category=self.category, name="Vanha ravintola", is_active=False
        )
        Feedback.objects.create(user=self.user, topic=removed_topic, grade=2)

        response = self.client.get(reverse("results"))

        self.assertNotContains(response, "Vanha ravintola")
        self.assertEqual(
            [topic["slug"] for topic in response.context["results_data"]["topics"]],
            [slug for slug, _ in topic_choices()],
        )
        # Myöskään poistetun aiheen palaute ei näy tuloksissa.
        self.assertEqual(response.context["results_data"]["feedback"], [])

    def test_results_feedback_carries_the_form_topic_slug(self):
        Feedback.objects.create(user=self.user, topic=self.topic, grade=4)

        response = self.client.get(reverse("results"))
        item = response.context["results_data"]["feedback"][0]

        self.assertEqual(item["topic"], "pippuri-pannu")
        self.assertEqual(item["topic_name"], "Pippuri & Pannu")


class PublicResultsPageTests(TestCase):
    """Tulossivu on julkinen: kuka tahansa voi selata tuloksia ilman kirjautumista."""

    def setUp(self):
        self.url = reverse("results")

    def test_anyone_can_open_the_results_page(self):
        # Kirjautumaton kävijä näkee tulokset ilman ylläpitäjän oikeuksia.
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Feedback Results")
        self.assertIn("results_data", response.context)

    def test_navigation_marks_results_instead_of_admin_as_the_current_page(self):
        response = self.client.get(self.url)

        self.assertContains(
            response,
            f'<a class="active" href="{self.url}" aria-current="page">Results</a>',
        )
        self.assertNotContains(
            response, f'class="active" href="{reverse("admin_dashboard")}"'
        )

    def test_results_page_does_not_look_like_an_admin_page(self):
        response = self.client.get(self.url)

        self.assertNotContains(response, "ADMINISTRATION")
        self.assertNotContains(response, "Back to Admin")
        self.assertContains(response, "PUBLIC RESULTS")
        self.assertContains(response, 'aria-label="Main navigation"')
        self.assertContains(response, reverse("dashboard"))

    def test_results_page_texts_have_translations(self):
        # Sivun tekstit käännetään JavaScriptissä, joten jokaisella uudella
        # tekstillä täytyy olla käännösavain language.js:ssä.
        language_js = (
            settings.BASE_DIR / "feedback" / "static" / "js" / "language.js"
        ).read_text(encoding="utf-8")

        # `results`-avain on jokaisessa kuudessa kielessä (valikon Results-linkki).
        self.assertEqual(language_js.count('results: "'), 6)

        for text in ("PUBLIC RESULTS", "← Back to Feedback"):
            with self.subTest(text=text):
                self.assertIn(f'["{text}"', language_js)

    def test_old_staff_results_url_redirects_to_the_public_page(self):
        response = self.client.get("/staff/results/")

        self.assertRedirects(response, self.url, status_code=301)

    def test_public_pages_link_to_the_results_page(self):
        for url_name in ("home", "about", "dashboard"):
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))
                self.assertContains(response, f'href="{self.url}"')

    def test_feedback_page_links_to_the_results_page(self):
        self.client.force_login(
            get_user_model().objects.create_user(username="results-viewer")
        )

        response = self.client.get(reverse("feedback"))

        self.assertContains(response, f'href="{self.url}"')


class FeedbackSavingTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="marko", password="test-pass-123"
        )
        self.other_user = get_user_model().objects.create_user(
            username="other", password="test-pass-123"
        )
        self.url = reverse("feedback")
        self.payload = {
            "topic": "pippuri-pannu",
            "rating": "4",
            "good": "  Friendly staff  ",
            "bad": "  Slow service  ",
            "ideas": "  Add a lunch menu  ",
        }

    def test_form_requires_login(self):
        response = self.client.get(self.url)
        self.assertRedirects(response, f"{reverse('login')}?next={self.url}")

    def test_anonymous_post_is_not_saved(self):
        response = self.client.post(self.url, self.payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Feedback.objects.count(), 0)

    def test_logged_in_user_is_recorded_as_the_author(self):
        self.client.force_login(self.user)
        response = self.client.post(self.url, self.payload)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Feedback saved successfully.")
        self.assertContains(response, "Giving feedback as")
        self.assertContains(response, "marko")

        feedback = Feedback.objects.get()
        self.assertEqual(feedback.user, self.user)
        self.assertEqual(feedback.grade, 4)
        self.assertEqual(feedback.good, "Friendly staff")
        self.assertEqual(feedback.bad, "Slow service")
        self.assertEqual(feedback.ideas, "Add a lunch menu")
        self.assertEqual(feedback.topic.name, "Pippuri & Pannu")
        self.assertEqual(feedback.topic.category.name, "Restaurant Feedback")
        self.assertTrue(feedback.topic.is_active)

    def test_successful_submission_shows_a_confirmation_dialog(self):
        self.client.force_login(self.user)
        response = self.client.post(self.url, self.payload)

        # Vahvistus näytetään koko näkymän ilmoituksena, ei pelkkänä
        # rivinä lomakkeen alla.
        self.assertContains(response, "data-success-dialog")
        self.assertContains(response, 'role="dialog"')
        self.assertContains(response, "Thank you for your feedback!")
        self.assertContains(response, "Feedback saved successfully.")
        self.assertContains(response, "Pippuri &amp; Pannu")
        self.assertContains(response, "4 / 5")
        self.assertContains(
            response, 'class="feedback-success-star filled"', count=4
        )
        self.assertContains(response, reverse("results"))
        self.assertContains(
            response, f"{reverse('feedback')}?topic=pippuri-pannu"
        )

    def test_confirmation_dialog_is_not_shown_before_submitting(self):
        self.client.force_login(self.user)
        response = self.client.get(self.url)

        self.assertNotContains(response, "data-success-dialog")
        self.assertNotContains(response, "Thank you for your feedback!")

    def test_updating_feedback_shows_the_update_confirmation(self):
        self.client.force_login(self.user)
        self.client.post(self.url, self.payload)

        response = self.client.post(self.url, {**self.payload, "rating": "2"})

        # Päivitys kiittää palautteesta samalla otsikolla kuin uusi palaute.
        self.assertContains(response, "Thank you for your feedback!")
        self.assertContains(
            response, "Thanks! Your earlier feedback for this topic was updated."
        )
        self.assertNotContains(response, "Feedback updated!")
        self.assertContains(
            response, 'class="feedback-success-star filled"', count=2
        )

    def test_text_fields_may_be_left_empty(self):
        self.client.force_login(self.user)
        response = self.client.post(
            self.url, {"topic": "kuulas-kallio", "rating": "5"}
        )

        self.assertEqual(response.status_code, 200)
        feedback = Feedback.objects.get()
        self.assertEqual(feedback.good, "")
        self.assertEqual(feedback.bad, "")
        self.assertEqual(feedback.ideas, "")

    def test_rating_must_be_between_one_and_five(self):
        self.client.force_login(self.user)

        for rating in ("0", "6", "-1", "four"):
            with self.subTest(rating=rating):
                response = self.client.post(
                    self.url, {**self.payload, "rating": rating}
                )
                self.assertIn("rating", response.context["form"].errors)

        self.assertEqual(Feedback.objects.count(), 0)

    def test_missing_rating_is_rejected(self):
        self.client.force_login(self.user)
        payload = dict(self.payload)
        payload.pop("rating")

        response = self.client.post(self.url, payload)

        self.assertIn("rating", response.context["form"].errors)
        self.assertEqual(Feedback.objects.count(), 0)

    def test_unknown_topic_is_rejected(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.url, {**self.payload, "topic": "not-a-real-topic"}
        )

        self.assertIn("topic", response.context["form"].errors)
        self.assertEqual(Feedback.objects.count(), 0)

    def test_submitted_values_are_kept_after_a_validation_error(self):
        self.client.force_login(self.user)

        response = self.client.post(self.url, {**self.payload, "rating": "9"})

        self.assertEqual(response.context["form"]["good"].value(), "  Friendly staff  ")
        self.assertEqual(response.context["form"]["rating"].value(), "9")

    def test_submitting_again_updates_the_existing_feedback(self):
        self.client.force_login(self.user)
        self.client.post(self.url, self.payload)

        response = self.client.post(
            self.url, {**self.payload, "rating": "2", "good": "Updated text"}
        )

        self.assertContains(
            response, "Thanks! Your earlier feedback for this topic was updated."
        )
        self.assertEqual(Feedback.objects.count(), 1)

        feedback = Feedback.objects.get()
        self.assertEqual(feedback.user, self.user)
        self.assertEqual(feedback.grade, 2)
        self.assertEqual(feedback.good, "Updated text")

    def test_other_users_feedback_is_not_changed(self):
        self.client.force_login(self.user)
        self.client.post(self.url, self.payload)

        self.client.force_login(self.other_user)
        self.client.post(self.url, {**self.payload, "rating": "5"})

        self.assertEqual(Feedback.objects.count(), 2)
        self.assertEqual(Feedback.objects.get(user=self.user).grade, 4)
        self.assertEqual(Feedback.objects.get(user=self.other_user).grade, 5)

    def test_form_lists_the_configured_topics(self):
        self.client.force_login(self.user)
        response = self.client.get(self.url)

        self.assertEqual(
            response.content.decode().count('type="radio" name="rating"'), 5
        )

        self.assertContains(response, 'value="pippuri-pannu"')
        self.assertContains(response, "Pippuri &amp; Pannu")
        self.assertNotContains(response, 'value="course-content"')

    def test_login_redirects_back_to_the_feedback_form(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "marko",
                "password": "test-pass-123",
                "next": self.url,
            },
        )

        self.assertRedirects(response, self.url)

    def test_login_ignores_external_next_addresses(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "marko",
                "password": "test-pass-123",
                "next": "https://example.com/",
            },
        )

        self.assertRedirects(response, reverse("home"))


class LoginRedirectTests(TestCase):
    """Kirjautumisen jälkeen käyttäjä ohjataan oikeaan näkymään.

    Ylläpitäjän piti aiemmin etsiä Admin-linkki itse, minkä vuoksi
    kirjautuminen näytti epäonnistuneen: sivusto avasi etusivun, vaikka
    käyttäjällä oli ylläpito-oikeudet.
    """

    def setUp(self):
        User = get_user_model()
        self.staff = User.objects.create_user(
            username="paivi", password="test-pass-123", is_staff=True
        )
        self.member = User.objects.create_user(
            username="mikko", password="test-pass-123"
        )

    def test_staff_login_opens_the_admin_dashboard(self):
        response = self.client.post(
            reverse("login"),
            {"username": "paivi", "password": "test-pass-123"},
        )

        self.assertRedirects(response, reverse("admin_dashboard"))

    def test_staff_login_still_returns_to_the_requested_page(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "paivi",
                "password": "test-pass-123",
                "next": reverse("manage_topics"),
            },
        )

        self.assertRedirects(response, reverse("manage_topics"))

    def test_member_login_opens_the_feedback_page(self):
        response = self.client.post(
            reverse("login"),
            {"username": "mikko", "password": "test-pass-123"},
        )

        self.assertRedirects(response, reverse("home"))

    def test_logged_in_staff_is_sent_to_the_admin_dashboard(self):
        self.client.force_login(self.staff)

        response = self.client.get(reverse("login"))

        self.assertRedirects(response, reverse("admin_dashboard"))

    def test_logged_in_member_is_sent_to_the_dashboard(self):
        self.client.force_login(self.member)

        response = self.client.get(reverse("login"))

        self.assertRedirects(response, reverse("dashboard"))

    def test_wrong_password_shows_an_error_instead_of_redirecting(self):
        response = self.client.post(
            reverse("login"),
            {"username": "paivi", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Invalid username or password.")


class AdminDashboardTests(TestCase):
    """The admin dashboard must show the feedback that was actually saved."""

    def setUp(self):
        # Ylläpidon koontinäyttö vaatii is_staff-oikeuden (staff_required).
        self.user = get_user_model().objects.create_user(
            username="marko", password="test-pass-123", is_staff=True
        )
        self.other_user = get_user_model().objects.create_user(
            username="other", password="test-pass-123"
        )
        self.category, _ = Category.objects.get_or_create(name="Restaurant Feedback")
        self.topic, _ = Topic.objects.get_or_create(
            category=self.category, name="Pippuri & Pannu"
        )
        self.url = reverse("admin_dashboard")
        self.client.force_login(self.user)

    def test_recent_feedback_table_lists_saved_feedback(self):
        Feedback.objects.create(
            user=self.user,
            topic=self.topic,
            grade=4,
            good="Friendly staff",
            bad="Slow service",
            ideas="Add a lunch menu",
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Restaurant Feedback / Pippuri &amp; Pannu")
        self.assertContains(response, "★ 4/5")
        self.assertContains(
            response, "Friendly staff · Slow service · Add a lunch menu"
        )
        self.assertEqual(response.context["total_feedback"], 1)
        self.assertEqual(response.context["average_grade"], 4.0)
        self.assertEqual(
            response.context["active_topics"],
            Topic.objects.filter(is_active=True).count(),
        )

    def test_feedback_submitted_with_the_form_appears_on_the_dashboard(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse("feedback"),
            {"topic": "pippuri-pannu", "rating": "5", "good": "Fresh bread"},
        )
        response = self.client.get(self.url)

        self.assertContains(response, "Fresh bread")
        self.assertContains(response, "★ 5/5")
        self.assertEqual(response.context["total_feedback"], 1)

    def test_dashboard_shows_an_empty_state_without_feedback(self):
        response = self.client.get(self.url)

        self.assertContains(response, "No feedback has been submitted yet.")
        self.assertEqual(response.context["total_feedback"], 0)
        self.assertIsNone(response.context["average_grade"])

    def test_latest_feedback_is_listed_first(self):
        older = Feedback.objects.create(
            user=self.user, topic=self.topic, grade=3, good="Older feedback"
        )
        newer_topic, _ = Topic.objects.get_or_create(
            category=self.category, name="Kuulas Kallio"
        )
        newer = Feedback.objects.create(
            user=self.other_user, topic=newer_topic, grade=5, good="Newer feedback"
        )

        response = self.client.get(self.url)

        self.assertEqual(
            [item.pk for item in response.context["feedback_items"]],
            [newer.pk, older.pk],
        )

    def test_only_the_ten_latest_entries_are_listed(self):
        for index in range(12):
            user = get_user_model().objects.create_user(username=f"user-{index}")
            Feedback.objects.create(user=user, topic=self.topic, grade=3)

        response = self.client.get(self.url)

        self.assertEqual(len(response.context["feedback_items"]), 10)

    def test_inactive_topics_are_not_counted_in_the_statistics(self):
        inactive = Topic.objects.create(
            category=self.category, name="Closed Kitchen", is_active=False
        )

        response = self.client.get(self.url)

        self.assertEqual(
            response.context["active_topics"],
            Topic.objects.filter(is_active=True).count(),
        )
        self.assertEqual(
            response.context["active_topics"], Topic.objects.count() - 1
        )
        self.assertFalse(inactive.is_active)

    def test_comment_combines_written_answers(self):
        feedback = Feedback.objects.create(
            user=self.user,
            topic=self.topic,
            grade=4,
            good="  Good   food  ",
            bad="",
            ideas="More vegan\noptions",
        )

        self.assertEqual(feedback.comment, "Good food · More vegan options")

    def test_dashboard_offers_a_delete_button_for_each_feedback(self):
        feedback = Feedback.objects.create(
            user=self.user, topic=self.topic, grade=4
        )

        response = self.client.get(self.url)

        self.assertContains(response, f'name="feedback_id" value="{feedback.pk}"')
        self.assertContains(response, 'name="action" value="delete_feedback"')
        self.assertContains(response, "Delete")

    def test_delete_button_asks_for_confirmation(self):
        # Vahvistuskysymys on data-confirm-attribuutissa: main.js näyttää sen
        # ennen lähetystä ja language.js kääntää sen valitulle kielelle.
        Feedback.objects.create(user=self.user, topic=self.topic, grade=4)

        response = self.client.get(self.url)

        self.assertContains(
            response, 'data-confirm="Delete this feedback permanently?"'
        )

    def test_feedback_can_be_deleted_from_the_dashboard(self):
        feedback = Feedback.objects.create(
            user=self.user, topic=self.topic, grade=4, good="Removed feedback"
        )

        response = self.client.post(
            self.url,
            {"action": "delete_feedback", "feedback_id": feedback.pk},
        )

        self.assertContains(response, "Feedback deleted successfully.")
        self.assertFalse(Feedback.objects.filter(pk=feedback.pk).exists())
        # Poisto näkyy heti taulukossa ja tilastoissa.
        self.assertEqual(response.context["total_feedback"], 0)
        self.assertIsNone(response.context["average_grade"])
        self.assertNotContains(response, "Removed feedback")

    def test_deleting_feedback_keeps_its_topic(self):
        feedback = Feedback.objects.create(
            user=self.user, topic=self.topic, grade=3
        )

        self.client.post(
            self.url,
            {"action": "delete_feedback", "feedback_id": feedback.pk},
        )

        self.assertTrue(Topic.objects.filter(pk=self.topic.pk).exists())

    def test_feedback_is_deleted_only_with_post(self):
        feedback = Feedback.objects.create(
            user=self.user, topic=self.topic, grade=4
        )

        self.client.get(
            self.url,
            {"action": "delete_feedback", "feedback_id": feedback.pk},
        )

        self.assertTrue(Feedback.objects.filter(pk=feedback.pk).exists())

    def test_unknown_feedback_cannot_be_deleted(self):
        response = self.client.post(
            self.url,
            {"action": "delete_feedback", "feedback_id": 9999},
        )

        self.assertContains(response, "The feedback was not found.")

    def test_non_numeric_feedback_id_is_handled_as_not_found(self):
        # Manipuloitu lomake ei saa kaataa näkymää, vaan sama virheilmoitus
        # kuin tuntemattomalla tunnisteella.
        response = self.client.post(
            self.url,
            {"action": "delete_feedback", "feedback_id": "abc"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The feedback was not found.")

    def test_unicode_numeric_feedback_id_is_handled_as_not_found(self):
        # str.isdigit() hyväksyy myös yläindeksin ², jota int() ei osaa
        # muuntaa. Muunnos on tehtävä try/exceptilla, jotta manipuloitu
        # lomake ei kaada näkymää.
        response = self.client.post(
            self.url,
            {"action": "delete_feedback", "feedback_id": "\u00b2"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The feedback was not found.")

    def test_admin_texts_have_translations(self):
        # Uudet tekstit käännetään JavaScriptissä, joten jokaisella
        # näkyvällä tekstillä täytyy olla käännösavain language.js:ssä.
        language_js = (
            settings.BASE_DIR / "feedback" / "static" / "js" / "language.js"
        ).read_text(encoding="utf-8")

        for text in (
            "Recent Feedback",
            "No feedback has been submitted yet.",
            "Delete",
            "Delete this feedback permanently?",
            "Feedback deleted successfully.",
            "The feedback was not found.",
        ):
            with self.subTest(text=text):
                self.assertIn(f'["{text}"', language_js)

        # Vahvistuskysymykset käännetään myös, joten data-confirm on mukana
        # käännettävien attribuuttien listassa.
        self.assertIn('"data-confirm"', language_js)


class ManageTopicsTests(TestCase):
    """Manage Topics -sivu lisää ja poistaa aiheet, joita lomake tarjoaa."""

    def setUp(self):
        # Aiheiden hallinta vaatii is_staff-oikeuden (staff_required).
        self.user = get_user_model().objects.create_user(
            username="marko", password="test-pass-123", is_staff=True
        )
        self.url = reverse("manage_topics")
        self.client.force_login(self.user)

    def test_page_lists_every_topic_with_status_and_feedback_count(self):
        topic = Topic.objects.get(slug="pippuri-pannu")
        Feedback.objects.create(user=self.user, topic=topic, grade=4)
        Topic.objects.filter(slug="kuulas-kallio").update(is_active=False)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        rows = {item.slug: item for item in response.context["topics"]}

        self.assertEqual(
            set(rows), set(Topic.objects.values_list("slug", flat=True))
        )
        self.assertEqual(rows["pippuri-pannu"].feedback_count, 1)
        self.assertEqual(rows["kuulas-kallio"].feedback_count, 0)
        self.assertTrue(rows["pippuri-pannu"].is_active)
        self.assertFalse(rows["kuulas-kallio"].is_active)
        self.assertEqual(response.context["total_topics"], len(rows))
        self.assertContains(response, f"{len(rows)} Restaurants")
        self.assertContains(response, "Pippuri &amp; Pannu")

    def test_topic_added_on_the_page_is_offered_by_the_feedback_form(self):
        response = self.client.post(
            self.url,
            {"action": "add", "name": "Uusi Ravintola"},
        )

        self.assertContains(response, "Topic added successfully.")

        topic = Topic.objects.get(name="Uusi Ravintola")
        self.assertEqual(topic.slug, "uusi-ravintola")
        self.assertEqual(topic.category.name, "Restaurant Feedback")
        self.assertTrue(topic.is_active)
        self.assertIn(("uusi-ravintola", "Uusi Ravintola"), topic_choices())

        self.client.force_login(self.user)
        self.assertContains(
            self.client.get(reverse("feedback")), 'value="uusi-ravintola"'
        )

    def test_added_topic_is_always_restaurant_feedback(self):
        # Lomake ei enää tarjoa kategoriavalintaa, ja lähetetyt
        # kategoria-arvot jätetään huomiotta.
        self.client.post(
            self.url,
            {
                "action": "add",
                "name": "Uusi Ravintola",
                "category": "Website Feedback",
                "new_category": "Course Feedback",
            },
        )

        topic = Topic.objects.get(name="Uusi Ravintola")
        self.assertEqual(topic.category.name, "Restaurant Feedback")
        self.assertEqual(
            list(Category.objects.values_list("name", flat=True)),
            ["Restaurant Feedback"],
        )
        self.assertEqual(
            [group["name"] for group in topic_groups()], ["Restaurant Feedback"]
        )

    def test_duplicate_topic_name_is_rejected(self):
        response = self.client.post(
            self.url,
            {"action": "add", "name": "pippuri & pannu"},
        )

        self.assertContains(response, "A topic with this name already exists.")
        self.assertEqual(
            Topic.objects.filter(name__iexact="Pippuri & Pannu").count(), 1
        )

    def test_topic_name_is_required(self):
        response = self.client.post(
            self.url,
            {"action": "add", "name": "   "},
        )

        self.assertContains(response, "Please fill in all required fields.")
        self.assertEqual(len(topic_choices()), len(default_topic_seeds()))

    def test_removed_topic_is_hidden_but_keeps_its_feedback(self):
        topic = Topic.objects.get(slug="pippuri-pannu")
        Feedback.objects.create(user=self.user, topic=topic, grade=4)

        response = self.client.post(
            self.url, {"action": "remove", "topic_id": topic.pk}
        )

        self.assertContains(response, "Topic deactivated successfully.")

        topic.refresh_from_db()
        self.assertFalse(topic.is_active)
        self.assertNotIn("pippuri-pannu", [slug for slug, _ in topic_choices()])
        self.assertEqual(Feedback.objects.filter(topic=topic).count(), 1)
        # Aihe jää luetteloon, jotta sen voi palauttaa myöhemmin.
        self.assertIn(topic, response.context["topics"])

    def test_removed_topic_disappears_from_the_form_and_results(self):
        topic = Topic.objects.get(slug="kuulas-kallio")
        self.client.post(self.url, {"action": "remove", "topic_id": topic.pk})

        self.client.force_login(self.user)
        self.assertNotContains(
            self.client.get(reverse("feedback")), 'value="kuulas-kallio"'
        )

        results = self.client.get(reverse("results"))
        self.assertNotIn(
            "kuulas-kallio",
            [item["slug"] for item in results.context["results_data"]["topics"]],
        )

    def test_removed_topic_can_be_restored(self):
        topic = Topic.objects.get(slug="pippuri-pannu")
        self.client.post(self.url, {"action": "remove", "topic_id": topic.pk})

        response = self.client.post(
            self.url, {"action": "restore", "topic_id": topic.pk}
        )

        self.assertContains(response, "Topic activated successfully.")

        topic.refresh_from_db()
        self.assertTrue(topic.is_active)
        self.assertIn("pippuri-pannu", [slug for slug, _ in topic_choices()])

    def test_toggle_buttons_use_clear_wording(self):
        # Käytöstä poistaminen ja käyttöönotto eivät poista mitään pysyvästi,
        # joten painikkeet eivät käytä sanoja Remove/Restore Delete-painikkeen
        # vieressä.
        topic = Topic.objects.get(slug="pippuri-pannu")

        response = self.client.get(self.url)
        self.assertContains(response, "Deactivate")
        self.assertNotContains(response, "Remove")
        self.assertNotContains(response, "Restore")

        self.client.post(self.url, {"action": "remove", "topic_id": topic.pk})

        response = self.client.get(self.url)
        self.assertContains(response, "Activate")
        self.assertNotContains(response, "Restore")

    def test_unknown_topic_cannot_be_changed(self):
        response = self.client.post(
            self.url, {"action": "remove", "topic_id": 9999}
        )

        self.assertContains(response, "The topic was not found.")
        self.assertEqual(Topic.objects.filter(is_active=False).count(), 0)

    def test_delete_button_asks_for_confirmation(self):
        # Vahvistuskysymys on data-confirm-attribuutissa, jonka main.js näyttää
        # ennen lähetystä ja language.js kääntää valitulle kielelle.
        response = self.client.get(self.url)

        self.assertContains(
            response,
            'data-confirm="Delete this restaurant and all of its feedback '
            'permanently?"',
        )

    def test_topic_can_be_deleted_permanently(self):
        topic = Topic.objects.get(slug="pippuri-pannu")

        response = self.client.post(
            self.url, {"action": "delete", "topic_id": topic.pk}
        )

        self.assertContains(response, "Topic deleted permanently.")
        self.assertFalse(Topic.objects.filter(pk=topic.pk).exists())
        self.assertNotIn("pippuri-pannu", [slug for slug, _ in topic_choices()])
        self.assertEqual(len(response.context["topics"]), len(topic_choices()))

    def test_deleting_a_topic_deletes_its_feedback(self):
        # Pysyvä poisto poistaa myös palautteet, koska palaute kuuluu aina
        # johonkin aiheeseen (kuten Django adminissa).
        topic = Topic.objects.get(slug="pippuri-pannu")
        Feedback.objects.create(user=self.user, topic=topic, grade=4)

        self.client.post(self.url, {"action": "delete", "topic_id": topic.pk})

        self.assertEqual(Feedback.objects.filter(topic_id=topic.pk).count(), 0)

    def test_topic_is_deleted_only_with_post(self):
        topic = Topic.objects.get(slug="pippuri-pannu")

        self.client.get(self.url, {"action": "delete", "topic_id": topic.pk})

        self.assertTrue(Topic.objects.filter(pk=topic.pk).exists())

    def test_unknown_topic_cannot_be_deleted(self):
        response = self.client.post(
            self.url, {"action": "delete", "topic_id": 9999}
        )

        self.assertContains(response, "The topic was not found.")

    def test_non_numeric_topic_id_is_handled_as_not_found(self):
        # Manipuloitu lomake ei saa kaataa näkymää, vaan sama virheilmoitus
        # kuin tuntemattomalla tunnisteella.
        response = self.client.post(
            self.url, {"action": "delete", "topic_id": "abc"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The topic was not found.")

    def test_unicode_numeric_topic_id_is_handled_as_not_found(self):
        # Sama tarkistus kuin palautteen poistossa: str.isdigit() hyväksyy
        # yläindeksin ², jota int() ei osaa muuntaa, joten tunniste täytyy
        # muuntaa try/exceptilla eikä näkymä saa kaatua.
        response = self.client.post(
            self.url, {"action": "delete", "topic_id": "\u00b2"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The topic was not found.")

    def test_page_texts_have_translations(self):
        # Uudet näkyvät tekstit käännetään JavaScriptissä, joten jokaisella
        # tekstillä täytyy olla käännösavain language.js:ssä.
        language_js = (
            settings.BASE_DIR / "feedback" / "static" / "js" / "language.js"
        ).read_text(encoding="utf-8")

        for text in (
            "These are the restaurants the feedback form currently offers.",
            "Add New Restaurant",
            "Restaurants you add here appear in the feedback form immediately.",
            (
                "Deactivate a restaurant to hide it from the feedback form. "
                "Its feedback is kept and the restaurant can be activated "
                "again at any time."
            ),
            "Restaurant Name",
            "Enter restaurant name",
            "Add Restaurant",
            "Existing Restaurants",
            "Restaurants",
            "Deactivate",
            "Activate",
            "Hides the restaurant from the feedback form. Its feedback is kept.",
            "Shows the restaurant in the feedback form again.",
            "Actions",
            "Delete",
            "Delete removes the restaurant from the database together with all of its feedback.",
            "Delete this restaurant and all of its feedback permanently?",
            "Topic deleted permanently.",
        ):
            with self.subTest(text=text):
                self.assertIn(f'["{text}"', language_js)


class FeedbackTopicTests(TestCase):
    """Lomake, koontinäyttö ja tulokset käyttävät samoja tietokanta-aiheita."""

    def test_default_topics_are_seeded(self):
        seeded = {slug for _, _, slug in default_topic_seeds()}

        self.assertEqual(
            set(Topic.objects.values_list("slug", flat=True)), seeded
        )
        self.assertEqual(
            [category.name for category in Category.objects.all()],
            ["Restaurant Feedback"],
        )

    def test_form_offers_every_active_topic(self):
        expected = list(
            Topic.objects.filter(is_active=True)
            .order_by("category__name", "name")
            .values_list("slug", flat=True)
        )

        self.assertEqual(
            [slug for slug, _ in FeedbackForm().fields["topic"].choices], expected
        )

    def test_topic_groups_use_category_slugs_and_contain_topics(self):
        groups = topic_groups()

        self.assertEqual([group["slug"] for group in groups], ["restaurant"])
        self.assertTrue(all(group["topics"] for group in groups))
        self.assertTrue(all(group["icon"] for group in groups))
        self.assertTrue(all(group["description"] for group in groups))
        self.assertTrue(all(group["topics_label"] for group in groups))

    def test_only_restaurant_feedback_topics_exist(self):
        # Sovelluksessa on vain ravintolapalautetta: ei kursseja, verkkosivua
        # eikä tapahtumia.
        self.assertEqual(
            list(Category.objects.values_list("name", flat=True)),
            ["Restaurant Feedback"],
        )
        self.assertFalse(
            Topic.objects.exclude(category__name="Restaurant Feedback").exists()
        )
        self.assertEqual(
            [group["slug"] for group in topic_groups()], ["restaurant"]
        )

    def test_pages_do_not_offer_other_feedback_categories(self):
        # Ylläpidon sivut vaativat is_staff-oikeuden, joten sivukierros
        # testataan ylläpitäjänä.
        self.client.force_login(
            get_user_model().objects.create_user(username="viewer", is_staff=True)
        )

        for url_name in ("dashboard", "feedback", "results", "manage_topics"):
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)

                for text in (
                    "Website Feedback",
                    "Course Feedback",
                    "Event Feedback",
                    "Accessibility",
                ):
                    self.assertNotContains(response, text)

    def test_language_file_has_no_removed_category_texts(self):
        language_js = (
            settings.BASE_DIR / "feedback" / "static" / "js" / "language.js"
        ).read_text(encoding="utf-8")

        for text in (
            "Website Feedback",
            "Course Feedback",
            "Event Feedback",
            "Accessibility",
        ):
            with self.subTest(text=text):
                self.assertNotIn(f'["{text}"', language_js)

    def test_topic_slugs_map_topics_back_to_the_form_slugs(self):
        self.assertEqual(
            topic_slugs(),
            {
                (topic.category.name, topic.name): topic.slug
                for topic in Topic.objects.filter(is_active=True).select_related(
                    "category"
                )
            },
        )

    def test_dashboard_lists_the_categories_that_can_be_given_feedback(self):
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["topic_groups"], topic_groups())
        self.assertContains(response, "Restaurant Feedback")

        for group in topic_groups():
            self.assertContains(response, group["topics_label"])

            # Kortin aiheet linkittyvät suoraan lomakkeeseen slug-tunnisteella.
            for topic in group["topics"]:
                self.assertContains(
                    response, f"{reverse('feedback')}?topic={topic['slug']}"
                )

        # Staattiset tiedostot versioidaan, jotta selain ei käytä vanhaa CSS:ää.
        self.assertContains(response, "css/style.css?v=")
        self.assertContains(response, "css/improvements.css?v=")

    def test_dashboard_hides_categories_without_active_topics(self):
        Topic.objects.filter(category__name="Restaurant Feedback").update(
            is_active=False
        )

        response = self.client.get(reverse("dashboard"))

        self.assertNotContains(response, "Restaurant Feedback")

    def test_dashboard_card_texts_have_translations(self):
        # Korttien tekstit käännetään JavaScriptissä, joten jokaisella
        # näkyvällä tekstillä täytyy olla käännösavain language.js:ssä.
        language_js = (
            settings.BASE_DIR / "feedback" / "static" / "js" / "language.js"
        ).read_text(encoding="utf-8")

        for group in topic_groups():
            for text in (group["name"], group["description"], group["topics_label"]):
                with self.subTest(text=text):
                    self.assertIn(f'["{text}"', language_js)

    def test_every_form_choice_maps_to_an_active_topic(self):
        for slug, label in FeedbackForm().fields["topic"].choices:
            with self.subTest(slug=slug):
                topic = Topic.objects.get(slug=slug)
                self.assertTrue(topic.is_active)
                self.assertEqual(topic.name, label)


class LogoutTests(TestCase):
    def setUp(self):
        # Ylläpitäjän sivut vaativat is_staff-oikeuden, joten sivukierros
        # testataan ylläpitäjänä.
        self.user = get_user_model().objects.create_user(
            username="marko", password="test-pass-123", is_staff=True
        )

    def test_logout_requires_post(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("logout"))

        self.assertEqual(response.status_code, 405)
        self.assertIn("_auth_user_id", self.client.session)

    def test_logout_via_post_ends_the_session(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertRedirects(
            self.client.get(reverse("feedback")),
            f"{reverse('login')}?next={reverse('feedback')}",
        )

    def test_logged_in_pages_offer_a_logout_post_form(self):
        self.client.force_login(self.user)

        for url_name in (
            "home",
            "about",
            "dashboard",
            "feedback",
            "admin_dashboard",
            "manage_topics",
            "results",
        ):
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, f'action="{reverse("logout")}"')


class HeaderAuthControlsTests(TestCase):
    """Jokaisen sivun ylätunnisteessa on kirjautumis- tai uloskirjautumispainike."""

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="marko", password="test-pass-123", is_staff=True
        )

    def test_anonymous_pages_offer_login_and_register(self):
        pages = (
            "home",
            "about",
            "dashboard",
            "results",
            "login",
            "register",
        )

        for url_name in pages:
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'class="auth-actions"')
                self.assertContains(
                    response,
                    f'<a href="{reverse("login")}" class="btn btn-outline">Log In</a>',
                )
                self.assertContains(
                    response,
                    f'<a href="{reverse("register")}" class="btn btn-light">Register</a>',
                )
                # Kirjautumaton ei saa nähdä uloskirjautumispainiketta edes
                # silloin, kun sivu näytetään ilman istuntoa.
                self.assertNotContains(response, "Log Out")

    def test_every_page_uses_the_shared_header_markup(self):
        """Ylätunniste on kaikilla sivuilla sama, joten myös mitoitus on sama.

        About-sivulla oli aiemmin oma ylätunnisteen rakenne, jonka vuoksi
        painikkeet ja kielivalitsin skaalautuivat eri tavalla kuin muilla
        sivuilla. Siksi sivu ei saa enää käyttää omia ylätunnisteluokkia.
        Kielivalitsin rakennetaan language.js:ssä, joten sitä ei kirjoiteta
        käsin yhdellekään sivulle.
        """
        pages = (
            "home",
            "about",
            "dashboard",
            "results",
            "login",
            "register",
        )

        for url_name in pages:
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, '<header class="site-header wrap">')
                self.assertNotContains(response, "about-site-header")
                self.assertNotContains(response, "about-header-top")
                self.assertNotContains(response, 'class="language-switcher"')
                self.assertNotContains(response, 'class="language-option"')

    def header_order(self, url_name):
        """Palauttaa yhden sivun ylätunnisteen luokat dokumenttijärjestyksessä."""
        html = self.client.get(reverse(url_name)).content.decode()
        header = re.search(r"<header.*?</header>", html, re.S).group(0)

        return re.findall(
            r'class="(brand|mobile-toggle|nav-links|auth-actions|theme-toggle)"',
            header,
        )

    def test_header_elements_are_in_the_same_order_on_every_page(self):
        """Ylätunnisteen osat ovat samassa järjestyksessä kaikilla sivuilla.

        ``.site-header`` on leveällä näytöllä flex-rivi, joten elementtien
        järjestys ratkaisee, missä navigaatio ja painikkeet näkyvät. About-
        sivulla navigaatio oli kirjautumispainikkeiden jälkeen, jolloin
        ylätunniste näytti erilaiselta kuin muilla sivuilla.
        """
        pages = (
            "home",
            "about",
            "dashboard",
            "results",
            "login",
            "register",
        )
        expected_order = self.header_order("home")

        self.assertTrue(expected_order)
        for url_name in pages:
            with self.subTest(page=url_name):
                self.assertEqual(self.header_order(url_name), expected_order)

        # Ylläpitäjän sivuilla on sama järjestys, vaikka navigaatiossa on
        # kaksi linkkiä enemmän kuin muilla sivuilla.
        self.client.force_login(self.user)
        for url_name in ("admin_dashboard", "manage_topics", "dashboard"):
            with self.subTest(page=url_name, role="staff"):
                self.assertEqual(self.header_order(url_name), expected_order)

    def nav_links(self, url_name):
        """Palauttaa yhden sivun navigaatiolinkkien tekstit järjestyksessä."""
        html = self.client.get(reverse(url_name)).content.decode()
        header = re.search(r"<header.*?</header>", html, re.S).group(0)
        nav = re.search(r'<nav[^>]*class="nav-links".*?</nav>', header, re.S).group(0)

        return re.findall(r">\s*([^<>]+?)\s*</a>", nav)

    def test_every_page_lists_the_same_navigation_links(self):
        """Navigaatiossa on samat linkit joka sivulla, myös ylläpitäjänä.

        About-sivun navigaatio poikkesi muista sivuista, joten ylätunniste
        näytti erilaiselta. Ylläpitäjälle navigaatioon lisätään Admin- ja
        Manage Topics -linkit, mutta lisäys tehdään samaan kohtaan kaikilla
        sivuilla.
        """
        pages = ("home", "about", "dashboard", "results", "login", "register")
        expected_guest = ["Home", "About", "Feedback", "Results"]

        self.assertEqual(self.nav_links("home"), expected_guest)
        for url_name in pages:
            with self.subTest(page=url_name):
                self.assertEqual(self.nav_links(url_name), expected_guest)

        self.client.force_login(self.user)
        expected_staff = [
            "Home",
            "About",
            "Feedback",
            "Admin",
            "Manage Topics",
            "Results",
        ]
        for url_name in (
            "home",
            "about",
            "dashboard",
            "results",
            "admin_dashboard",
            "manage_topics",
        ):
            with self.subTest(page=url_name, role="staff"):
                self.assertEqual(self.nav_links(url_name), expected_staff)

    def test_about_page_reuses_the_shared_page_layout(self):
        """About käyttää samaa sisältörakennetta kuin muut sivut.

        Sivulla oli aiemmin omat säiliö- ja otsikkoluokat
        (about-container, about-header), joiden vuoksi sisällön leveys,
        otsikkokoko ja välistys skaalautuivat eri tavalla kuin muilla
        sivuilla. Siksi sivun tulee käyttää samoja luokkia kuin muutkin.
        """
        response = self.client.get(reverse("about"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="dashboard-container wrap"')
        self.assertContains(response, 'class="dashboard-header"')
        self.assertContains(response, 'class="dashboard-label"')
        self.assertNotContains(response, 'class="about-container')
        self.assertNotContains(response, 'class="about-header')

    def test_logged_in_pages_offer_a_logout_button(self):
        pages = (
            "home",
            "about",
            "dashboard",
            "feedback",
            "admin_dashboard",
            "manage_topics",
            "results",
        )

        self.client.force_login(self.user)

        for url_name in pages:
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'class="auth-actions"')
                self.assertContains(
                    response, 'class="btn btn-outline">Log Out</button>'
                )
                self.assertNotContains(
                    response,
                    f'<a href="{reverse("login")}" class="btn btn-outline">Log In</a>',
                )


class StaticVersionTagTests(SimpleTestCase):
    def test_static_v_appends_modification_time_as_version(self):
        url = static_v("css/improvements.css")

        self.assertTrue(url.startswith(settings.STATIC_URL))
        self.assertRegex(url, r"\?v=\d+$")

    def test_unknown_static_file_keeps_plain_url(self):
        self.assertEqual(
            static_v("css/does-not-exist.css"),
            f"{settings.STATIC_URL}css/does-not-exist.css",
        )

    def test_library_is_usable_in_templates(self):
        rendered = Template(
            "{% load static_version %}{% static_v 'css/improvements.css' %}"
        ).render(Context())

        self.assertRegex(rendered, r"\?v=\d+$")


class AdminAccessTests(TestCase):
    """Ylläpidon sivut vaativat is_staff-oikeuden; tulokset ovat julkisia."""

    def setUp(self):
        User = get_user_model()
        self.member = User.objects.create_user(
            username="member", password="test-pass-123"
        )
        self.staff = User.objects.create_user(
            username="staff", password="test-pass-123", is_staff=True
        )
        self.protected = ("admin_dashboard", "manage_topics")

    def test_anonymous_user_is_redirected_to_login(self):
        for url_name in self.protected:
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))

                self.assertRedirects(
                    response,
                    f"{reverse('login')}?next={reverse(url_name)}",
                )

    def test_member_without_staff_rights_is_redirected_to_login(self):
        self.client.force_login(self.member)

        for url_name in self.protected:
            with self.subTest(page=url_name):
                response = self.client.get(reverse(url_name))

                # Kirjautunut mutta ei-ylläpitäjä ohjataan kirjautumissivulle.
                # Sivua ei seurata, koska login-näkymä ohjaa kirjautuneen
                # käyttäjän edelleen koontinäytölle.
                self.assertEqual(response.status_code, 302)
                self.assertEqual(
                    response.url,
                    f"{reverse('login')}?next={reverse(url_name)}",
                )

    def test_staff_user_can_open_the_admin_pages(self):
        self.client.force_login(self.staff)

        for url_name in self.protected:
            with self.subTest(page=url_name):
                self.assertEqual(
                    self.client.get(reverse(url_name)).status_code, 200
                )

    def test_results_page_is_public_for_every_visitor(self):
        self.assertEqual(self.client.get(reverse("results")).status_code, 200)

        self.client.force_login(self.member)
        self.assertEqual(self.client.get(reverse("results")).status_code, 200)

    def test_admin_link_is_only_shown_to_staff_users(self):
        admin_url = f'href="{reverse("admin_dashboard")}"'

        # Etusivun päävalikko näyttää Admin-linkin vain ylläpitäjälle.
        self.assertNotContains(self.client.get(reverse("home")), admin_url)

        self.client.force_login(self.member)
        self.assertNotContains(self.client.get(reverse("home")), admin_url)

        self.client.force_login(self.staff)
        self.assertContains(self.client.get(reverse("home")), admin_url)

    def test_manage_topics_link_is_shown_on_every_page_to_staff_users(self):
        manage_url = f'href="{reverse("manage_topics")}"'
        public_pages = ("home", "about", "dashboard", "results")

        # Kirjautumaton käyttäjä näkee tavallisen valikon ilman
        # ylläpidon linkkejä myös kirjautumis- ja rekisteröitymissivulla.
        for url_name in public_pages + ("login", "register"):
            with self.subTest(page=url_name, user="anonymous"):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, manage_url)

        # Tavallinen kirjautunut käyttäjä ei näe ylläpidon linkkiä.
        self.client.force_login(self.member)
        for url_name in public_pages + ("feedback",):
            with self.subTest(page=url_name, user="member"):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, manage_url)

        # Ylläpitäjälle Manage Topics näkyy jokaisella sivulla, jonka hän
        # voi avata, ei vain admin- tai results-sivulla.
        self.client.force_login(self.staff)
        for url_name in public_pages + ("feedback",) + self.protected:
            with self.subTest(page=url_name, user="staff"):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, manage_url)

    def test_deleting_requires_staff_rights(self):
        # Tavallinen käyttäjä ei voi poistaa aiheita eikä palautteita, vaikka
        # lähettäisi POST-pyynnön suoraan.
        topic = Topic.objects.get(slug="pippuri-pannu")
        feedback = Feedback.objects.create(
            user=self.member, topic=topic, grade=2
        )

        self.client.force_login(self.member)

        for url_name, payload in (
            ("manage_topics", {"action": "delete", "topic_id": topic.pk}),
            (
                "admin_dashboard",
                {"action": "delete_feedback", "feedback_id": feedback.pk},
            ),
        ):
            with self.subTest(page=url_name):
                response = self.client.post(reverse(url_name), payload)

                self.assertEqual(response.status_code, 302)
                self.assertEqual(
                    response.url,
                    f"{reverse('login')}?next={reverse(url_name)}",
                )

        self.assertTrue(Topic.objects.filter(pk=topic.pk).exists())
        self.assertTrue(Feedback.objects.filter(pk=feedback.pk).exists())


class SeedRestaurantsCommandTests(TestCase):
    """`seed_restaurants` varmistaa oletusravintolat eikä riko olemassa olevia."""

    def test_command_is_idempotent_and_keeps_the_five_names(self):
        call_command("seed_restaurants", verbosity=0)
        call_command("seed_restaurants", verbosity=0)

        names = set(
            Topic.objects.filter(category__name="Restaurant Feedback")
            .values_list("name", flat=True)
        )

        self.assertEqual(len(names), 5)
        self.assertIn("Metsämarja", names)
