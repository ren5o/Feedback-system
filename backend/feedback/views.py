from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count, Q
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Category, Feedback, Topic

FEEDBACK_TOPICS = {
    "course-content": ("Course Feedback", "Course Content"),
    "teaching-quality": ("Course Feedback", "Teaching Quality"),
    "learning-materials": ("Course Feedback", "Learning Materials"),
    "assignments-exams": ("Course Feedback", "Assignments and Exams"),
    "course-organization": ("Course Feedback", "Course Organization"),
    "website-design": ("Website Feedback", "Website Design"),
    "navigation": ("Website Feedback", "Navigation"),
    "website-performance": ("Website Feedback", "Website Performance"),
    "accessibility": ("Website Feedback", "Accessibility"),
    "technical-issues": ("Website Feedback", "Technical Issues"),
    "event-organization": ("Event Feedback", "Event Organization"),
    "event-content": ("Event Feedback", "Event Content"),
    "speakers-presentations": ("Event Feedback", "Speakers and Presentations"),
    "event-facilities": ("Event Feedback", "Event Facilities"),
    "overall-experience": ("Event Feedback", "Overall Experience"),
    "pippuri-pannu": ("Restaurant Feedback", "Pippuri & Pannu"),
    "kuulas-kallio": ("Restaurant Feedback", "Kuulas Kallio"),
    "satamasilta-bistro": ("Restaurant Feedback", "Satamasilta Bistro"),
    "metsamarja": ("Restaurant Feedback", "Metsämarja"),
    "kultainen-kettu": ("Restaurant Feedback", "Kultainen Kettu"),
}


def home(request):
    return render(request, "feedback/index.html")

def about(request):
    return render(request, "feedback/about.html")

def dashboard(request):
    return render(request, "feedback/dashboard.html")

@login_required(login_url="login")
def feedback_form(request):
    error_message = ""
    success_message = ""

    if request.method == "POST":
        topic_key = request.POST.get("topic", "")
        rating_value = request.POST.get("rating", "")
        topic_details = FEEDBACK_TOPICS.get(topic_key)

        try:
            grade = int(rating_value)
        except (TypeError, ValueError):
            grade = 0

        if topic_details is None or not 1 <= grade <= 5:
            error_message = "Please select a topic and rating from 1 to 5."
        else:
            category_name, topic_name = topic_details
            category, _ = Category.objects.get_or_create(name=category_name)
            topic, _ = Topic.objects.get_or_create(
                category=category,
                name=topic_name,
                defaults={"is_active": True},
            )
            Feedback.objects.create(
                user=request.user,
                topic=topic,
                grade=grade,
                good=request.POST.get("good", "").strip(),
                bad=request.POST.get("bad", "").strip(),
                ideas=request.POST.get("improve", "").strip(),
            )
            success_message = "Feedback saved successfully."

    return render(
        request,
        "feedback/feedback.html",
        {
            "error_message": error_message,
            "success_message": success_message,
        },
    )

def admin_dashboard(request):
    return render(request, "feedback/admin.html")

def manage_topics(request):
    return render(request, "feedback/manage_topics.html")

def results(request):
    topics = Topic.objects.filter(category__name="Restaurant Feedback").annotate(
        average_grade=Avg("feedbacks__grade"),
        feedback_count=Count("feedbacks"),
        **{
            f"grade_{grade}_count": Count(
                "feedbacks", filter=Q(feedbacks__grade=grade)
            )
            for grade in range(1, 6)
        },
    ).order_by("category__name", "name")
    feedback_items = list(
        Feedback.objects.select_related("topic", "topic__category").order_by("-created_at")
    )
    results_data = {
        "topics": [
            {
                "id": topic.pk,
                "name": f"{topic.category.name} / {topic.name}",
                "average": f"{topic.average_grade:.2f}" if topic.average_grade is not None else None,
                "total": topic.feedback_count,
                "distribution": [getattr(topic, f"grade_{grade}_count") for grade in range(1, 6)],
            }
            for topic in topics
        ],
        "feedback": [
            {
                "topic": item.topic_id,
                "topic_name": f"{item.topic.category.name} / {item.topic.name}",
                "grade": item.grade,
                "good": item.good,
                "bad": item.bad,
                "ideas": item.ideas,
            }
            for item in feedback_items
        ],
    }
    return render(
        request, "feedback/feedback_results.html",
        {"topics": topics, "results_data": results_data},
    )

def login(request):
    error_message = ""

    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("home")

        error_message = "Invalid username or password."

    return render(
        request,
        "feedback/login.html",
        {"error_message": error_message},
    )


@require_POST
def logout(request):
    auth_logout(request)
    return redirect("home")

def register(request):
    error_message = ""

    if request.method == "POST":
        form_data = request.POST.copy()
        form_data["password1"] = form_data.get("password", "")
        form_data["password2"] = form_data.get("confirm_password", "")
        form = UserCreationForm(form_data)

        if form.is_valid():
            form.save()
            return redirect("login")

        error_message = " ".join(
            error
            for errors in form.errors.values()
            for error in errors
        )

    return render(
        request,
        "feedback/register.html",
        {"error_message": error_message},
    )
