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
- Palautelomake tallentaa kirjautuneen käyttäjän palautteen tekijäksi.
- Lomake validoi aiheen ja arvosanan (1–5) palvelimella ja säilyttää syötetyt arvot, jos lähetys epäonnistuu.
- Saman käyttäjän uusi palaute samasta aiheesta päivittää aiemman palautteen sen sijaan, että syntyisi duplikaatti.
- Palautteen aiheet luetaan yhdestä paikasta (`backend/feedback/constants.py`), joten uusia aiheita voi lisätä ilman template-muutoksia.
- Dashboardin aihekortit muodostuvat samasta paikasta (`VISIBLE_FEEDBACK_CATEGORIES`), joten sivulla näkyy vain ravintolapalaute ja sen viisi aihetta: juuri ne, joista palautetta voi antaa.
- Rekisteröitymis- ja palautelomakkeissa on CSRF-suojaus ja palvelinpuolen validointi.
- Palautelomakkeen kentät validoidaan `backend/feedback/forms.py`-tiedoston `FeedbackForm`-luokassa ja tallennus tehdään transaktion sisällä.
- Uloskirjautumispainike toimii POST-lomakkeella kaikilla sivuilla (etusivu, dashboard, admin, aiheiden hallinta ja tulokset), joten kirjautuminen päättyy oikeasti.
- Django-tarkistus on suoritettu onnistuneesti komennolla `python manage.py check`.
- Testit on suoritettu onnistuneesti komennolla `python manage.py test feedback`.

## Projektin rakenne

- `backend/` – Django-projekti, näkymät, mallit, templatet ja tietokanta.
- `backend/feedback/views.py` – kirjautuminen, rekisteröityminen, uloskirjautuminen ja palautteen tallennus.
- `backend/feedback/models.py` – kategoriat, aiheet ja palautteet.
- `backend/feedback/constants.py` – palautteen aiheet ja kategoriat yhdessä paikassa.
- `backend/feedback/template_tags.py` – staattisten tiedostojen versiointitagi `static_v`, joka pitää CSS- ja JS-muutokset tuoreina kehityksessä.
- `backend/feedback/forms.py` – palautelomakkeen validointi ja tallennus.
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
- `/dashboard/` – palautekategorian valinta (näyttää vain aiheet, joista palautetta voi antaa)
- `/feedback/` – palautteen lähetys
- `/staff/results/` – palautekooste ja arvosanajakauma (ravintola-aiheet)

Palautteen lähetys edellyttää kirjautumista. Kirjautumaton käyttäjä ohjataan kirjautumissivulle, ja onnistuneen kirjautumisen jälkeen takaisin palautelomakkeeseen (`next`-parametri).

## Testit

Suorita testit `backend`-kansiossa:

```powershell
python manage.py test feedback
```

Testit kattavat muun muassa kirjautumispakon, palautteen tallennuksen kirjautuneelle käyttäjälle, arvosanan rajat (1–5), tekstikenttien siistimisen, saman aiheen uudelleenlähetyksen päivityksenä sekä sen, ettei toisen käyttäjän palaute muutu. Lisäksi testataan uloskirjautuminen (vain POST sallittu), se että palautelomakkeen aihevalinnat muodostuvat `constants.py`-tiedostosta ja se, että dashboard listaa vain ne kategoriat, joista palautetta voi antaa.

## Huomio frontend-versiosta

`frontend/feedback-system-frontend_2026/` sisältää erillisen staattisen käyttöliittymäversion. Django-toiminnallisuudet, kuten käyttäjien ja palautteiden tallennus, toimivat backendin templatessa ja Django-palvelimen kautta.
