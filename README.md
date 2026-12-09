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
- Palautteen aiheet ovat ravintoloita: sovelluksessa on yksi kategoria (`Restaurant Feedback`), ja aiheet luodaan tarvittaessa tietokantaan.
- Palautelomake tallentaa kirjautuneen käyttäjän palautteen tekijäksi.
- Lomake validoi aiheen ja arvosanan (1–5) palvelimella ja säilyttää syötetyt arvot, jos lähetys epäonnistuu.
- Saman käyttäjän uusi palaute samasta aiheesta päivittää aiemman palautteen sen sijaan, että syntyisi duplikaatti.
- Onnistunut tallennus vahvistetaan koko näkymän ilmoituksella: ilmoitus näyttää ravintolan, annetun arvosanan sekä painikkeet tuloksiin ja uuden palautteen antamiseen (`feedback.html` + `main.js` + `improvements.css`).
- Palautteen aiheet tallennetaan tietokantaan ja niitä hallitaan `/staff/topics/`-sivulla, joten uuden ravintolan lisääminen tai poistaminen ei vaadi koodimuutoksia.
- Dashboardin aihekortit muodostuvat tietokannan aktiivisista aiheista, joten sivulla näkyy juuri ne aiheet, joista palautetta voi antaa.
- Rekisteröitymis- ja palautelomakkeissa on CSRF-suojaus ja palvelinpuolen validointi.
- Palautelomakkeen kentät validoidaan `backend/feedback/forms.py`-tiedoston `FeedbackForm`-luokassa ja tallennus tehdään transaktion sisällä.
- Uloskirjautumispainike toimii POST-lomakkeella kaikilla sivuilla (etusivu, dashboard, admin, aiheiden hallinta ja tulokset), joten kirjautuminen päättyy oikeasti.
- Ylläpidon koontinäyttö (`/staff/`) hakee tilastot ja kymmenen viimeisintä palautetta tietokannasta, joten uusi palaute näkyy taulukossa heti tallennuksen jälkeen.
- Tulossivu (`/results/`) on julkinen: palautekoosteen näkee ilman kirjautumista ja ylläpitäjän oikeuksia. Sivu käyttää tavallista päävalikkoa ja merkitsee `Results`-linkin aktiiviseksi, ja vanha osoite `/staff/results/` ohjaa pysyvästi uuteen osoitteeseen.
- Django-tarkistus on suoritettu onnistuneesti komennolla `python manage.py check`.
- Testit on suoritettu onnistuneesti komennolla `python manage.py test feedback`.

## Projektin rakenne

- `backend/` – Django-projekti, näkymät, mallit, templatet ja tietokanta.
- `backend/feedback/views.py` – kirjautuminen, rekisteröityminen, uloskirjautuminen ja palautteen tallennus.
- `backend/feedback/models.py` – kategoriat, aiheet (slug-tunnisteineen) ja palautteet.
- `backend/feedback/topics.py` – aiheiden luku tietokannasta: lomakkeen vaihtoehdot, dashboardin kortit ja tulossivun suodatin.
- `backend/feedback/constants.py` – oletusravintolat ja ravintolakortin ulkoasu; migraatio `0005_seed_topics` lisää oletusravintolat tietokantaan ja `0006_restaurant_topics_only` poistaa muut kuin ravintolapalautteet.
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
- `/dashboard/` – palautekohteiden valinta (näyttää vain ravintolat, joista palautetta voi antaa)
- `/feedback/` – palautteen lähetys
- `/staff/topics/` – aiheiden hallinta: uuden ravintolan lisääminen ja ravintolan poistaminen käytöstä; poistettu ravintola ei enää näy lomakkeessa, mutta sen palautteet säilyvät ja ravintolan voi palauttaa
- `/results/` – palautekooste ja arvosanajakauma; sivu on julkinen, eli sen näkee ilman kirjautumista ja ylläpitäjän oikeuksia. Vanha osoite `/staff/results/` ohjaa pysyvästi tähän. Aihesuodattimen vaihtoehdot tulevat samoista aktiivisista aiheista kuin palautelomake, joten suodatin listaa vain aiheet, joista palautetta voi antaa

Palautteen lähetys edellyttää kirjautumista. Kirjautumaton käyttäjä ohjataan kirjautumissivulle, ja onnistuneen kirjautumisen jälkeen takaisin palautelomakkeeseen (`next`-parametri).

## Testit

Suorita testit `backend`-kansiossa:

```powershell
python manage.py test feedback
```

Testit kattavat muun muassa kirjautumispakon, palautteen tallennuksen kirjautuneelle käyttäjälle, arvosanan rajat (1–5), tekstikenttien siistimisen, saman aiheen uudelleenlähetyksen päivityksenä sekä sen, ettei toisen käyttäjän palaute muutu. Lisäksi testataan uloskirjautuminen (vain POST sallittu), se että oletusaiheet siirtyvät migraatiosta tietokantaan ja lomake tarjoaa täsmälleen aktiiviset aiheet, se että dashboard listaa vain ne kategoriat, joista palautetta voi antaa, ja se, että ylläpidon koontinäyttö näyttää tallennetut palautteet, tilastot ja tyhjän tilan oikein, sekä se, että tulossivun aihesuodatin listaa täsmälleen annettavissa olevat aiheet lomakkeen slug-tunnisteilla. Aiheiden hallintasivulta testataan uuden aiheen lisääminen (myös uuteen kategoriaan), duplikaatin ja tyhjän nimen hylkääminen, poistaminen käytöstä, palauttaminen sekä se, että poistettu aihe katoaa lomakkeesta ja tuloksista mutta säilyttää palautteensa.

## Huomio frontend-versiosta

`frontend/feedback-system-frontend_2026/` sisältää erillisen staattisen käyttöliittymäversion. Django-toiminnallisuudet, kuten käyttäjien ja palautteiden tallennus, toimivat backendin templatessa ja Django-palvelimen kautta.
