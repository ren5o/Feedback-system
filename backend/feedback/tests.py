from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.template import Context, Template
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .constants import (
    FEEDBACK_TOPICS,
    VISIBLE_FEEDBACK_CATEGORIES,
    topic_choices,
    topic_groups,
)
from .forms import FeedbackForm
from .models import Category, Feedback, Topic
from .template_tags import static_v


class FeedbackStatisticsTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="marko", password="test-pass-123")
        self.other_user = User.objects.create_user(username="other", password="test-pass-123")
        self.category = Category.objects.create(name="Restaurant Feedback")
        self.topic = Topic.objects.create(category=self.category, name="Pippuri & Pannu")

    def test_category_name_is_unique(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Category.objects.create(name="Restaurant Feedback")

    def test_topic_name_is_unique_per_category(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Topic.objects.create(category=self.category, name="Pippuri & Pannu")

    def test_topic_name_can_exist_in_another_category(self):
        other_category = Category.objects.create(name="Events")
        other_topic = Topic.objects.create(category=other_category, name="Content")
        self.assertNotEqual(other_topic.category, self.topic.category)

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
        stats = response.context["results_data"]["topics"][0]
        self.assertEqual(stats["average"], "3.00")
        self.assertEqual(stats["total"], 5)
        self.assertEqual(stats["distribution"], [1, 1, 1, 1, 1])

    def test_empty_topic_has_no_average_and_zero_distribution(self):
        response = self.client.get(reverse("results"))
        stats = response.context["results_data"]["topics"][0]
        self.assertIsNone(stats["average"])
        self.assertEqual(stats["total"], 0)
        self.assertEqual(stats["distribution"], [0, 0, 0, 0, 0])
        self.assertContains(response, "Ei palautteita")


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
            response, "Your earlier feedback for this topic was updated."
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


class FeedbackTopicConfigTests(SimpleTestCase):
    def test_only_visible_categories_are_offered_in_the_form(self):
        expected = [
            slug
            for slug, (category_name, _) in FEEDBACK_TOPICS.items()
            if category_name in VISIBLE_FEEDBACK_CATEGORIES
        ]

        self.assertEqual([slug for slug, _ in topic_choices()], expected)

    def test_topic_groups_use_category_slugs_and_contain_topics(self):
        groups = topic_groups()

        self.assertEqual([group["slug"] for group in groups], ["restaurant"])
        self.assertTrue(all(group["topics"] for group in groups))
        self.assertTrue(all(group["icon"] for group in groups))
        self.assertTrue(all(group["description"] for group in groups))
        self.assertTrue(all(group["topics_label"] for group in groups))

    def test_dashboard_lists_only_categories_that_can_be_given_feedback(self):
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["topic_groups"], topic_groups())
        self.assertContains(response, "Restaurant Feedback")

        for group in topic_groups():
            self.assertContains(response, group["topics_label"])

        self.assertContains(response, f"{reverse('feedback')}?category=restaurant")

        # Staattiset tiedostot versioidaan, jotta selain ei käytä vanhaa CSS:ää.
        self.assertContains(response, "css/style.css?v=")
        self.assertContains(response, "css/improvements.css?v=")

        for hidden_category in (
            "Course Feedback",
            "Website Feedback",
            "Event Feedback",
        ):
            with self.subTest(category=hidden_category):
                self.assertNotContains(response, hidden_category)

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

    def test_every_form_choice_maps_to_a_category_and_topic(self):
        for slug, label in FeedbackForm().fields["topic"].choices:
            with self.subTest(slug=slug):
                self.assertIn(slug, FEEDBACK_TOPICS)
                self.assertEqual(FEEDBACK_TOPICS[slug][1], label)


class LogoutTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="marko", password="test-pass-123"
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
