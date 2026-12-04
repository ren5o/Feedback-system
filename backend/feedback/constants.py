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


def topic_groups(categories=VISIBLE_FEEDBACK_CATEGORIES):
    """Return the visible topics grouped by category for ``<optgroup>``."""
    category_names = dict.fromkeys(
        category_name for category_name, _ in FEEDBACK_TOPICS.values()
    )

    return [
        {
            "name": category_name,
            "slug": CATEGORY_SLUGS.get(
                category_name, category_name.split()[0].lower()
            ),
            "topics": [
                {"slug": slug, "name": topic_name}
                for slug, (name, topic_name) in FEEDBACK_TOPICS.items()
                if name == category_name
            ],
        }
        for category_name in category_names
        if category_name in categories
    ]


def topic_choices(categories=VISIBLE_FEEDBACK_CATEGORIES):
    """Return ``(slug, label)`` pairs for the form's topic field."""
    return [
        (topic["slug"], topic["name"])
        for group in topic_groups(categories)
        for topic in group["topics"]
    ]
