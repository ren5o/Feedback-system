// ==================================================
// DEMO-ROOLI JA YLLÄPITONÄKYMIEN SUOJAUS
// ==================================================

// Staattisessa demossa ei ole palvelinpuolen kirjautumista, joten rooli
// tallennetaan selaimeen. Varsinaisessa Django-sovelluksessa oikeudet
// tarkistetaan aina palvelimella (user.is_staff).
(function () {
    const roleStorageKey = "feedback-system-demo-role";
    const adminPages = ["admin.html", "manage_topics.html"];
    const isFileProtocol = window.location.protocol === "file:";

    // localStorage ei ole käytettävissä esimerkiksi silloin, kun demo
    // avataan suoraan tiedostona. Silloin rooli kuljetetaan URL-parametrissa.
    let roleStorageAvailable = true;

    // Lukee tallennetun roolin. Tuntematon arvo tarkoittaa kirjautumatonta.
    function readRole() {
        try {
            const role = localStorage.getItem(roleStorageKey);
            return role === "admin" || role === "user" ? role : "guest";
        } catch (error) {
            roleStorageAvailable = false;
            console.error("Roolin lukeminen epäonnistui:", error);
            return "guest";
        }
    }

    // Tallentaa roolin. Palauttaa false, jos selain estää tallennuksen.
    function saveRole(role) {
        try {
            if (role === "guest") {
                localStorage.removeItem(roleStorageKey);
            } else {
                localStorage.setItem(roleStorageKey, role);
            }
            return true;
        } catch (error) {
            roleStorageAvailable = false;
            console.error("Roolin tallentaminen epäonnistui:", error);
            return false;
        }
    }

    // Palauttaa nykyisen sivun tiedostonimen, esimerkiksi "admin.html".
    function getCurrentPage() {
        return window.location.pathname.split("/").pop() || "index.html";
    }

    // Sallii vain saman kansion HTML-sivut, jotta next-parametria ei voi
    // käyttää ohjaamaan käyttäjää ulkopuoliselle sivustolle. Kirjautumis-
    // ja rekisteröitymissivut ohitetaan, jotta next ei aiheuta silmukkaa.
    function getSafeNextPage(value) {
        const page = (value || "").toLowerCase();

        if (!/^[a-z0-9_-]+\.html$/.test(page)) {
            return "dashboard.html";
        }

        return page === "login.html" || page === "register.html"
            ? "dashboard.html"
            : page;
    }

    // Lisää roolin sivun osoitteeseen. Tämä pitää kirjautumisen toimivana
    // myös silloin, kun localStorage ei säily sivujen välillä.
    function addRoleToPage(page, currentRole) {
        if (currentRole !== "admin" && currentRole !== "user") {
            return page;
        }
        const separator = page.includes("?") ? "&" : "?";
        return `${page}${separator}role=${encodeURIComponent(currentRole)}`;
    }

    // Välittää roolin eteenpäin paikallisissa linkeissä, jos selaimeen
    // tallentaminen ei ole käytettävissä.
    function addRoleToLocalLinks(currentRole) {
        if (currentRole === "guest") {
            return;
        }
        if (!isFileProtocol && roleStorageAvailable) {
            return;
        }

        document.querySelectorAll("a[href]").forEach(function (link) {
            if (link.hasAttribute("data-logout") || link.closest(".auth-actions")) {
                return;
            }

            const href = link.getAttribute("href");
            if (!href || !/^[^?#]+\.html(?:[?#].*)?$/i.test(href)) {
                return;
            }
            if (/[?&]role=/.test(href)) {
                return;
            }

            const [pathAndQuery, hash = ""] = href.split("#");
            const separator = pathAndQuery.includes("?") ? "&" : "?";
            const nextHref = `${pathAndQuery}${separator}role=${encodeURIComponent(currentRole)}`;
            link.setAttribute("href", `${nextHref}${hash ? `#${hash}` : ""}`);
        });
    }

    // Piirtää ylätunnisteen kirjautumispainikkeet sivuille, joilla ei ole
    // omia painikkeita (esimerkiksi About). Näin ylätunniste näyttää samalta
    // kuin muilla sivuilla: kirjautumaton näkee Log In- ja Register-linkit
    // ja kirjautunut käyttäjä Log Out -painikkeen. Kirjautumis- ja
    // rekisteröitymissivuilla painikkeita ei lisätä, koska ne ohjaisivat
    // samalle sivulle.
    function renderHeaderAuthActions(currentRole) {
        const actions = document.querySelector(".site-header .auth-actions");
        const currentPage = getCurrentPage();

        if (!actions) {
            return;
        }
        if (currentPage === "login.html" || currentPage === "register.html") {
            return;
        }

        // Sivuilla, joilla on jo omat painikkeet, ei muuteta mitään.
        if (actions.querySelector(".btn")) {
            return;
        }

        if (currentRole === "guest") {
            const loginLink = document.createElement("a");
            loginLink.href = "login.html";
            loginLink.className = "btn btn-outline";
            loginLink.textContent = "Log In";

            const registerLink = document.createElement("a");
            registerLink.href = "register.html";
            registerLink.className = "btn btn-light";
            registerLink.textContent = "Register";

            actions.append(loginLink, registerLink);
            return;
        }

        const logoutLink = document.createElement("a");
        logoutLink.href = "index.html";
        logoutLink.className = "btn btn-outline";
        logoutLink.textContent = "Log Out";
        // data-logout saa main.js:n uloskirjautumiskäsittelijän.
        logoutLink.dataset.logout = "";

        actions.appendChild(logoutLink);
    }

    // ?role=admin tai ?role=user mahdollistaa demo-roolin vaihtamisen
    // ilman kirjautumislomaketta.
    const query = new URLSearchParams(window.location.search);
    const requestedRole = query.get("role");
    let role;

    if (requestedRole === "admin" || requestedRole === "user") {
        saveRole(requestedRole);
        // URL-parametri on tässä ensisijainen, jotta rooli toimii myös
        // silloin, kun localStorage ei ole käytettävissä.
        role = requestedRole;
    } else if (isFileProtocol) {
        // Tiedostona avatessa selaimen tallennus voi olla tiedostokohtainen,
        // joten vanhaa roolia ei käytetä. Rooli kulkee linkkien mukana.
        role = "guest";
    } else {
        role = readRole();
    }

    const isAdmin = role === "admin";

    // CSS piilottaa [data-admin-only]-linkit, kun body ei ole .is-admin.
    document.body.classList.toggle("is-admin", isAdmin);

    // Ylläpitosivut vaativat demo-roolin. Oikeassa Django-sovelluksessa
    // saman tarkistuksen tekee palvelin (is_staff).
    if (document.body.dataset.adminPage === "true" && !isAdmin) {
        const nextPage = encodeURIComponent(getCurrentPage());
        window.location.replace(`login.html?next=${nextPage}`);
        return;
    }

    // Ylätunnisteen painikkeet piirretään vasta tässä, jotta demo-rooli on
    // varmasti selvitetty (esimerkiksi ?role=admin tai localStorage).
    renderHeaderAuthActions(role);

    const loginForm = document.getElementById("login-form");

    if (loginForm) {
        const loginError = document.getElementById("login-error");

        loginForm.addEventListener("submit", function (event) {
            event.preventDefault();

            if (loginError) {
                loginError.textContent = "";
            }

            const usernameInput = document.getElementById("username");
            const passwordInput = document.getElementById("password");

            if (!usernameInput || !passwordInput) {
                return;
            }

            const username = usernameInput.value;
            const wantsAdmin = username.trim().toLowerCase() === "admin";

            // Demo: admin-tunnuksella saa ylläpitäjän roolin riippumatta
            // salasanasta, koska demossa ei ole palvelinpuolen tarkistusta.
            // Muut tunnukset saavat tavallisen käyttäjäroolin.
            const isAdminLogin = wantsAdmin;
            const nextRole = isAdminLogin ? "admin" : "user";

            // Ylläpitäjä ohjataan oletuksena ylläpitäjän koontinäytölle.
            const requestedNext = query.get("next");
            const nextPage = requestedNext
                ? getSafeNextPage(requestedNext)
                : nextRole === "admin" ? "admin.html" : "dashboard.html";

            // Tavallista käyttäjää ei päästetä ylläpitosivulle. Roolia ei
            // tallenneta, jotta käyttäjä ei jää kirjautuneeksi kesken
            // epäonnistuneen siirtymän.
            if (adminPages.includes(nextPage) && nextRole !== "admin") {
                if (loginError) {
                    loginError.textContent =
                        "Administration pages require an admin account. " +
                        "Log in with the username admin.";
                }
                return;
            }

            const roleSaved = saveRole(nextRole);

            // Jos rooli ei tallentunut selaimeen, se varmistetaan vielä
            // seuraavan sivun URL-parametrilla.
            window.location.href = roleSaved && !isFileProtocol
                ? nextPage
                : addRoleToPage(nextPage, nextRole);
        });
    }

    // Uloskirjautuminen tyhjentää demo-roolin, jolloin ylläpitolinkit
    // piilotetaan ja ylläpitosivut sulkeutuvat.
    document.querySelectorAll("a[data-logout]").forEach(function (link) {
        link.addEventListener("click", function () {
            saveRole("guest");
            document.body.classList.remove("is-admin");
        });
    });

    // language.js lisää osan linkeistä vasta tämän jälkeen, joten rooli
    // välitetään linkkeihin vasta DOM:n valmistuttua.
    if (document.readyState === "complete") {
        addRoleToLocalLinks(role);
    } else {
        window.addEventListener("DOMContentLoaded", function () {
            addRoleToLocalLinks(role);
        });
    }
})();

(function () {
  const toggle = document.querySelector('.mobile-toggle');
  const header = document.querySelector('.site-header');

  if (!toggle || !header) {
    return;
  }

  toggle.addEventListener('click', () => {
    const expanded = header.classList.toggle('menu-open');
    toggle.setAttribute('aria-expanded', String(expanded));
  });
})();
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

        } else {

            // Backend ei ole vielä käytössä, joten estetään lähetys.
            event.preventDefault();

            // Ilmoitetaan käyttäjälle, että kyseessä on esikatselu.
            errorMessage.textContent =
                "Registration will be available when the backend is connected.";

        }

    });

}
// ==================================================
// MANAGE TOPICS – AIHEIDEN HALLINTA
// ==================================================

// Rajataan muuttujat oman funktion sisälle,
// jotta ne eivät aiheuta ristiriitoja muun JavaScriptin kanssa.
(function () {

    // Haetaan aiheiden hallintalomake.
    const topicForm = document.getElementById("topic-form");

    // Suoritetaan toiminnallisuus vain Manage Topics -sivulla.
    if (!topicForm) {
        return;
    }

    // Haetaan lomakkeen ja taulukon elementit.
    const nameInput = document.getElementById("topic-name");
    const descriptionInput = document.getElementById("topic-description");
    const activeInput = document.getElementById("topic-active");

    const tableBody = document.getElementById("topics-table-body");
    const topicsCount = document.getElementById("topics-count");
    const topicMessage = document.getElementById("topic-message");

    const submitButton = document.getElementById("topic-submit");
    const cancelButton = document.getElementById("topic-cancel");
    const formTitle = document.getElementById("topic-form-title");

    // Selaimen localStorage-tallennuksessa käytettävä avain.
    // Tämä on vain frontend-esikatselua varten.
    const storageKey = "feedback-system-demo-topics";

    // Esimerkkiaiheet, jotka näytetään ensimmäisellä käyttökerralla.
    const defaultTopics = [
        {
            id: "course",
            name: "Course Feedback",
            description: "Feedback about courses and teaching.",
            is_active: true
        },
        {
            id: "website",
            name: "Website Feedback",
            description: "Feedback about website usability.",
            is_active: true
        },
        {
            id: "event",
            name: "Event Feedback",
            description: "Feedback about events.",
            is_active: true
        }
    ];

    // Säilyttää muokattavan aiheen tunnisteen.
    // null tarkoittaa uuden aiheen lisäämistä.
    let editingTopicId = null;

    // Lukee tallennetut aiheet selaimesta.
    function loadTopics() {

        try {
            const savedTopics = localStorage.getItem(storageKey);

            if (savedTopics !== null) {
                const parsedTopics = JSON.parse(savedTopics);

                if (Array.isArray(parsedTopics)) {
                    return parsedTopics;
                }
            }

        } catch (error) {
            // Jos tallennettu tieto on virheellinen,
            // käytetään oletusaiheita.
            console.error("Aiheiden lataaminen epäonnistui:", error);
        }

        return defaultTopics.map(topic => ({ ...topic }));
    }

    // Tallentaa aiheet selaimen paikalliseen muistiin.
    function saveTopics() {

        try {
            localStorage.setItem(storageKey, JSON.stringify(topics));
            return true;

        } catch (error) {
            console.error("Aiheiden tallennus epäonnistui:", error);

            topicMessage.textContent =
                "Topics could not be saved in this browser.";

            return false;
        }
    }

    // Ladataan aiheet muistiin.
    let topics = loadTopics();

    // Luo taulukkoon uuden solun turvallisesti.
    // textContent estää käyttäjän HTML-koodin suorittamisen.
    function createCell(row, content, className = "") {

        const cell = document.createElement("td");

        cell.textContent = content;

        if (className) {
            cell.className = className;
        }

        row.appendChild(cell);

        return cell;
    }

    // Luo taulukon toimintopainikkeen.
    function createActionButton(text, className, action, topicId) {

        const button = document.createElement("button");

        button.type = "button";
        button.textContent = text;
        button.className = className;

        // Tallennetaan toiminto ja aiheen tunniste data-attribuutteihin.
        button.dataset.action = action;
        button.dataset.id = topicId;

        return button;
    }

    // Päivittää aiheluettelon näkyviin.
    function renderTopics() {

        // Poistetaan edelliset taulukkorivit.
        tableBody.replaceChildren();

        // Näytetään aiheiden kokonaismäärä.
        topicsCount.textContent =
            topics.length + (topics.length === 1 ? " Topic" : " Topics");

        // Näytetään viesti, jos aiheita ei ole.
        if (topics.length === 0) {

            const row = document.createElement("tr");

            const cell = document.createElement("td");
            cell.colSpan = 4;
            cell.textContent = "No topics available.";

            row.appendChild(cell);
            tableBody.appendChild(row);

            return;
        }

        // Luodaan taulukkorivi jokaiselle aiheelle.
        topics.forEach(function (topic) {

            const row = document.createElement("tr");

            // AIHEEN NIMI
            createCell(row, topic.name, "topic-name-cell");

            // AIHEEN KUVAUS
            createCell(row, topic.description);

            // AIHEEN TILA
            const statusCell = document.createElement("td");

            const statusBadge = document.createElement("span");

            statusBadge.className =
                topic.is_active
                    ? "topic-status active"
                    : "topic-status inactive";

            statusBadge.textContent =
                topic.is_active ? "Active" : "Inactive";

            statusCell.appendChild(statusBadge);
            row.appendChild(statusCell);

            // TOIMINTOPAINIKKEET
            const actionsCell = document.createElement("td");

            const actionsContainer = document.createElement("div");
            actionsContainer.className = "topic-table-actions";

            // Muokkauspainike.
            const editButton = createActionButton(
                "Edit",
                "topic-edit-btn",
                "edit",
                topic.id
            );

            // Aiheen aktivointi tai käytöstä poistaminen.
            const toggleButton = createActionButton(
                topic.is_active ? "Deactivate" : "Activate",
                "topic-toggle-btn",
                "toggle",
                topic.id
            );

            actionsContainer.appendChild(editButton);
            actionsContainer.appendChild(toggleButton);

            actionsCell.appendChild(actionsContainer);
            row.appendChild(actionsCell);

            tableBody.appendChild(row);
        });
    }

    // Palauttaa lomakkeen uuden aiheen lisäämistilaan.
    function resetForm() {

        topicForm.reset();

        editingTopicId = null;

        formTitle.textContent = "Add New Topic";
        submitButton.textContent = "Add Topic";

        cancelButton.hidden = true;
        activeInput.checked = true;
    }

    // Täyttää lomakkeen muokattavan aiheen tiedoilla.
    function editTopic(topicId) {

        const topic = topics.find(item => item.id === topicId);

        if (!topic) {
            return;
        }

        editingTopicId = topic.id;

        nameInput.value = topic.name;
        descriptionInput.value = topic.description;
        activeInput.checked = topic.is_active;

        formTitle.textContent = "Edit Topic";
        submitButton.textContent = "Save Changes";

        cancelButton.hidden = false;

        topicMessage.textContent = "";

        // Siirretään näkymä ja näppäimistön fokus lomakkeeseen.
        nameInput.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

        nameInput.focus();
    }

    // Vaihtaa aiheen aktiivisuustilan.
    function toggleTopic(topicId) {

        const topic = topics.find(item => item.id === topicId);

        if (!topic) {
            return;
        }

        topic.is_active = !topic.is_active;

        saveTopics();
        renderTopics();

        topicMessage.textContent =
            topic.is_active
                ? "Topic activated successfully."
                : "Topic deactivated successfully.";
    }

    // Käsitellään uuden aiheen lisääminen ja aiheen muokkaaminen.
    topicForm.addEventListener("submit", function (event) {

        // Estetään tavallinen lomakkeen lähettäminen.
        // Myöhemmin Flask käsittelee tämän palvelimella.
        event.preventDefault();

        // Haetaan ja siistitään syötetyt tiedot.
        const name = nameInput.value.trim();
        const description = descriptionInput.value.trim();
        const isActive = activeInput.checked;

        // Tarkistetaan tyhjät kentät.
        if (!name || !description) {

            topicMessage.textContent =
                "Please fill in all required fields.";

            return;
        }

        // Tarkistetaan, muokataanko olemassa olevaa aihetta.
        if (editingTopicId !== null) {

            const topic = topics.find(
                item => item.id === editingTopicId
            );

            if (!topic) {
                return;
            }

            topic.name = name;
            topic.description = description;
            topic.is_active = isActive;

            topicMessage.textContent =
                "Topic updated successfully.";

        } else {

            // Luodaan uudelle aiheelle yksilöllinen tunniste.
            const newTopic = {
                id: crypto.randomUUID(),
                name: name,
                description: description,
                is_active: isActive
            };

            // Lisätään aihe listaan.
            topics.push(newTopic);

            topicMessage.textContent =
                "Topic added successfully.";
        }

        // Tallennetaan ja päivitetään luettelo.
        saveTopics();
        renderTopics();

        // Tyhjennetään lomake seuraavaa toimintoa varten.
        resetForm();
    });

    // Käsitellään taulukon painikkeet yhdellä tapahtumankuuntelijalla.
    tableBody.addEventListener("click", function (event) {

        const button = event.target.closest("button[data-action]");

        if (!button) {
            return;
        }

        const topicId = button.dataset.id;
        const action = button.dataset.action;

        if (action === "edit") {
            editTopic(topicId);
        }

        if (action === "toggle") {
            toggleTopic(topicId);
        }
    });

    // Peruuttaa aiheen muokkaamisen.
    cancelButton.addEventListener("click", function () {

        resetForm();

        topicMessage.textContent = "Editing cancelled.";
    });

    // Näytetään aiheet, kun sivu avautuu.
    renderTopics();

})();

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

    // Esimerkkipalautteet käyttöliittymän testaamista varten.
    // Nämä eivät ole oikeita tietokantaan tallennettuja palautteita.
    const feedbackItems = [
        { topic: "pippuri-pannu", grade: 5, good: "Friendly service.", bad: "The restaurant was busy.", ideas: "Add more seating." },
        { topic: "kuulas-kallio", grade: 4, good: "Tasty food.", bad: "Waiting time was long.", ideas: "Improve order handling." },
        { topic: "satamasilta-bistro", grade: 5, good: "Great atmosphere.", bad: "Limited menu options.", ideas: "Add seasonal dishes." },
        { topic: "metsamarja", grade: 3, good: "Nice location.", bad: "Service was inconsistent.", ideas: "Improve staff availability." },
        { topic: "kultainen-kettu", grade: 4, good: "Good overall experience.", bad: "The dining area was noisy.", ideas: "Improve the seating layout." }
    ];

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
        heading.textContent = item.topic + " – " + item.grade + "/5 ★";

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

        const average = total > 0 ? (sum / total).toFixed(1) : "–";

        const topicCount = new Set(filtered.map(item => item.topic)).size;

        // Näytetään tilastot, jos vastaavat elementit löytyvät.
        if (totalElement) totalElement.textContent = total;
        if (averageElement) averageElement.textContent = average;
        if (topicsElement) topicsElement.textContent = topicCount;
        if (countElement) countElement.textContent = total + " reviews";

        // Päivitetään arvosanajakauma.
        if (distributionElement) {
            distributionElement.replaceChildren();

            for (let rating = 5; rating >= 1; rating--) {
                const count = filtered.filter(
                    item => item.grade === rating
                ).length;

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

    // Näytetään esimerkkitilastot sivun avautuessa.
    updateResults();
})();
