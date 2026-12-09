# Lopputestaus

Testauspäivä: 9.12.2026

## Automaattiset testit

- `python manage.py check`: onnistui, ei järjestelmävirheitä.
- `python manage.py makemigrations --check --dry-run`: onnistui, mallimuutoksia ei odota migraatiota.
- `python manage.py migrate`: onnistui, migraatiot olivat jo ajan tasalla.
- `python manage.py test feedback`: 74 testiä suoritettu ja läpäisty.

Testit tarkistavat rekisteröitymisen ja virheellisen salasanan, kirjautumisen ja POST-uloskirjautumisen, palautteen kirjautumisvaatimuksen, arvosanan ja aiheen palvelinvalidoinnin, aktiivisten aiheiden listauksen, palautteen päivityksen ja käyttäjäkohtaisuuden, ylläpitosivujen käyttöoikeudet (`is_staff`), julkisen tulossivun ja vanhan `/staff/results/`-osoitteen pysyvän uudelleenohjauksen, tilastot, tyhjän tilan sekä alustamiskomennon idempotenssin.

## Manuaalinen ja selainvarmennus

Chrome-työpöytäselaimessa avattiin etusivu, dashboard ja rekisteröitymislomake. Dashboardissa näkyivät tietokannan viisi aktiivista ravintolaa. Rekisteröitymislomakkeen lähettämistä ja kirjautuneen käyttäjän koko käyttöpolkua ei vahvistettu selaimessa. Firefoxia, Android Chromea ja iOS Safaria ei testattu. Palvelua ei julkaistu eikä tuotantokäyttöönottoa testattu. `migrate` ajettiin paikalliseen kehitystietokantaan sekä erilliseen väliaikaiseen testitietokantaan.

## Tunnettu rajoitus

Yhdeksän Django-sivun visuaalista, näppäimistö- ja mobiilitarkastusta ei tehty selaimessa. Sovelluksen lopullista julkaisua ei voi todeta ilman käyttöönottoa ja selaintestausta.
