from django.contrib import admin
from django.urls import path
from feedback import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("feedback/", views.feedback_form, name="feedback"),
    path("staff/", views.admin_dashboard, name="admin_dashboard"),
    path("staff/topics/", views.manage_topics, name="manage_topics"),
    path("staff/results/", views.results, name="results"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path("register/", views.register, name="register"),
]
