from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count, Q
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .constants import CATEGORY_PRESENTATION
from .forms import FeedbackForm
from .models import Feedback, Topic


def home(request):
    return render(request, "feedback/index.html")

def about(request):
    return render(request, "feedback/about.html")

def dashboard(request):
    """List the feedback topics the user can actually give feedback for."""
    topics = Topic.objects.filter(
        is_active=True, category__name="Restaurant Feedback"
    ).order_by("name")
    group = {
        "name": "Restaurant Feedback", "slug": "restaurant",
        **CATEGORY_PRESENTATION["Restaurant Feedback"],
        "topics": topics,
    }
    return render(
        request,
        "feedback/dashboard.html",
        {"topic_groups": [group] if topics else []},
    )

@login_required(login_url="login")
def feedback_form(request):
    """Show the feedback form and save the submitted feedback.

    Saving always records ``request.user`` as the feedback author. Login is
    handled by Django's auth (`login_required` + `AUTH_USER_MODEL`), so a
    custom account model or an external login can be added later without
    changing how feedback is stored.
    """
    success_message = ""

    if request.method == "POST":
        form = FeedbackForm(request.POST)

        if form.is_valid():
            _, created = form.save(user=request.user)
            success_message = (
                "Feedback saved successfully."
                if created
                else "Your earlier feedback for this topic was updated."
            )
            # Start again with an empty form, keeping the topic selected.
            form = FeedbackForm(initial={"topic": form.cleaned_data["topic"]})
    else:
        form = FeedbackForm(initial={"topic": request.GET.get("topic", "")})

    return render(
        request,
        "feedback/feedback.html",
        {
            "form": form,
            "success_message": success_message,
        },
    )

staff_required = user_passes_test(lambda user: user.is_authenticated and user.is_staff,
                                  login_url="login")


@staff_required
def admin_dashboard(request):
    restaurant_feedback = Feedback.objects.filter(
        topic__category__name="Restaurant Feedback"
    )
    recent_feedback = restaurant_feedback.select_related(
        "topic", "topic__category"
    ).order_by("-created_at")
    return render(request, "feedback/admin.html", {
        "feedback_count": restaurant_feedback.count(),
        "active_topic_count": Topic.objects.filter(
            is_active=True, category__name="Restaurant Feedback"
        ).count(),
        "average_grade": restaurant_feedback.aggregate(value=Avg("grade"))["value"],
        "recent_feedback": recent_feedback[:5],
    })

@staff_required
def manage_topics(request):
    return render(request, "feedback/manage_topics.html", {
        "topics": Topic.objects.select_related("category").order_by("category__name", "name")
    })

@staff_required
def results(request):
    feedback = Feedback.objects.filter(topic__category__name="Restaurant Feedback")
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
    feedback_items = list(feedback.select_related("topic", "topic__category").order_by("-created_at"))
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
    if request.user.is_authenticated:
        return redirect("dashboard")

    error_message = ""
    # `next` lets login_required send the user back to the feedback form.
    next_url = request.POST.get("next") or request.GET.get("next", "")

    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)

            # Only redirect to a local, safe address.
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect("home")

        error_message = "Invalid username or password."

    return render(
        request,
        "feedback/login.html",
        {"error_message": error_message, "next_url": next_url},
    )


@require_POST
def logout(request):
    auth_logout(request)
    return redirect("home")

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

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
