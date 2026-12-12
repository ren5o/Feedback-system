# Aiheille lisätään slug, jota palautelomake käyttää option-arvona.

from django.db import migrations, models
from django.utils.text import slugify


def fill_slugs(apps, schema_editor):
    """Give every existing topic a unique slug based on its name."""
    Topic = apps.get_model("feedback", "Topic")
    used = set()

    for topic in Topic.objects.order_by("id"):
        base = slugify(topic.name) or "topic"
        slug = base
        index = 2

        while slug in used:
            slug = f"{base}-{index}"
            index += 1

        used.add(slug)

        if topic.slug != slug:
            Topic.objects.filter(pk=topic.pk).update(slug=slug)


class Migration(migrations.Migration):

    dependencies = [
        ('feedback', '0004_alter_feedback_options'),
    ]

    operations = [
        migrations.AddField(
            model_name='topic',
            name='slug',
            field=models.SlugField(blank=True, default='', max_length=120),
        ),
        migrations.RunPython(fill_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='topic',
            name='slug',
            field=models.SlugField(blank=True, max_length=120, unique=True),
        ),
    ]
