const toggle = document.querySelector('.mobile-toggle');
const header = document.querySelector('.site-header');
if (toggle && header) {
  toggle.addEventListener('click', () => {
    const expanded = header.classList.toggle('menu-open');
    toggle.setAttribute('aria-expanded', String(expanded));
  });
}

// ==================================================
// POISTON VAHVISTUS
// ==================================================

// Poistolomakkeet (esim. palautteen tai ravintolan poisto) kertovat
// vahvistuskysymyksen data-confirm-attribuutissa. Kysymys näytetään ennen
// lomakkeen lähettämistä, jotta vahingossa tehty poisto on mahdollista perua.
// Attribuutin teksti käännetään language.js-tiedostossa.
document.addEventListener("submit", function (event) {
    const message = event.target.dataset.confirm;

    if (message && !window.confirm(message)) {
        event.preventDefault();
    }
});

// REKISTERÖITYMISLOMAKKEEN TARKISTUS
// Varmistaa, että salasana ja salasanan vahvistus vastaavat toisiaan.

const registerForm = document.getElementById("register-form");

// Tarkistus suoritetaan vain rekisteröitymissivulla.
if (registerForm) {

    registerForm.addEventListener("submit", function (event) {

        // Haetaan käyttäjän syöttämät salasanat.
        const password = document.getElementById("password").value;

        const confirmPassword = document.getElementById("confirm-password").value;

        // Haetaan elementti, jossa mahdolliset virheet näytetään.
        const errorMessage = document.getElementById("register-error");

        // Tyhjennetään aikaisempi virheilmoitus.
        errorMessage.textContent = "";

        // Tarkistetaan, vastaavatko salasanat toisiaan.
        if (password !== confirmPassword) {

            // Estetään lomakkeen lähettäminen.
            event.preventDefault();

            // Näytetään käyttäjälle virheilmoitus.
            errorMessage.textContent = "Passwords do not match!";

        } else if (false) {

            // Backend ei ole vielä käytössä, joten estetään lähetys.
            event.preventDefault();

            // Ilmoitetaan käyttäjälle, että kyseessä on esikatselu.
            errorMessage.textContent =
                "Registration will be available when the backend is connected.";

        }

    });

}

// ==================================================
// FEEDBACK RESULTS – PALAUTTEIDEN TULOKSET
// ==================================================

// Toiminnallisuus suoritetaan vain Feedback Results -sivulla.
(function () {
    const topicFilter = document.getElementById("results-topic");

    if (!topicFilter) {
        return;
    }

    // Haetaan tulossivun elementit.
    const totalElement = document.getElementById("results-total");
    const averageElement = document.getElementById("results-average");
    const topicsElement = document.getElementById("results-topics");
    const distributionElement = document.getElementById("results-chart");
    const commentsElement = document.getElementById("results-comments");
    const countElement = document.getElementById("results-count-label");

    const resultsData = JSON.parse(document.getElementById("feedback-results-data").textContent);
    const feedbackItems = resultsData.feedback;

    // Muodostaa yhden arvosanajakauman palkin.
    function createBar(rating, count, total) {
        const row = document.createElement("div");
        row.className = "distribution-row";

        const label = document.createElement("span");
        label.textContent = rating + " ★";

        const track = document.createElement("div");
        track.className = "distribution-track";

        const fill = document.createElement("div");
        fill.className = "distribution-fill";
        fill.style.width = total > 0 ? (count / total * 100) + "%" : "0%";

        const value = document.createElement("span");
        value.textContent = String(count);

        track.appendChild(fill);
        row.append(label, track, value);

        return row;
    }

    // Luo palautteen kommenttikortin turvallisesti.
    function createComment(item) {
        const card = document.createElement("article");
        card.className = "result-comment-card";

        const heading = document.createElement("h3");
        heading.textContent = item.topic_name + " – " + item.grade + "/5 ★";

        card.appendChild(heading);

        [
            ["What was good?", item.good],
            ["What was bad?", item.bad],
            ["What could be improved?", item.ideas]
        ].forEach(function (entry) {
            const title = document.createElement("strong");
            title.textContent = entry[0];

            const text = document.createElement("p");
            text.textContent = entry[1];

            card.append(title, text);
        });

        return card;
    }

    // Päivittää tilastot valitun aiheen mukaan.
    function updateResults() {
        const selectedTopic = topicFilter.value;

        const filtered = selectedTopic === "all"
            ? feedbackItems
            : feedbackItems.filter(item => item.topic === selectedTopic);

        const total = filtered.length;

        const sum = filtered.reduce(
            (result, item) => result + item.grade,
            0
        );

        const selectedStats = resultsData.topics.find(topic => topic.slug === selectedTopic);
        // Tyhjä keskiarvo näytetään englanninkielisenä käännösavaimena, jonka
        // language.js kääntää valitulle kielelle.
        const average = selectedTopic === "all"
            ? (total > 0 ? (sum / total).toFixed(2) : "No feedback")
            : (selectedStats && selectedStats.average ? selectedStats.average : "No feedback");

        const topicCount = selectedTopic === "all"
            ? resultsData.topics.filter(topic => topic.total > 0).length
            : (selectedStats && selectedStats.total > 0 ? 1 : 0);

        // Näytetään tilastot, jos vastaavat elementit löytyvät.
        if (totalElement) totalElement.textContent = total;
        if (averageElement) averageElement.textContent = average;
        if (topicsElement) topicsElement.textContent = topicCount;
        if (countElement) countElement.textContent = total + " reviews";

        // Päivitetään arvosanajakauma.
        if (distributionElement) {
            distributionElement.replaceChildren();

            for (let rating = 5; rating >= 1; rating--) {
                const count = selectedTopic === "all"
                    ? filtered.filter(item => item.grade === rating).length
                    : (selectedStats ? selectedStats.distribution[rating - 1] : 0);

                distributionElement.appendChild(
                    createBar(rating, count, total)
                );
            }
        }

        // Päivitetään palautekommentit.
        if (commentsElement) {
            commentsElement.replaceChildren();

            if (total === 0) {
                const emptyMessage = document.createElement("p");
                emptyMessage.textContent = "No feedback available for this topic.";
                commentsElement.appendChild(emptyMessage);
            } else {
                filtered.forEach(function (item) {
                    commentsElement.appendChild(createComment(item));
                });
            }
        }
    }

    // Päivitetään tulokset aina, kun käyttäjä vaihtaa aihetta.
    topicFilter.addEventListener("change", updateResults);

    // Näytetään tietokannasta ladatut tilastot.
    updateResults();
})();

// ==================================================
// PALAUTTEEN TALLENNUS – VAHVISTUSILMOITUS
// ==================================================

// Ilmoitus renderöidään palvelimella, kun palaute on tallennettu. Tämä
// skripti hoitaa sulkemisen ja fokuksen, jotta ilmoitus on helppo ja
// esteetön käyttää myös näppäimistöllä.
(function () {
    const overlay = document.querySelector("[data-success-dialog]");

    if (!overlay) {
        return;
    }

    const card = overlay.querySelector(".feedback-success-card");
    const closeTargets = overlay.querySelectorAll("[data-success-close]");
    const topicField = document.getElementById("feedback-topic");

    let isOpen = true;

    // Taustasivu ei vierity ilmoituksen ollessa auki.
    document.body.classList.add("has-success-dialog");

    // Sulkee ilmoituksen ja palauttaa fokuksen lomakkeeseen.
    function closeOverlay(event) {
        if (!isOpen) {
            return;
        }

        if (event) {
            event.preventDefault();
        }

        isOpen = false;

        overlay.remove();
        document.body.classList.remove("has-success-dialog");

        if (topicField) {
            topicField.focus();
        }
    }

    closeTargets.forEach((target) => {
        target.addEventListener("click", closeOverlay);
    });

    // Taustaa klikkaamalla ilmoitus sulkeutuu.
    overlay.addEventListener("click", (event) => {
        if (!card.contains(event.target)) {
            closeOverlay(event);
        }
    });

    // Escape sulkee ilmoituksen ja Tab kiertää vain ilmoituksen sisällä.
    document.addEventListener("keydown", (event) => {
        if (!isOpen) {
            return;
        }

        if (event.key === "Escape") {
            closeOverlay(event);
            return;
        }

        if (event.key !== "Tab") {
            return;
        }

        const focusables = Array.from(
            overlay.querySelectorAll("a[href], button:not([disabled])")
        );

        if (focusables.length === 0) {
            return;
        }

        const first = focusables[0];
        const last = focusables[focusables.length - 1];

        if (event.shiftKey && (document.activeElement === first || document.activeElement === card)) {
            event.preventDefault();
            last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
            event.preventDefault();
            first.focus();
        }
    });

    // Fokus siirtyy ilmoitukseen, jotta ruudunlukija lukee sen heti.
    card.focus();
})();

