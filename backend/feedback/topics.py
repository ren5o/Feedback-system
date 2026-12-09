"""Tietokannasta luettavat palautekohteet.

Palautelomake, käyttäjän koontinäyttö, tulossivu ja ylläpidon sivut lukevat
aiheet täältä. Koska kaikki käyttävät samoja funktioita, Manage Topics -sivulla
lisätty tai poistettu aihe näkyy heti jokaisella sivulla: lomake tarjoaa vain
aktiiviset aiheet eikä sivulla voi olla aiheita, joista ei voi antaa palautetta.
"""

from django.utils.text import slugify

from .constants import (
    CATEGORY_PRESENTATION,
    CATEGORY_SLUGS,
    DEFAULT_CATEGORY_NAME,
    DEFAULT_CATEGORY_PRESENTATION,
)
from .models import Category, Topic


def category_slug(name):
    """Return the short identifier used by the dashboard links."""
    return CATEGORY_SLUGS.get(name) or slugify(name) or "category"


def category_presentation(name):
    """Return the icon, description and list label for a category card."""
    return CATEGORY_PRESENTATION.get(name, DEFAULT_CATEGORY_PRESENTATION)


def active_topics():
    """Return the topics the feedback form currently offers."""
    return (
        Topic.objects.filter(is_active=True)
        .select_related("category")
        .order_by("category__name", "name")
    )


def topic_groups():
    """Return the active topics grouped by category for ``<optgroup>``.

    Every group also carries the ``slug``, ``icon``, ``description`` and
    ``topics_label`` used by the dashboard cards, so the dashboard lists
    exactly the categories that can be given feedback for.
    """
    groups = {}

    for topic in active_topics():
        category_name = topic.category.name
        group = groups.get(category_name)

        if group is None:
            group = groups[category_name] = {
                "name": category_name,
                "slug": category_slug(category_name),
                **category_presentation(category_name),
                "topics": [],
            }

        group["topics"].append(
            {"id": topic.pk, "slug": topic.slug, "name": topic.name}
        )

    return list(groups.values())


def topic_slugs():
    """Return ``{(category name, topic name): slug}`` for the active topics.

    The results view stores the topic as a database row, so it uses this map to
    turn the saved ``(category, topic)`` pair back into the slug the feedback
    form uses. That way the results filter lists exactly the topics that can be
    given feedback for right now.
    """
    return {
        (group["name"], topic["name"]): topic["slug"]
        for group in topic_groups()
        for topic in group["topics"]
    }


def topic_choices():
    """Return ``(slug, label)`` pairs for the form's topic field."""
    return [
        (topic["slug"], topic["name"])
        for group in topic_groups()
        for topic in group["topics"]
    ]


def create_topic(name):
    """Create a restaurant topic and return it.

    Sovellus kerää palautetta vain ravintoloista, joten uusi aihe lisätään aina
    ``Restaurant Feedback`` -kategoriaan. Kategoria luodaan, jos sitä ei vielä
    ole (esim. tyhjä tietokanta ilman migraatioita).
    """
    category, _ = Category.objects.get_or_create(name=DEFAULT_CATEGORY_NAME)
    return Topic.objects.create(category=category, name=name)
