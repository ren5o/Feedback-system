from django.contrib import admin

from .models import Category, Feedback, Topic


class StaffTopicManagementMixin:
    """Allow staff users to manage topics without granting feedback access."""

    def has_module_permission(self, request):
        return request.user.is_active and request.user.is_staff

    def has_view_permission(self, request, obj=None):
        return request.user.is_active and request.user.is_staff

    def has_add_permission(self, request):
        return request.user.is_active and request.user.is_staff

    def has_change_permission(self, request, obj=None):
        return request.user.is_active and request.user.is_staff

    def has_delete_permission(self, request, obj=None):
        return request.user.is_active and request.user.is_staff


@admin.register(Category)
class CategoryAdmin(StaffTopicManagementMixin, admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Topic)
class TopicAdmin(StaffTopicManagementMixin, admin.ModelAdmin):
    list_display = ("name", "category", "is_active")
    list_filter = ("category", "is_active")


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("topic", "user", "grade", "created_at")
    list_filter = ("topic", "grade", "created_at")
    search_fields = ("user__username", "topic__name", "good", "bad", "ideas")
    list_select_related = ("user", "topic")
