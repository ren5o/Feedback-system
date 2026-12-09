"""Presentation details for restaurant feedback topics.

Restaurant names and active status come from the Topic database table.
"""

CATEGORY_PRESENTATION = {
    "Restaurant Feedback": {
        "icon": "🍽️",
        "description": (
            "Rate the restaurants you have visited and tell us what was good, "
            "what could be better and how we can improve."
        ),
        "topics_label": "RESTAURANTS YOU CAN RATE",
    },
}

DEFAULT_CATEGORY_PRESENTATION = {
    "icon": "💬",
    "description": "Tell us what you think and how we can improve.",
    "topics_label": "TOPICS YOU CAN RATE",
}
