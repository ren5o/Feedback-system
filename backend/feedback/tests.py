from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Category, Feedback, Topic


class FeedbackStatisticsTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="marko", password="test-pass-123")
        self.other_user = User.objects.create_user(username="other", password="test-pass-123")
        self.category = Category.objects.create(name="Courses")
        self.topic = Topic.objects.create(category=self.category, name="Content")

    def test_category_name_is_unique(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Category.objects.create(name="Courses")

    def test_topic_name_is_unique_per_category(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Topic.objects.create(category=self.category, name="Content")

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
