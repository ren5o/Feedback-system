from django.core.management.base import BaseCommand

from feedback.constants import DEFAULT_CATEGORY_NAME, FEEDBACK_TOPICS
from feedback.models import Category, Topic


class Command(BaseCommand):
    help = "Create the five original restaurant topics without overwriting existing data."

    def handle(self, *args, **options):
        category, _ = Category.objects.get_or_create(name=DEFAULT_CATEGORY_NAME)
        # Nimet ja slug-tunnisteet tulevat constants.py-tiedostosta, jotta
        # komento ja migraatiot käyttävät samoja oletusravintoloita.
        seeds = list(FEEDBACK_TOPICS.values())
        names = [topic_name for _, topic_name in seeds]
        # Older migration files may have stored this name with a broken
        # character encoding. Rename the row in place so its feedback stays linked.
        legacy_names = ("Mets\ufffdmarja", "Mets\u00c3\u00a4marja")
        correct_name = names[3]
        if not Topic.objects.filter(category=category, name=correct_name).exists():
            legacy = Topic.objects.filter(category=category, name__in=legacy_names).first()
            if legacy:
                legacy.name = correct_name
                legacy.save(update_fields=["name"])

        for slug, (_, name) in FEEDBACK_TOPICS.items():
            Topic.objects.get_or_create(
                category=category,
                name=name,
                defaults={"slug": slug, "is_active": True},
            )

        self.stdout.write(self.style.SUCCESS(f"Ensured {len(names)} restaurant topics."))
