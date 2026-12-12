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

## Demo-kirjautuminen ja ylläpitäjänäkymät

Staattisessa demossa ei ole palvelinpuolen kirjautumista, joten rooli
tallennetaan selaimeen.

- Kirjaudu `login.html`-sivulla tunnuksella **admin** (salasana on demo:ssa
  vapaa, esimerkiksi **admin**), niin ylläpitäjän linkit (Admin, Manage Topics)
  tulevat näkyviin ja sinut ohjataan `admin.html`-sivulle.
- Koska palvelinpuolen kirjautumista ei ole, demossa salasanaa ei tarkisteta:
  käyttäjänimi ratkaisee roolin. Oikeassa Django-sovelluksessa salasana
  tarkistetaan aina palvelimella.
- Millä tahansa muulla tunnuksella saa tavallisen käyttäjäroolin, eikä
  ylläpitolinkkejä näytetä. Tavallinen käyttäjä ohjataan `dashboard.html`-sivulle.
- `admin.html` ja `manage_topics.html` ohjaavat kirjautumattoman käyttäjän
  takaisin kirjautumissivulle.
- Log Out tyhjentää roolin. Demo-roolin voi vaihtaa myös URL-parametrilla
  `?role=admin` tai `?role=user`.
- Ylätunniste näyttää jokaisella sivulla saman rakenteen: kielivalitsin,
  sivuston nimi, navigaatio ja kirjautumispainikkeet. Roolin mukaan painikkeet
  ovat joko **Log In** / **Register** tai **Log Out**.
- Kirjautumispainikkeita ei kirjoiteta sivuille käsin: `main.js` piirtää ne
  tyhjään `.auth-actions`-säiliöön roolin mukaan. Näin kirjautumaton käyttäjä
  ei näe `Log Out` -painiketta millään sivulla. Myös `Results`-linkki on
  jokaisen sivun navigaatiossa, kuten Django-sovelluksessa.
- Avatussa mobiilivalikossa teemavalitsin ja kirjautumispainikkeet ovat
  keskitettynä omana rivinään. Painikkeet säilyttävät oman leveytensä, joten
  yksittäinen `Log Out` -painike ei veny koko rivin levyiseksi.
- Navigaatio rivittyy kapealla näytöllä tarvittaessa kahdelle riville, jotta
  kaikki kuusi linkkiä (myös Admin ja Manage Topics) pysyvät näkyvissä eikä
  yksikään linkki jää näytön reunan ulkopuolelle.

Oikeassa Django-sovelluksessa oikeudet tarkistetaan aina palvelimella
(`user.is_staff`), eikä selaimen tallentamaan rooliin pidä luottaa.

## Kielet ja teema
- Käyttöliittymän kielen voi valita englanniksi, suomeksi, ruotsiksi, venäjäksi, saksaksi tai tšekiksi.
- Kielivalinta näkyy avattavana valikkona sivujen otsakkeessa. Valinta tallennetaan selaimeen, ja se säilyy sivulta toiselle siirryttäessä.
- Auringon ja kuun kuvakkeella toimiva painike vaihtaa vaalean ja tumman teeman välillä.
- Teemavalinta tallennetaan selaimeen. Jos käyttäjä ei ole vielä valinnut teemaa, sivusto käyttää laitteen tumma/vaalea-asetusta.
- Kielivalitsin ja teemapainike ovat käytettävissä myös mobiilinäkymässä; sivuston navigaatio avataan mobiilivalikosta.

## Käynnistys
- Avaa projektikansio komentorivillä ja suorita `python -m http.server 8000`.
- Avaa selaimessa `http://localhost:8000`.
- Käytä mieluiten paikallista HTTP-palvelinta. Jos sivut avataan suoraan
  `file://`-osoitteina, selaimeen tallennettu kieli- ja teemavalinta ei
  välttämättä säily sivulta toiselle.
- Tämä kansio sisältää käyttöliittymän, ei Flask-backendiä tai tietokantaa.
- Kirjautuminen ja palautteiden tallennus vaativat backendin.
- Tulossivu käyttää esimerkkidataa; aiheet tallentuvat selaimen muistiin.
