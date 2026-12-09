# Feedback System 2026

HAMKin ravintolapalautesovellus. Varsinainen sovellus on Django backendissa; `frontend/` sisältää erillisen staattisen demon.

## Rakenne ja teknologiat

- `backend/feedback/`: Django-sovellus, mallit, lomakkeet, näkymät, testit ja staattiset tiedostot.
- `backend/feedback_project/`: Django-asetukset ja URL-reitit.
- SQLite tallennukseen ja Djangon ORM tietokantakyselyihin.
- Python 3.11+ ja Django 6.1 (ks. `backend/requirements.txt`).

## Paikallinen käyttöönotto

Suorita `backend`-hakemistossa.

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

Avaa `http://127.0.0.1:8000/`. `seed_restaurants` luo tarvittaessa viisi alkuperäistä ravintolaa eikä poista tai ylikirjoita olemassa olevia aiheita. Ylläpitäjä luodaan Django-komennolla `createsuperuser`; Django Admin on osoitteessa `/admin/`.

## Käyttö

Käyttäjä voi rekisteröityä, kirjautua sisään ja antaa palautetta aktiivisesta ravintolasta. Arvosana on 1–5 ja kolme kommenttikenttää ovat valinnaisia. Saman käyttäjän uusi palaute samasta ravintolasta päivittää aiemman rivin. Vain `is_staff`-käyttäjä näkee ylläpitonäkymät ja palautetulokset. Ravintoloita lisätään, muokataan ja poistetaan käytöstä salasanalla suojatussa Django Adminissa.

## Asetukset tuotantoon

Aseta ympäristömuuttujat ennen käynnistystä:

- `DJANGO_SECRET_KEY`: satunnainen salainen avain.
- `DJANGO_DEBUG=false`
- `DJANGO_ALLOWED_HOSTS`: pilkuilla eroteltu hostlista.
- `DJANGO_CSRF_TRUSTED_ORIGINS`: tarvittaessa pilkuilla erotellut `https://`-alkuiset origin-osoitteet.
- `DJANGO_SECURE_SSL_REDIRECT=true` HTTPS-palvelimen takana.

Paikallisesti kehitystila käynnistyy oletusarvoisesti ilman ympäristömuuttujia. Tuotannossa käytä HTTPS:ää, aseta salaiset avaimet palvelimen ympäristöön ja suorita `python manage.py collectstatic`. SQLite-tietokantaa ei toimiteta versionhallinnassa.

## Testit

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py test feedback
```

Viimeisimmät suoritetut tulokset dokumentoidaan tiedostoon [LOPPUTESTAUS.md](LOPPUTESTAUS.md).
