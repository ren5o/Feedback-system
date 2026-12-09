from django import forms
from django.db import transaction

from .models import Feedback, Topic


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
        self.fields["topic"].choices = [
            (str(topic.pk), topic.name)
            for topic in Topic.objects.filter(
                is_active=True, category__name="Restaurant Feedback"
            ).order_by("name")
        ]

    def topic_details(self):
        """Return the validated active topic selected by its database id."""
        return Topic.objects.get(pk=self.cleaned_data["topic"], is_active=True,
                                 category__name="Restaurant Feedback")

    @transaction.atomic
    def save(self, user):
        """Store the feedback for ``user`` and return ``(feedback, created)``.

        ``user`` is passed in explicitly instead of being read from the
        request, so a different login/account implementation can supply the
        account later without changing this form. The feedback author is
        always the user who is logged in when the form is submitted.
        """
        topic = self.topic_details()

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
