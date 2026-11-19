# Feedback System

Projekti 2026 – palautesovellus.

## Tähän mennessä toteutettu

- Django-backendin etusivu, navigointi ja sivureitit.
- Käyttäjän rekisteröityminen ja tallennus Djangon käyttäjätauluun.
- Käyttäjän kirjautuminen ja session hallinta.
- Etusivun kirjautumistilan mukainen navigointi: kirjautumattomalle näytetään `Log In` ja `Register`, kirjautuneelle `Log Out`.
- Uloskirjautuminen CSRF-suojatulla POST-pyynnöllä.
- Palautelomakkeen backend-tallennus kirjautuneelle käyttäjälle.
- Palautteeseen tallennetaan aihe, arvosana, positiivinen palaute, negatiivinen palaute ja kehitysehdotukset.
- Palautteen aiheet ja kategoriat luodaan tarvittaessa tietokantaan.
- Rekisteröitymis- ja palautelomakkeissa on CSRF-suojaus ja palvelinpuolen validointi.
- Django-tarkistus on suoritettu onnistuneesti komennolla `python manage.py check`.

## Projektin rakenne

- `backend/` – Django-projekti, näkymät, mallit, templatet ja tietokanta.
- `backend/feedback/views.py` – kirjautuminen, rekisteröityminen, uloskirjautuminen ja palautteen tallennus.
- `backend/feedback/models.py` – kategoriat, aiheet ja palautteet.
- `backend/feedback/templates/feedback/` – Djangon HTML-templatet.
- `backend/feedback/static/` – CSS- ja JavaScript-tiedostot.
- `frontend/feedback-system-frontend_2026/` – erillinen staattinen frontend-versio ja käyttöliittymän demot.

## Django-backendin käynnistys

Suorita komennot `backend`-kansiossa:

```powershell
python manage.py migrate
python manage.py runserver
```

Avaa selaimessa `http://127.0.0.1:8000/`.

## Keskeiset reitit

- `/` – etusivu
- `/login/` – kirjautuminen
- `/register/` – rekisteröityminen
- `/logout/` – uloskirjautuminen POST-pyynnöllä
- `/dashboard/` – palautekategorioiden valinta
- `/feedback/` – palautteen lähetys

Palautteen lähetys edellyttää kirjautumista. Kirjautumaton käyttäjä ohjataan kirjautumissivulle.

## Huomio frontend-versiosta

`frontend/feedback-system-frontend_2026/` sisältää erillisen staattisen käyttöliittymäversion. Django-toiminnallisuudet, kuten käyttäjien ja palautteiden tallennus, toimivat backendin templatessa ja Django-palvelimen kautta.
