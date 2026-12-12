# Oletusaiheet tietokantaan, jotta tyhjä tietokanta toimii heti.
# Tämän jälkeen aiheet luetaan tietokannasta ja niitä hallitaan Manage Topics
# -sivulla (feedback/views.py).

from django.db import migrations

from feedback.constants import default_topic_seeds


def seed_topics(apps, schema_editor):
    """Create the default categories and topics that are still missing."""
    Category = apps.get_model("feedback", "Category")
    Topic = apps.get_model("feedback", "Topic")

    for category_name, topic_name, slug in default_topic_seeds():
        category, _ = Category.objects.get_or_create(name=category_name)

        if Topic.objects.filter(slug=slug).exists():
            continue

        Topic.objects.get_or_create(
            category=category,
            name=topic_name,
            defaults={"slug": slug, "is_active": True},
        )


class Migration(migrations.Migration):

    dependencies = [
        ('feedback', '0005_topic_slug'),
    ]

    operations = [
        migrations.RunPython(seed_topics, migrations.RunPython.noop),
    ]
