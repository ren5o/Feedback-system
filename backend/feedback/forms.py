from django import forms
from django.db import transaction

from .constants import FEEDBACK_TOPICS, topic_choices
from .models import Category, Feedback, Topic


class FeedbackForm(forms.Form):
    """Validate and save one feedback entry.

    The form keeps the names used by the HTML form (``rating``, ``good``,
    ``bad`` and ``ideas``) separate from the model, so the database layout
    can change without touching the template.
    """

    topic = forms.ChoiceField(
        choices=(),
        error_messages={
            "required": "Please select a feedback topic.",
            "invalid_choice": "Please select a valid feedback topic.",
        },
    )
    rating = forms.IntegerField(
        min_value=1,
        max_value=5,
        error_messages={
            "required": "Please select a rating from 1 to 5.",
            "invalid": "The rating must be a whole number from 1 to 5.",
            "min_value": "The rating must be between 1 and 5.",
            "max_value": "The rating must be between 1 and 5.",
        },
    )
    good = forms.CharField(required=False, strip=True)
    bad = forms.CharField(required=False, strip=True)
    ideas = forms.CharField(required=False, strip=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Choices are set here so constants.py stays the single source of truth.
        self.fields["topic"].choices = topic_choices()

    def topic_details(self):
        """Return the ``(category name, topic name)`` for the selected slug."""
        return FEEDBACK_TOPICS[self.cleaned_data["topic"]]

    @transaction.atomic
    def save(self, user):
        """Store the feedback for ``user`` and return ``(feedback, created)``.

        ``user`` is passed in explicitly instead of being read from the
        request, so a different login/account implementation can supply the
        account later without changing this form. The feedback author is
        always the user who is logged in when the form is submitted.
        """
        category_name, topic_name = self.topic_details()
        category, _ = Category.objects.get_or_create(name=category_name)
        topic, _ = Topic.objects.get_or_create(
            category=category,
            name=topic_name,
            defaults={"is_active": True},
        )

        return Feedback.objects.update_or_create(
            user=user,
            topic=topic,
            defaults={
                "grade": self.cleaned_data["rating"],
                "good": self.cleaned_data["good"],
                "bad": self.cleaned_data["bad"],
                "ideas": self.cleaned_data["ideas"],
            },
        )
