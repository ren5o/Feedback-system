# Feedback System 2026

HAMKin ravintolapalautesovellus. Varsinainen sovellus on Django-backendissa; `frontend/feedback-system-frontend_2026/` sisältää erillisen staattisen demon.

Käyttäjän ohjeet ovat kohdassa [Sovelluksen käyttö](#sovelluksen-käyttö).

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
- Aiheen voi poistaa pysyvästi `/staff/topics/`-sivun `Delete`-painikkeella, jolloin myös aiheen palautteet poistuvat. `Deactivate` puolestaan säilyttää palautteet: aihe piilotetaan lomakkeelta ja sen voi ottaa uudelleen käyttöön `Activate`-painikkeella.
- Dashboardin aihekortit muodostuvat tietokannan aktiivisista aiheista, joten sivulla näkyy juuri ne aiheet, joista palautetta voi antaa.
- Rekisteröitymis- ja palautelomakkeissa on CSRF-suojaus ja palvelinpuolen validointi.
- Palautelomakkeen kentät validoidaan `backend/feedback/forms.py`-tiedoston `FeedbackForm`-luokassa ja tallennus tehdään transaktion sisällä.
- Uloskirjautumispainike toimii POST-lomakkeella kaikilla sivuilla (etusivu, dashboard, admin, aiheiden hallinta ja tulokset), joten kirjautuminen päättyy oikeasti.
- Ylläpidon koontinäyttö (`/staff/`) hakee tilastot ja kymmenen viimeisintä palautetta tietokannasta, joten uusi palaute näkyy taulukossa heti tallennuksen jälkeen. Taulukon `Delete`-painike poistaa yksittäisen palautteen pysyvästi, ja poisto näkyy heti tilastoissa ja tulossivulla.
- Tulossivu (`/results/`) on julkinen: palautekoosteen näkee ilman kirjautumista ja ylläpitäjän oikeuksia. Sivu käyttää tavallista päävalikkoa ja merkitsee `Results`-linkin aktiiviseksi, ja vanha osoite `/staff/results/` ohjaa pysyvästi uuteen osoitteeseen.
- Tulossivun tyhjä keskiarvo näytetään englanninkielisenä käännösavaimena (`No feedback`), jonka `language.js` kääntää valitulle kielelle, joten myös tyhjä tila seuraa kielivalintaa.
- Ylläpidon sivut (`/staff/` ja `/staff/topics/`) vaativat kirjautuneen ylläpitäjän (`is_staff`): kirjautumaton käyttäjä ohjataan kirjautumissivulle `next`-parametrilla, eikä `Admin`-linkki näy tavalliselle käyttäjälle.
- Django-tarkistus on suoritettu onnistuneesti komennolla `python manage.py check`.
- Testit on suoritettu onnistuneesti komennolla `python manage.py test feedback`.
- Sovellus on julkaisukelpoinen: Azure-virtuaalikoneella sitä ajaa gunicorn ja julkisena välityspalvelimena toimii nginx. WhiteNoise tarjoilee staattiset tiedostot suoraan sovelluksesta.
- Julkisessa osoitteessa ympäristömuuttujat (`DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_SECURE_COOKIES`) korvaavat kehityksen oletukset. Arvot asetetaan palvelimella, eikä salaisuuksia ole repossa.

## Rakenne ja teknologiat

- `backend/feedback/` – Django-sovellus, mallit, lomakkeet, näkymät, testit ja staattiset tiedostot.
- `backend/feedback_project/` – Django-asetukset ja URL-reitit.
- SQLite tallennukseen ja Djangon ORM tietokantakyselyihin.
- Python 3.12+ ja Django 6.1 (ks. `backend/requirements.txt`).
- `backend/feedback/views.py` – kirjautuminen, rekisteröityminen, uloskirjautuminen ja palautteen tallennus.
- `backend/feedback/models.py` – kategoriat, aiheet (slug-tunnisteineen) ja palautteet.
- `backend/feedback/topics.py` – aiheiden luku tietokannasta: lomakkeen vaihtoehdot, dashboardin kortit ja tulossivun suodatin.
- `backend/feedback/constants.py` – oletusravintolat ja ravintolakortin ulkoasu; migraatio `0006_seed_topics` lisää oletusravintolat tietokantaan ja `0007_restaurant_topics_only` poistaa muut kuin ravintolapalautteet. Myös migraatio `0003_add_restaurant_feedback_topics` ja komento `seed_restaurants` varmistavat viisi alkuperäistä ravintolaa.
- `backend/feedback/management/commands/seed_restaurants.py` – luo viisi alkuperäistä ravintolaa ilman että olemassa olevia aiheita ylikirjoitetaan.
- `backend/feedback/template_tags.py` – staattisten tiedostojen versiointitagi `static_v`, joka pitää CSS- ja JS-muutokset tuoreina kehityksessä.
- `backend/feedback/forms.py` – palautelomakkeen validointi ja tallennus.
- `backend/feedback/templates/feedback/` – Djangon HTML-templatet.
- `backend/feedback/static/` – CSS- ja JavaScript-tiedostot.
- `backend/requirements.txt` – Django ja WhiteNoise (staattisten tiedostojen tarjoilu tuotannossa).
- `backend/requirements-deploy.txt` – tuotannon lisäriippuvuus: gunicorn WSGI-palvelin.
- `deploy/` – Azure-julkaisun apurit: `setup-azure-vm.sh`, `feedback.service` (systemd) ja `nginx-feedback.conf` (nginx).
- `frontend/feedback-system-frontend_2026/` – erillinen staattinen frontend-versio ja käyttöliittymän demot; demon etusivu avautuu tiedostosta `index.html`.

## Paikallinen käyttöönotto

Suorita komennot `backend`-kansiossa.

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_restaurants
python manage.py createsuperuser
python manage.py runserver
```

macOS:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_restaurants
python manage.py createsuperuser
python manage.py runserver
```

Avaa selaimessa `http://127.0.0.1:8000/`.

`seed_restaurants` luo tarvittaessa viisi alkuperäistä ravintolaa eikä poista tai ylikirjoita olemassa olevia aiheita. Ylläpitäjä luodaan Django-komennolla `createsuperuser`; Django Admin on osoitteessa `/admin/`. SQLite-tietokantaa (`backend/db.sqlite3`) ei toimiteta versionhallinnassa, joten tietokanta syntyy komennolla `python manage.py migrate`.

Staattisen demon tunnus **admin / admin** toimii vain demossa, jossa rooli
tallennetaan selaimeen. Django-sovelluksessa kirjautuminen tarkistetaan aina
palvelimella: `Admin`-linkki näkyy vain käyttäjälle, jolla on `is_staff`-oikeus,
ja ylläpitäjän kirjautuminen vie suoraan ylläpidon koontinäytölle (`/staff/`).
Jos paikallisen ylläpitäjän salasana on unohtunut, sen voi vaihtaa
`backend`-kansiossa komennolla `python manage.py changepassword admin`.

## Sovelluksen käyttö

Julkaisun jälkeen sovellus on käytössä osoitteessa
<https://hamk-feedback-2026.spaincentral.cloudapp.azure.com/> tai <https://158.158.5.68/>. Asennusta ei
tarvitse tehdä – riittää, että avaat osoitteen selaimessa. Demo-kone on
käynnissä testijakson ajan.

1. **Rekisteröidy** etusivun `Register`-linkistä: valitse käyttäjätunnus,
   sähköposti ja salasana.
2. **Kirjaudu sisään** `Log In` -linkistä. Kirjautuneelle käyttäjälle valikko
   näyttää `Log Out` -painikkeen ja ylläpitäjälle myös `Admin`-linkin.
   Ylläpitäjä ohjataan kirjautumisen jälkeen suoraan ylläpidon koontinäytölle
   (`/staff/`) ja tavallinen käyttäjä etusivulle.
3. **Valitse ravintola** dashboardilta (`/dashboard/`). Sivulla on kortti
   jokaisesta aktiivisesta ravintolasta, joista palautetta voi antaa.
4. **Anna palaute** lomakkeella (`/feedback/`): aihe eli ravintola, arvosana
   1–5, positiivinen palaute, negatiivinen palaute ja kehitysehdotukset.
   Onnistunut lähetys vahvistetaan ilmoituksella, jossa on painikkeet
   tuloksiin ja uuden palautteen antamiseen. Uusi palaute samasta ravintolasta
   päivittää aiemman palautteen.
5. **Katso tulokset** `Results`-sivulta (`/results/`): keskiarvo,
   arvosanajakauma ja uusimmat kommentit. Sivu on julkinen, joten sen voi
   avata ilman kirjautumista.
6. **Ylläpitäjänä** (`is_staff`) näet `Admin`-valikon: `/staff/` (tilastot ja
   palautteiden poisto) ja `/staff/topics/` (ravintolan lisääminen, poisto
   käytöstä ja pysyvä poistaminen). Django Admin on osoitteessa `/admin/`.

Palautteen lähettäminen edellyttää kirjautumista. Kielivalinnan
(lippupainikkeet) ja vaalean/tumman teeman vaihto löytyvät sivujen
otsakkeesta, ja valittu kieli sekä teema säilyvät selaimessa sivulta toiselle.

## Keskeiset reitit

- `/` – etusivu
- `/login/` – kirjautuminen
- `/register/` – rekisteröityminen
- `/logout/` – uloskirjautuminen POST-pyynnöllä
- `/dashboard/` – palautekohteiden valinta (näyttää vain ravintolat, joista palautetta voi antaa)
- `/feedback/` – palautteen lähetys
- `/staff/` – ylläpidon koontinäyttö; vaatii kirjautuneen ylläpitäjän (`is_staff`). Kymmenen viimeisimmän palautteen taulukossa on `Delete`-painike, joka poistaa palautteen pysyvästi
- `/staff/topics/` – aiheiden hallinta: uuden ravintolan lisääminen, ravintolan poistaminen käytöstä (`Deactivate`/`Activate`) ja pysyvä poistaminen (`Delete`). Käytöstä poistettu ravintola ei enää näy lomakkeessa, mutta sen palautteet säilyvät ja ravintolan voi ottaa uudelleen käyttöön. `Delete` poistaa ravintolan ja sen palautteet pysyvästi
- `/results/` – palautekooste ja arvosanajakauma; sivu on julkinen, eli sen näkee ilman kirjautumista ja ylläpitäjän oikeuksia. Vanha osoite `/staff/results/` ohjaa pysyvästi tähän. Aihesuodattimen vaihtoehdot tulevat samoista aktiivisista aiheista kuin palautelomake, joten suodatin listaa vain aiheet, joista palautetta voi antaa

Palautteen lähetys edellyttää kirjautumista. Kirjautumaton käyttäjä ohjataan kirjautumissivulle, ja onnistuneen kirjautumisen jälkeen takaisin palautelomakkeeseen (`next`-parametri).

Ylläpidon sivut (`/staff/` ja `/staff/topics/`) edellyttävät `is_staff`-oikeutta. Tulossivu (`/results/`) on tarkoituksella julkinen.

## Testit

Suorita `backend`-kansiossa:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test feedback
```

## Huomio frontend-versiosta

`frontend/feedback-system-frontend_2026/` sisältää erillisen staattisen käyttöliittymäversion. Django-toiminnallisuudet, kuten käyttäjien ja palautteiden tallennus, toimivat backendin templatessa ja Django-palvelimen kautta.
