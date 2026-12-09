const toggle = document.querySelector('.mobile-toggle');
const header = document.querySelector('.site-header');
if (toggle && header) {
  toggle.addEventListener('click', () => {
    const expanded = header.classList.toggle('menu-open');
    toggle.setAttribute('aria-expanded', String(expanded));
  });
}
// REKISTERÃ–ITYMISLOMAKKEEN TARKISTUS
// Varmistaa, ettÃ¤ salasana ja salasanan vahvistus vastaavat toisiaan.

const registerForm = document.getElementById("register-form");

// Tarkistus suoritetaan vain rekisterÃ¶itymissivulla.
if (registerForm) {

    registerForm.addEventListener("submit", function (event) {

        // Haetaan kÃ¤yttÃ¤jÃ¤n syÃ¶ttÃ¤mÃ¤t salasanat.
        const password = document.getElementById("password").value;

        const confirmPassword = document.getElementById("confirm-password").value;

        // Haetaan elementti, jossa mahdolliset virheet nÃ¤ytetÃ¤Ã¤n.
        const errorMessage = document.getElementById("register-error");

        // TyhjennetÃ¤Ã¤n aikaisempi virheilmoitus.
        errorMessage.textContent = "";

        // Tarkistetaan, vastaavatko salasanat toisiaan.
        if (password !== confirmPassword) {

            // EstetÃ¤Ã¤n lomakkeen lÃ¤hettÃ¤minen.
            event.preventDefault();

            // NÃ¤ytetÃ¤Ã¤n kÃ¤yttÃ¤jÃ¤lle virheilmoitus.
            errorMessage.textContent = "Passwords do not match!";

        } else if (false) {

            // Backend ei ole vielÃ¤ kÃ¤ytÃ¶ssÃ¤, joten estetÃ¤Ã¤n lÃ¤hetys.
            event.preventDefault();

            // Ilmoitetaan kÃ¤yttÃ¤jÃ¤lle, ettÃ¤ kyseessÃ¤ on esikatselu.
            errorMessage.textContent =
                "Registration will be available when the backend is connected.";

        }

    });

}
// ==================================================
// FEEDBACK RESULTS â€“ PALAUTTEIDEN TULOKSET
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
        label.textContent = rating + " \u2605";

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
        heading.textContent = item.topic_name + " – " + item.grade + "/5 \u2605";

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

    // PÃ¤ivittÃ¤Ã¤ tilastot valitun aiheen mukaan.
    function updateResults() {
        const selectedTopic = topicFilter.value;

        const filtered = selectedTopic === "all"
            ? feedbackItems
            : feedbackItems.filter(item => String(item.topic) === selectedTopic);

        const total = filtered.length;

        const sum = filtered.reduce(
            (result, item) => result + item.grade,
            0
        );

        const selectedStats = resultsData.topics.find(topic => String(topic.id) === selectedTopic);
        const average = selectedTopic === "all"
            ? (total > 0 ? (sum / total).toFixed(2) : "Ei palautteita")
            : (selectedStats && selectedStats.average ? selectedStats.average : "Ei palautteita");

        const topicCount = selectedTopic === "all"
            ? resultsData.topics.filter(topic => topic.total > 0).length
            : (selectedStats && selectedStats.total > 0 ? 1 : 0);

        // NÃ¤ytetÃ¤Ã¤n tilastot, jos vastaavat elementit lÃ¶ytyvÃ¤t.
        if (totalElement) totalElement.textContent = total;
        if (averageElement) averageElement.textContent = average;
        if (topicsElement) topicsElement.textContent = topicCount;
        if (countElement) countElement.textContent = total + " reviews";

        // PÃ¤ivitetÃ¤Ã¤n arvosanajakauma.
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

        // PÃ¤ivitetÃ¤Ã¤n palautekommentit.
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

    // PÃ¤ivitetÃ¤Ã¤n tulokset aina, kun kÃ¤yttÃ¤jÃ¤ vaihtaa aihetta.
    topicFilter.addEventListener("change", updateResults);

    // NÃ¤ytetÃ¤Ã¤n tietokannasta ladatut tilastot.
    updateResults();
})();
