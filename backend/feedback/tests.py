from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Category, Feedback, Topic


class FeedbackFlowTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="member", password="long-test-password")
        self.staff = User.objects.create_user(username="staff", password="long-test-password", is_staff=True)
        self.category, _ = Category.objects.get_or_create(name="Restaurant Feedback")
        self.topic, _ = Topic.objects.get_or_create(category=self.category, name="Pippuri & Pannu")

    def payload(self, **extra):
        return {"topic": str(self.topic.pk), "rating": "4", "good": "Good", "bad": "Bad", "ideas": "Improve", **extra}

    def test_registration_success_and_invalid_password(self):
        response = self.client.post(reverse("register"), {"username": "newuser", "password": "LongPass-919!", "confirm_password": "LongPass-919!"})
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(get_user_model().objects.filter(username="newuser").exists())
        response = self.client.post(reverse("register"), {"username": "baduser", "password": "x", "confirm_password": "no"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(get_user_model().objects.filter(username="baduser").exists())

    def test_login_and_post_logout(self):
        response = self.client.post(reverse("login"), {"username": "member", "password": "long-test-password"})
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)
        self.client.post(reverse("logout"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_anonymous_cannot_submit_and_member_can(self):
        self.client.post(reverse("feedback"), self.payload())
        self.assertEqual(Feedback.objects.count(), 0)
        self.client.force_login(self.user)
        response = self.client.post(reverse("feedback"), self.payload())
        self.assertContains(response, "Feedback saved successfully")
        record = Feedback.objects.get()
        self.assertEqual(record.user, self.user)
        self.assertEqual(record.topic, self.topic)
        self.assertEqual((record.good, record.bad, record.ideas), ("Good", "Bad", "Improve"))

    def test_rating_and_topic_validation(self):
        self.client.force_login(self.user)
        for rating in ("0", "6", "2.5", "bad"):
            response = self.client.post(reverse("feedback"), self.payload(rating=rating))
            self.assertIn("rating", response.context["form"].errors)
        response = self.client.post(reverse("feedback"), self.payload(topic="999999"))
        self.assertIn("topic", response.context["form"].errors)
        self.topic.is_active = False
        self.topic.save()
        response = self.client.post(reverse("feedback"), self.payload())
        self.assertIn("topic", response.context["form"].errors)
        self.assertEqual(Feedback.objects.count(), 0)

    def test_new_active_topic_appears_and_inactive_does_not(self):
        extra = Topic.objects.create(category=self.category, name="New Bistro")
        inactive = Topic.objects.create(category=self.category, name="Closed Place", is_active=False)
        self.client.force_login(self.user)
        response = self.client.get(reverse("feedback"))
        self.assertContains(response, f'<option value="{extra.pk}"')
        self.assertNotContains(response, f'<option value="{inactive.pk}"')
        self.assertContains(self.client.get(reverse("dashboard")), "New Bistro")

    def test_resubmission_updates_same_user_only(self):
        self.client.force_login(self.user)
        self.client.post(reverse("feedback"), self.payload())
        self.client.post(reverse("feedback"), self.payload(rating="2", good="Updated"))
        self.assertEqual(Feedback.objects.filter(user=self.user, topic=self.topic).count(), 1)
        self.assertEqual(Feedback.objects.get(user=self.user).good, "Updated")
        self.client.force_login(self.staff)
        self.client.post(reverse("feedback"), self.payload(rating="5"))
        self.assertEqual(Feedback.objects.count(), 2)
        self.assertEqual(Feedback.objects.get(user=self.user).grade, 2)

    def test_staff_routes_require_staff_and_hide_results(self):
        protected = ("admin_dashboard", "manage_topics", "results")
        for name in protected:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 302)
        self.client.force_login(self.user)
        for name in protected:
            self.assertEqual(self.client.get(reverse(name)).status_code, 302)
        self.assertNotContains(self.client.get(reverse("dashboard")), "Admin")
        self.client.force_login(self.staff)
        for name in protected:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_statistics_and_comments_match_selected_topic(self):
        for grade in (1, 3, 5):
            user = get_user_model().objects.create_user(username=f"u{grade}", password="password-1234")
            Feedback.objects.create(user=user, topic=self.topic, grade=grade, good="good text", bad="bad text", ideas="idea text")
        self.client.force_login(self.staff)
        response = self.client.get(reverse("results"))
        stats = next(row for row in response.context["results_data"]["topics"] if row["id"] == self.topic.pk)
        self.assertEqual(stats["average"], "3.00")
        self.assertEqual(stats["distribution"], [1, 0, 1, 0, 1])
        self.assertEqual(len([f for f in response.context["results_data"]["feedback"] if f["topic"] == self.topic.pk]), 3)

    def test_admin_dashboard_empty_database_state(self):
        self.client.force_login(self.staff)
        response = self.client.get(reverse("admin_dashboard"))
        self.assertEqual(response.context["feedback_count"], 0)
        self.assertIsNone(response.context["average_grade"])
        self.assertContains(response, "No feedback has been submitted")

    def test_seed_command_is_idempotent_and_preserves_five_names(self):
        call_command("seed_restaurants", verbosity=0)
        call_command("seed_restaurants", verbosity=0)
        names = set(Topic.objects.filter(category=self.category).values_list("name", flat=True))
        self.assertEqual(len(names), 5)
        self.assertIn("Mets\u00e4marja", names)
