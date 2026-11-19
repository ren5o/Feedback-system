from django.shortcuts import render


def home(request):
    return render(request, "feedback/index.html")

def about(request):
    return render(request, "feedback/about.html")

def dashboard(request):
    return render(request, "feedback/dashboard.html")

def feedback_form(request):
    return render(request, "feedback/feedback.html")

def admin_dashboard(request):
    return render(request, "feedback/admin.html")

def manage_topics(request):
    return render(request, "feedback/manage_topics.html")

def results(request):
    return render(request, "feedback/feedback_results.html")

def login(request):
    return render(request, "feedback/login.html")
