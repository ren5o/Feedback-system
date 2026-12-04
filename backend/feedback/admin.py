from django.contrib import admin

from .models import Category, Feedback, Topic


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_active")
    list_filter = ("category", "is_active")


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("topic", "user", "grade", "created_at")
    list_filter = ("topic", "grade", "created_at")
    search_fields = ("user__username", "topic__name", "good", "bad", "ideas")
    list_select_related = ("user", "topic")
