"""Oletusaiheet ja kategoriakohtainen ulkoasu.

Sovellus kerää palautetta vain ravintoloista, joten kategorioita on yksi:
``Restaurant Feedback``. ``FEEDBACK_TOPICS`` on siemenlista: migraatio
``0006_seed_topics`` kopioi siitä oletusravintolat tietokantaan, minkä jälkeen
aiheet luetaan aina tietokannasta (``feedback/topics.py``). Uusia ravintoloita
lisätään ja poistetaan Manage Topics -sivulla, joten lomake, koontinäyttö ja
tulokset pysyvät samoina.
"""

# Ainoa kategoria, jota sovellus tukee. Kaikki aiheet kuuluvat tähän, ja uudet
# aiheet lisätään aina tänne (ks. feedback/topics.py create_topic).
DEFAULT_CATEGORY_NAME = "Restaurant Feedback"

# slug: (category name, topic name)
FEEDBACK_TOPICS = {
    "pippuri-pannu": (DEFAULT_CATEGORY_NAME, "Pippuri & Pannu"),
    "kuulas-kallio": (DEFAULT_CATEGORY_NAME, "Kuulas Kallio"),
    "satamasilta-bistro": (DEFAULT_CATEGORY_NAME, "Satamasilta Bistro"),
    "metsamarja": (DEFAULT_CATEGORY_NAME, "Metsämarja"),
    "kultainen-kettu": (DEFAULT_CATEGORY_NAME, "Kultainen Kettu"),
}

# Category names and the short identifier used by the dashboard links
# (``/feedback/?category=restaurant``) and the template's optgroups.
CATEGORY_SLUGS = {
    DEFAULT_CATEGORY_NAME: "restaurant",
}

# Kategoriat, jotka migraatio lisää tietokantaan ensimmäisellä kerralla.
# Tämän jälkeen tietokanta on totuuden lähde: Manage Topics -sivulla lisätty
# aihe näkyy heti lomakkeessa.
DEFAULT_FEEDBACK_CATEGORIES = (DEFAULT_CATEGORY_NAME,)

# Dashboard card content per category: the icon and the description that tell
# the user what kind of feedback can be given. Categories without an entry use
# ``DEFAULT_CATEGORY_PRESENTATION``.
CATEGORY_PRESENTATION = {
    DEFAULT_CATEGORY_NAME: {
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


def default_topic_seeds():
    """Return ``(category name, topic name, slug)`` for the first migration.

    Only the categories in ``DEFAULT_FEEDBACK_CATEGORIES`` are seeded, so a
    fresh database starts with the same restaurant list the project ships
    with. Everything else is managed on the Manage Topics page afterwards.
    """
    return [
        (category_name, topic_name, slug)
        for slug, (category_name, topic_name) in FEEDBACK_TOPICS.items()
        if category_name in DEFAULT_FEEDBACK_CATEGORIES
    ]
