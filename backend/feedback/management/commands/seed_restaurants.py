from django.core.management.base import BaseCommand

from feedback.models import Category, Topic


class Command(BaseCommand):
    help = "Create the five original restaurant topics without overwriting existing data."

    def handle(self, *args, **options):
        category, _ = Category.objects.get_or_create(name="Restaurant Feedback")
        names = ["Pippuri & Pannu", "Kuulas Kallio", "Satamasilta Bistro", "Mets\u00e4marja", "Kultainen Kettu"]
        # Older migration files may have stored this name with a broken
        # character encoding. Rename the row in place so its feedback stays linked.
        legacy_names = ("Mets\ufffdmarja", "Mets\u00c3\u00a4marja")
        correct_name = names[3]
        if not Topic.objects.filter(category=category, name=correct_name).exists():
            legacy = Topic.objects.filter(category=category, name__in=legacy_names).first()
            if legacy:
                legacy.name = correct_name
                legacy.save(update_fields=["name"])
        for name in names:
            Topic.objects.get_or_create(category=category, name=name)
        self.stdout.write(self.style.SUCCESS(f"Ensured {len(names)} restaurant topics."))
