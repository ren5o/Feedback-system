# Palautejärjestelmä kerää palautetta vain ravintoloista, joten tämä migraatio
# poistaa tietokannasta muut kategoriat ja niiden aiheet (esim. Website Feedback
# ja sen Accessibility-aiheen).
#
# Poisto on pysyvä: myös poistettaviin aiheisiin liittyvät palautteet poistetaan,
# koska palaute kuuluu aina johonkin aiheeseen. Ravintoloiden palautteisiin
# migraatio ei koske.

from django.db import migrations

RESTAURANT_CATEGORY = "Restaurant Feedback"


def keep_restaurant_topics_only(apps, schema_editor):
    """Delete every category and topic that is not restaurant feedback."""
    Category = apps.get_model("feedback", "Category")
    Topic = apps.get_model("feedback", "Topic")
    Feedback = apps.get_model("feedback", "Feedback")

    restaurant, _ = Category.objects.get_or_create(name=RESTAURANT_CATEGORY)

    other_topics = Topic.objects.exclude(category=restaurant)
    Feedback.objects.filter(topic__in=other_topics).delete()
    other_topics.delete()
    Category.objects.exclude(pk=restaurant.pk).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('feedback', '0005_seed_topics'),
    ]

    operations = [
        migrations.RunPython(
            keep_restaurant_topics_only, migrations.RunPython.noop
        ),
    ]
