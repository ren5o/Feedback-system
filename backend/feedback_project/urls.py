from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from feedback import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("feedback/", views.feedback_form, name="feedback"),
    # Tulokset ovat julkinen sivu, joten ne eivät ole /staff/-polun alla.
    path("results/", views.results, name="results"),
    # Vanha osoite pidetään toimivana: se ohjaa pysyvästi julkiselle sivulle.
    path(
        "staff/results/",
        RedirectView.as_view(pattern_name="results", permanent=True),
    ),
    path("staff/", views.admin_dashboard, name="admin_dashboard"),
    path("staff/topics/", views.manage_topics, name="manage_topics"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path("register/", views.register, name="register"),
]
