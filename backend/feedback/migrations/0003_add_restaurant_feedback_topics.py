from django.db import migrations


RESTAURANT_TOPICS = (
    "Pippuri & Pannu",
    "Kuulas Kallio",
    "Satamasilta Bistro",
    "Metsämarja",
    "Kultainen Kettu",
)


def add_restaurant_topics(apps, schema_editor):
    Category = apps.get_model("feedback", "Category")
    Topic = apps.get_model("feedback", "Topic")
    database = schema_editor.connection.alias

    category, _ = Category.objects.using(database).get_or_create(
        name="Restaurant Feedback"
    )
    for name in RESTAURANT_TOPICS:
        Topic.objects.using(database).get_or_create(
            category=category,
            name=name,
            defaults={"is_active": True},
        )


class Migration(migrations.Migration):

    dependencies = [
        ("feedback", "0002_alter_category_options_and_more"),
    ]

    operations = [
        migrations.RunPython(add_restaurant_topics, migrations.RunPython.noop),
    ]
