# Feedback System 2026

Responsiivinen palautesovelluksen käyttöliittymä HTML:llä, CSS:llä ja JavaScriptillä.

## Sivut
- `index.html` – etusivu; `about.html` – sovelluksen esittely.
- `dashboard.html` – valitse Course-, Website- tai Event Feedback.
- `feedback.html` – valitse aliaihe, anna 1–5 tähden arvio ja kommentit.
- `login.html` ja `register.html` – kirjautumis- ja rekisteröitymislomakkeet.
- `admin.html` – ylläpidon yhteenveto.
- `manage_topics.html` – aiheiden hallinnan demo.
- `feedback_results.html` – palautteiden esimerkkitulokset ja suodatus.

## Tiedostot
- `static/css/style.css` sisältää sivuston tyylit ja taustan animaation.
- `static/css/improvements.css` sisältää lisätyylejä.
- `static/js/main.js` sisältää mobiilivalikon ja demotoimintojen logiikan.
- `static/images/feedback-illustration.svg` on etusivun kuvitus.
- `templates/home.html` on Flaskille tarkoitettu etusivun template.

## Käynnistys
- Avaa projektikansio komentorivillä ja suorita `python -m http.server 8000`.
- Avaa selaimessa `http://localhost:8000`.
- Tämä kansio sisältää käyttöliittymän, ei Flask-backendiä tai tietokantaa.
- Kirjautuminen ja palautteiden tallennus vaativat backendin.
- Tulossivu käyttää esimerkkidataa; aiheet tallentuvat selaimen muistiin.
