"""Staattisten tiedostojen versiointi kehityksen ajaksi.

runserver tarjoilee staattiset tiedostot ilman Cache-Control-otsaketta, jolloin
selain saa käyttää välimuistissa olevaa kopiota pitkäänkin (ns. heuristinen
välimuisti). Silloin CSS- tai JS-muutokset eivät näy tavallisella sivun
uudelleenlatauksella.

Tämä tagi lisää tiedoston URL:iin sen muokkausajan, joten selain hakee tiedoston
uudelleen heti kun sitä on muokattu:

    {% load static_version %}
    <link rel="stylesheet" href="{% static_v 'css/style.css' %}">

Tagi rekisteröidään `libraries`-asetuksella (feedback_project/settings.py), joten
erillistä templatetags-pakettia ei tarvita.
"""

import os

from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def static_v(path):
    """Palauttaa staattisen tiedoston URL:n ja muokkausajan versiona."""
    url = static(path)
    absolute_path = finders.find(path)

    if not absolute_path:
        return url

    version = int(os.path.getmtime(absolute_path))

    return f"{url}?v={version}"
