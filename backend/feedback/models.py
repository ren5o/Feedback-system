from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Topic(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="topics")
    name = models.CharField(max_length=100)
    # Aiheen tunniste, jota palautelomake käyttää option-arvona ja jonka avulla
    # tallennettava palaute yhdistetään oikeaan aiheeseen. Tunniste johdetaan
    # nimestä, joten uusi aihe saa sen automaattisesti.
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = (("category", "name"),)

    def __str__(self):
        return f"{self.category.name} / {self.name}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_topic_slug(self.name, self.pk)
        super().save(*args, **kwargs)


def unique_topic_slug(name, topic_pk=None):
    """Return a URL-safe identifier that no other topic uses yet."""
    base = slugify(name) or "topic"
    slug = base
    taken = Topic.objects.exclude(pk=topic_pk)
    index = 2

    while taken.filter(slug=slug).exists():
        slug = f"{base}-{index}"
        index += 1

    return slug


class Feedback(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="feedbacks")
    grade = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    good = models.TextField(blank=True)
    bad = models.TextField(blank=True)
    ideas = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = (("user", "topic"),)
        verbose_name_plural = "feedback"

    def __str__(self):
        return f"{self.user} – {self.topic} ({self.grade}/5)"

    @property
    def comment(self):
        """Combine the written answers into one line for the admin tables.

        The admin dashboard has a single "Comment" column, so the positive,
        negative and improvement texts are joined with a separator. Answers
        that were left empty are skipped and whitespace is normalised, so a
        multi-line answer does not break the table row.
        """
        texts = (
            " ".join(text.split())
            for text in (self.good, self.bad, self.ideas)
        )
        return " · ".join(text for text in texts if text)
