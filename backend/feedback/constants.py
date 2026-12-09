"""Shared feedback topic configuration.

The slugs in ``FEEDBACK_TOPICS`` are used both as the feedback form's
``<option>`` values and as the lookup key when the feedback is saved, so the
form, the database and the templates always use the same topic names.
"""

# slug: (category name, topic name)
FEEDBACK_TOPICS = {
    "course-content": ("Course Feedback", "Course Content"),
    "teaching-quality": ("Course Feedback", "Teaching Quality"),
    "learning-materials": ("Course Feedback", "Learning Materials"),
    "assignments-exams": ("Course Feedback", "Assignments and Exams"),
    "course-organization": ("Course Feedback", "Course Organization"),
    "website-design": ("Website Feedback", "Website Design"),
    "navigation": ("Website Feedback", "Navigation"),
    "website-performance": ("Website Feedback", "Website Performance"),
    "accessibility": ("Website Feedback", "Accessibility"),
    "technical-issues": ("Website Feedback", "Technical Issues"),
    "event-organization": ("Event Feedback", "Event Organization"),
    "event-content": ("Event Feedback", "Event Content"),
    "speakers-presentations": ("Event Feedback", "Speakers and Presentations"),
    "event-facilities": ("Event Feedback", "Event Facilities"),
    "overall-experience": ("Event Feedback", "Overall Experience"),
    "pippuri-pannu": ("Restaurant Feedback", "Pippuri & Pannu"),
    "kuulas-kallio": ("Restaurant Feedback", "Kuulas Kallio"),
    "satamasilta-bistro": ("Restaurant Feedback", "Satamasilta Bistro"),
    "metsamarja": ("Restaurant Feedback", "Metsämarja"),
    "kultainen-kettu": ("Restaurant Feedback", "Kultainen Kettu"),
}

# Category names and the short identifier used by the dashboard links
# (``/feedback/?category=restaurant``) and the template's optgroups.
CATEGORY_SLUGS = {
    "Course Feedback": "course",
    "Website Feedback": "website",
    "Event Feedback": "event",
    "Restaurant Feedback": "restaurant",
}

# Only the restaurant topics are shown in the feedback form for now.
# Add another category name here to offer more topics without touching
# the templates or the view.
VISIBLE_FEEDBACK_CATEGORIES = ("Restaurant Feedback",)

# Dashboard card content per category: the icon and the description that tell
# the user what kind of feedback can be given. Categories without an entry use
# ``DEFAULT_CATEGORY_PRESENTATION``.
CATEGORY_PRESENTATION = {
    "Restaurant Feedback": {
        "icon": "🍽️",
        "description": (
            "Rate the restaurants you have visited and tell us what was good, "
            "what could be better and how we can improve."
        ),
        "topics_label": "RESTAURANTS YOU CAN RATE",
    },
    "Course Feedback": {
        "icon": "📚",
        "description": (
            "Share your thoughts about courses, teaching and learning "
            "experiences."
        ),
        "topics_label": "COURSES YOU CAN RATE",
    },
    "Website Feedback": {
        "icon": "💻",
        "description": "Tell us what you think about the website and its usability.",
        "topics_label": "TOPICS YOU CAN RATE",
    },
    "Event Feedback": {
        "icon": "🗓️",
        "description": "Rate your experience and suggest improvements for future events.",
        "topics_label": "EVENTS YOU CAN RATE",
    },
}

DEFAULT_CATEGORY_PRESENTATION = {
    "icon": "💬",
    "description": "Tell us what you think and how we can improve.",
    "topics_label": "TOPICS YOU CAN RATE",
}


def topic_groups(categories=VISIBLE_FEEDBACK_CATEGORIES):
    """Return the visible topics grouped by category for ``<optgroup>``.

    Every group also carries the ``icon``, ``description`` and
    ``topics_label`` used by the dashboard cards, so the dashboard lists
    exactly the categories that can be given feedback for.
    """
    return [
        {
            "name": category_name,
            "slug": CATEGORY_SLUGS.get(
                category_name, category_name.split()[0].lower()
            ),
            **CATEGORY_PRESENTATION.get(
                category_name, DEFAULT_CATEGORY_PRESENTATION
            ),
            "topics": [
                {"slug": slug, "name": topic_name}
                for slug, (name, topic_name) in FEEDBACK_TOPICS.items()
                if name == category_name
            ],
        }
        for category_name in dict.fromkeys(
            name for name, _ in FEEDBACK_TOPICS.values()
        )
        if category_name in categories
    ]


def topic_choices(categories=VISIBLE_FEEDBACK_CATEGORIES):
    """Return ``(slug, label)`` pairs for the form's topic field."""
    return [
        (topic["slug"], topic["name"])
        for group in topic_groups(categories)
        for topic in group["topics"]
    ]
