# Feedback System 2026

Responsiivinen palautesovelluksen käyttöliittymä HTML:llä, CSS:llä ja JavaScriptillä.

## Sivut
- `index.html` – etusivu; `about.html` – sovelluksen esittely.
- `dashboard.html` – valitse ravintolapalaute (Restaurant Feedback).
- `feedback.html` – valitse aliaihe, anna 1–5 tähden arvio ja kommentit.
- `login.html` ja `register.html` – kirjautumis- ja rekisteröitymislomakkeet.
- `admin.html` – ylläpidon yhteenveto.
- `manage_topics.html` – aiheiden hallinnan demo.
- `feedback_results.html` – palautteiden esimerkkitulokset ja suodatus.

## Tiedostot
- `static/css/style.css` sisältää sivuston tyylit, taustan animaation sekä vaalean ja tumman teeman.
- `static/css/improvements.css` sisältää lisätyylejä.
- `static/js/main.js` sisältää mobiilivalikon ja demotoimintojen logiikan.
- `static/js/language.js` sisältää kielivalinnan ja teemanvaihdon kaikille käyttöliittymäsivuille.
- `static/images/feedback-illustration.svg` on etusivun kuvitus.
- `templates/home.html` on Flaskille tarkoitettu etusivun template.

## Kielet ja teema
- Käyttöliittymän kielen voi valita englanniksi, suomeksi, ruotsiksi, venäjäksi, saksaksi tai tšekiksi.
- Kielivalinta näkyy lippupainikkeina sivujen otsakkeessa. Valinta tallennetaan selaimeen, ja se säilyy sivulta toiselle siirryttäessä.
- Auringon ja kuun kuvakkeella toimiva painike vaihtaa vaalean ja tumman teeman välillä.
- Teemavalinta tallennetaan selaimeen. Jos käyttäjä ei ole vielä valinnut teemaa, sivusto käyttää laitteen tumma/vaalea-asetusta.
- Kielivalitsin ja teemapainike ovat käytettävissä myös mobiilinäkymässä; sivuston navigaatio avataan mobiilivalikosta.

## Käynnistys
- Avaa projektikansio komentorivillä ja suorita `python -m http.server 8000`.
- Avaa selaimessa `http://localhost:8000`.
- Tämä kansio sisältää käyttöliittymän, ei Flask-backendiä tai tietokantaa.
- Kirjautuminen ja palautteiden tallennus vaativat backendin.
- Tulossivu käyttää esimerkkidataa; aiheet tallentuvat selaimen muistiin.
