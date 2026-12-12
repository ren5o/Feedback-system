from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count, Q
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import FeedbackForm
from .models import Feedback, Topic
from .topics import create_topic, topic_groups, topic_slugs


def posted_id(request, field_name):
    """Return the numeric id in ``field_name`` of the POST data, or ``None``.

    Puuttuva, ei-numeerinen tai negatiivinen tunniste käsitellään samoin kuin
    tuntematon tunniste. Ilman tarkistusta manipuloitu lomake kaataisi näkymän,
    koska ORM odottaa pääavaimen arvoksi kokonaislukua.
    """
    value = str(request.POST.get(field_name, "")).strip()

    # ``str.isdigit`` hyväksyy myös merkkejä, joita ``int`` ei osaa muuntaa
    # (esimerkiksi yläindeksi ²). Muunnos tehdään siksi try/exceptilla, jotta
    # manipuloitu lomake ei kaada näkymää.
    if not value.isdigit():
        return None

    try:
        return int(value)
    except ValueError:
        return None


def home(request):
    return render(request, "feedback/index.html")


def about(request):
    return render(request, "feedback/about.html")

def dashboard(request):
    """List the feedback topics the user can actually give feedback for."""
    return render(
        request,
        "feedback/dashboard.html",
        {"topic_groups": topic_groups()},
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
    saved_feedback = None

    if request.method == "POST":
        form = FeedbackForm(request.POST)

        if form.is_valid():
            saved_feedback, created = form.save(user=request.user)
            # Vahvistus kiittää palautteesta aina; viesti kertoo lisäksi,
            # tallentuiko uusi palaute vai päivitettiinkö aiempi palaute.
            success_message = (
                "Feedback saved successfully."
                if created
                else "Thanks! Your earlier feedback for this topic was updated."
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
            "topic_groups": topic_groups(),
            "success_message": success_message,
            # Tallennettu palaute näytetään vahvistusilmoituksessa, jotta
            # käyttäjä näkee heti, mitä tallentui (ravintola ja arvosana).
            "saved_feedback": saved_feedback,
        },
    )


# Ylläpidon sivut vaativat kirjautuneen ylläpitäjän. Tulossivu ei käytä tätä,
# koska tulokset ovat julkisia (ks. results).
staff_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url="login",
)


@staff_required
def admin_dashboard(request):
    """Show database-backed statistics and the latest feedback entries.

    The dashboard reads everything from the database, so a feedback that was
    just submitted with the feedback form shows up here immediately. The
    statistics and the table are limited to a small number of rows to keep
    the page readable.

    Ylläpitäjä voi poistaa yksittäisen palautteen taulukon Delete-painikkeella.
    Poisto tehdään POST-pyynnöllä, joten pelkkä sivun avaaminen ei muuta dataa.
    Poistettu palaute katoaa myös tulossivulta ja tilastoista, koska kaikki
    sivut lukevat samaa tietokantaa.
    """
    success_message = ""
    error_message = ""

    if request.method == "POST" and request.POST.get("action") == "delete_feedback":
        feedback = Feedback.objects.filter(
            pk=posted_id(request, "feedback_id")
        ).first()

        if feedback is None:
            error_message = "The feedback was not found."
        else:
            feedback.delete()
            success_message = "Feedback deleted successfully."

    feedback_items = (
        Feedback.objects.select_related("topic", "topic__category")
        .order_by("-created_at")[:10]
    )
    average_grade = Feedback.objects.aggregate(average=Avg("grade"))["average"]

    return render(
        request,
        "feedback/admin.html",
        {
            "feedback_items": feedback_items,
            "total_feedback": Feedback.objects.count(),
            "average_grade": average_grade,
            "active_topics": Topic.objects.filter(is_active=True).count(),
            "success_message": success_message,
            "error_message": error_message,
        },
    )


@staff_required
def manage_topics(request):
    """Add and remove the restaurants the feedback form offers.

    Aiheet tallennetaan tietokantaan, joten tällä sivulla tehdyt muutokset
    näkyvät heti palautelomakkeessa, koontinäytössä ja tulossivulla. Kaikki
    aiheet ovat ravintoloita (``Restaurant Feedback``), joten kategoriaa ei
    valita: uusi aihe lisätään aina ravintolakategoriaan.
    Sivulla on kaksi eri poistotapaa:
    * ``remove`` (painike "Deactivate") merkitsee aiheen passiiviseksi, jolloin
      se poistuu lomakkeesta mutta säilyy luettelossa palautettavaksi ja sen
      palautteet säilyvät. ``restore`` (painike "Activate") ottaa aiheen taas
      käyttöön. Kumpikaan ei poista mitään pysyvästi, joten painikkeissa
      vältetään sanoja Remove ja Restore.
    * ``delete`` (painike "Delete") poistaa aiheen pysyvästi tietokannasta.
      Koska palaute kuuluu aina johonkin aiheeseen, myös aiheen palautteet
      poistuvat (CASCADE), samalla tavalla kuin Django adminissa.
    """
    success_message = ""
    error_message = ""
    form_name = ""

    if request.method == "POST":
        action = request.POST.get("action", "")

        if action == "add":
            form_name = request.POST.get("name", "").strip()

            if not form_name:
                error_message = "Please fill in all required fields."
            elif len(form_name) > 100:
                error_message = "The name can be at most 100 characters."
            elif Topic.objects.filter(name__iexact=form_name).exists():
                error_message = "A topic with this name already exists."
            else:
                create_topic(form_name)
                success_message = "Topic added successfully."
                form_name = ""

        elif action in {"remove", "restore"}:
            topic = Topic.objects.filter(pk=posted_id(request, "topic_id")).first()
            is_active = action == "restore"

            if topic is None:
                error_message = "The topic was not found."
            else:
                if topic.is_active != is_active:
                    topic.is_active = is_active
                    topic.save(update_fields=["is_active"])
                success_message = (
                    "Topic activated successfully."
                    if is_active
                    else "Topic deactivated successfully."
                )

        elif action == "delete":
            topic = Topic.objects.filter(pk=posted_id(request, "topic_id")).first()

            if topic is None:
                error_message = "The topic was not found."
            else:
                # Pysyvä poisto: myös aiheen palautteet poistuvat, koska palaute
                # kuuluu aina johonkin aiheeseen. Jos palautteet halutaan
                # säilyttää, käytä remove-toimintoa.
                topic.delete()
                success_message = "Topic deleted permanently."

    topics = list(
        Topic.objects.select_related("category")
        .annotate(feedback_count=Count("feedbacks"))
        .order_by("name")
    )

    return render(
        request,
        "feedback/manage_topics.html",
        {
            "topics": topics,
            "total_topics": len(topics),
            "active_topics": sum(1 for topic in topics if topic.is_active),
            "form_name": form_name,
            "success_message": success_message,
            "error_message": error_message,
        },
    )


def results(request):
    """Show the public feedback results page.

    Tulokset ovat julkisia: sivu näytetään myös kirjautumattomalle kävijälle,
    joten näkymässä ei ole ``login_required``- eikä ylläpitotarkistusta.
    """
    # Suodatin listaa vain ne aiheet, joista palautetta voi antaa juuri nyt, eli
    # vaihtoehdot tulevat samasta lähteestä kuin lomakkeen select
    # (feedback/topics.py).
    slug_map = topic_slugs()
    topics = [
        topic
        for topic in Topic.objects.filter(
            category__name__in={category_name for category_name, _ in slug_map}
        )
        .select_related("category")
        .annotate(
            average_grade=Avg("feedbacks__grade"),
            feedback_count=Count("feedbacks"),
            **{
                f"grade_{grade}_count": Count(
                    "feedbacks", filter=Q(feedbacks__grade=grade)
                )
                for grade in range(1, 6)
            },
        )
        .order_by("category__name", "name")
        if (topic.category.name, topic.name) in slug_map
    ]
    feedback_items = [
        item
        for item in Feedback.objects.select_related("topic", "topic__category").order_by("-created_at")
        # Aiheet, joita ei enää voi arvioida, eivät näy tulossivulla, jotta
        # suodatin ja kommenttilista pysyvät samoina.
        if (item.topic.category.name, item.topic.name) in slug_map
    ]
    results_data = {
        "topics": [
            {
                "slug": slug_map[(topic.category.name, topic.name)],
                "name": topic.name,
                "average": f"{topic.average_grade:.2f}" if topic.average_grade is not None else None,
                "total": topic.feedback_count,
                "distribution": [getattr(topic, f"grade_{grade}_count") for grade in range(1, 6)],
            }
            for topic in topics
        ],
        "feedback": [
            {
                "topic": slug_map[(item.topic.category.name, item.topic.name)],
                "topic_name": item.topic.name,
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
        {"topic_groups": topic_groups(), "results_data": results_data},
    )


def login(request):
    # Kirjautunut käyttäjä ohjataan suoraan koontinäytölle. Ylläpitäjä
    # ohjataan ylläpidon koontinäytölle, jotta ylläpito-oikeudet näkyvät
    # heti eikä kirjautuminen näytä epäonnistuneelta.
    if request.user.is_authenticated:
        return redirect("admin_dashboard" if request.user.is_staff else "dashboard")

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

            # Ylläpitäjä näkee kirjautumisen jälkeen suoraan ylläpidon
            # koontinäytön, jotta Admin-linkin sivut ovat heti käytettävissä.
            if user.is_staff:
                return redirect("admin_dashboard")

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
    # Kirjautunut käyttäjä ei voi rekisteröityä uudelleen.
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
