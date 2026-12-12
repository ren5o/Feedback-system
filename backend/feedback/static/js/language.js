(function () {
    const translations = {
        en: {
            pageTitle: "About – Feedback System",
            chooseLanguage: "Choose language",
            openMenu: "Open menu",
            mainNavigation: "Main navigation",
            home: "Home",
            about: "About",
            feedback: "Feedback",
            admin: "Admin",
            results: "Results",
            projectLabel: "ABOUT OUR PROJECT",
            aboutTitle: "About Feedback System",
            aboutIntro: "A simple and modern platform for collecting feedback and turning ideas into improvements.",
            whatIsTitle: "What Is Feedback System?",
            whatIsFirst: "Feedback System is a web application designed to make collecting and managing feedback easier. Users can share their experiences, rate different topics and suggest improvements.",
            whatIsSecond: "The application provides an administration interface for managing feedback topics and reviewing feedback results.",
            howItWorks: "How It Works",
            stepOneTitle: "Create an Account",
            stepOneText: "Register and log in to access the feedback system.",
            stepTwoTitle: "Choose a Topic",
            stepTwoText: "Select the restaurant you want to review.",
            stepThreeTitle: "Give Feedback",
            stepThreeText: "Choose a rating from 1 to 5 and share what was good, bad and what could be improved.",
            keyFeatures: "Key Features",
            ratingsTitle: "★ Ratings",
            ratingsText: "Give clear ratings using a five-point scale.",
            writtenTitle: "✎ Written Feedback",
            writtenText: "Share positive experiences, problems and development ideas.",
            analysisTitle: "▥ Feedback Analysis",
            analysisText: "Explore feedback summaries, average ratings and rating distributions in the admin interface.",
            projectInfoTitle: "About the Project",
            projectInfoFirst: "Feedback System is a student project developed in 2026 as part of web application studies at Häme University of Applied Sciences (HAMK).",
            projectInfoSecond: "The project focuses on web development, relational databases, responsive design and practical software development.",
            developmentNote: "The application is currently under development. Some features are demonstrated using sample data.",
            getStarted: "Get Started →",
            backHome: "Back to Home"
        },
        fi: {
            pageTitle: "Tietoa – Feedback System",
            chooseLanguage: "Valitse kieli",
            openMenu: "Avaa valikko",
            mainNavigation: "Päänavigaatio",
            home: "Etusivu",
            about: "Tietoa",
            feedback: "Palaute",
            admin: "Ylläpito",
            results: "Tulokset",
            projectLabel: "TIETOA PROJEKTISTAMME",
            aboutTitle: "Tietoa Feedback Systemistä",
            aboutIntro: "Helppokäyttöinen ja moderni alusta palautteen keräämiseen ja ideoiden muuttamiseen parannuksiksi.",
            whatIsTitle: "Mikä on Feedback System?",
            whatIsFirst: "Feedback System on verkkosovellus, joka helpottaa palautteen keräämistä ja hallintaa. Käyttäjät voivat jakaa kokemuksiaan, arvioida eri aiheita ja ehdottaa parannuksia.",
            whatIsSecond: "Sovelluksessa on ylläpitonäkymä palautekohteiden hallintaan ja palautetulosten tarkasteluun.",
            howItWorks: "Näin se toimii",
            stepOneTitle: "Luo käyttäjätili",
            stepOneText: "Rekisteröidy ja kirjaudu sisään käyttääksesi palautejärjestelmää.",
            stepTwoTitle: "Valitse aihe",
            stepTwoText: "Valitse ravintola, jota haluat arvioida.",
            stepThreeTitle: "Anna palautetta",
            stepThreeText: "Anna arvosana asteikolla 1–5 ja kerro, mikä oli hyvää, mikä huonoa ja mitä voisi parantaa.",
            keyFeatures: "Tärkeimmät ominaisuudet",
            ratingsTitle: "★ Arvioinnit",
            ratingsText: "Anna selkeä arvio viisiportaisella asteikolla.",
            writtenTitle: "✎ Kirjallinen palaute",
            writtenText: "Jaa myönteisiä kokemuksia, ongelmia ja kehitysideoita.",
            analysisTitle: "▥ Palautteen analysointi",
            analysisText: "Tutustu palautekoosteisiin, keskiarvoihin ja arvosanojen jakaumiin ylläpitonäkymässä.",
            projectInfoTitle: "Tietoa projektista",
            projectInfoFirst: "Feedback System on opiskelijaprojekti, joka toteutetaan vuonna 2026 osana Hämeen ammattikorkeakoulun (HAMK) web-sovellusopintoja.",
            projectInfoSecond: "Projektissa keskitytään verkkokehitykseen, relaatiotietokantoihin, responsiiviseen suunnitteluun ja käytännön ohjelmistokehitykseen.",
            developmentNote: "Sovellusta kehitetään parhaillaan. Osa ominaisuuksista esitellään esimerkkidatan avulla.",
            getStarted: "Aloita →",
            backHome: "Takaisin etusivulle"
        },
        sv: {
            pageTitle: "Om – Feedback System",
            chooseLanguage: "Välj språk",
            openMenu: "Öppna menyn",
            mainNavigation: "Huvudnavigering",
            home: "Hem",
            about: "Om",
            feedback: "Respons",
            admin: "Administration",
            results: "Resultat",
            projectLabel: "OM VÅRT PROJEKT",
            aboutTitle: "Om Feedback System",
            aboutIntro: "En enkel och modern plattform för att samla in respons och omvandla idéer till förbättringar.",
            whatIsTitle: "Vad är Feedback System?",
            whatIsFirst: "Feedback System är en webbapplikation som gör det enklare att samla in och hantera respons. Användare kan dela sina erfarenheter, bedöma olika ämnen och föreslå förbättringar.",
            whatIsSecond: "Applikationen har ett administrationsgränssnitt för att hantera responsämnen och granska resultaten.",
            howItWorks: "Så fungerar det",
            stepOneTitle: "Skapa ett konto",
            stepOneText: "Registrera dig och logga in för att använda systemet.",
            stepTwoTitle: "Välj ett ämne",
            stepTwoText: "Välj den restaurang du vill recensera.",
            stepThreeTitle: "Ge respons",
            stepThreeText: "Välj ett betyg från 1 till 5 och berätta vad som var bra, dåligt och kunde förbättras.",
            keyFeatures: "Viktiga funktioner",
            ratingsTitle: "★ Bedömningar",
            ratingsText: "Ge tydliga bedömningar på en femgradig skala.",
            writtenTitle: "✎ Skriftlig respons",
            writtenText: "Dela positiva erfarenheter, problem och utvecklingsidéer.",
            analysisTitle: "▥ Responsanalys",
            analysisText: "Utforska sammanfattningar, medelvärden och betygsfördelningar i administrationsgränssnittet.",
            projectInfoTitle: "Om projektet",
            projectInfoFirst: "Feedback System är ett studentprojekt som utvecklas 2026 inom ramen för studier i webbapplikationer vid Tavastlands yrkeshögskola (HAMK).",
            projectInfoSecond: "Projektet fokuserar på webbutveckling, relationsdatabaser, responsiv design och praktisk programvaruutveckling.",
            developmentNote: "Applikationen är under utveckling. Vissa funktioner visas med exempeldata.",
            getStarted: "Kom igång →",
            backHome: "Tillbaka till startsidan"
        },
        ru: {
            pageTitle: "О проекте – Feedback System",
            chooseLanguage: "Выберите язык",
            openMenu: "Открыть меню",
            mainNavigation: "Главная навигация",
            home: "Главная",
            about: "О проекте",
            feedback: "Отзывы",
            admin: "Администрирование",
            results: "Результаты",
            projectLabel: "О НАШЕМ ПРОЕКТЕ",
            aboutTitle: "О Feedback System",
            aboutIntro: "Простая и современная платформа для сбора отзывов и превращения идей в улучшения.",
            whatIsTitle: "Что такое Feedback System?",
            whatIsFirst: "Feedback System — это веб-приложение, упрощающее сбор отзывов и управление ими. Пользователи могут делиться впечатлениями, оценивать различные темы и предлагать улучшения.",
            whatIsSecond: "В приложении есть панель администратора для управления темами отзывов и просмотра результатов.",
            howItWorks: "Как это работает",
            stepOneTitle: "Создайте аккаунт",
            stepOneText: "Зарегистрируйтесь и войдите в систему, чтобы пользоваться платформой.",
            stepTwoTitle: "Выберите тему",
            stepTwoText: "Выберите ресторан, который хотите оценить.",
            stepThreeTitle: "Оставьте отзыв",
            stepThreeText: "Поставьте оценку от 1 до 5 и расскажите, что было хорошо, что плохо и что можно улучшить.",
            keyFeatures: "Основные функции",
            ratingsTitle: "★ Оценки",
            ratingsText: "Ставьте оценки по понятной пятибалльной шкале.",
            writtenTitle: "✎ Текстовые отзывы",
            writtenText: "Делитесь положительными впечатлениями, проблемами и идеями по улучшению.",
            analysisTitle: "▥ Анализ отзывов",
            analysisText: "Изучайте сводки отзывов, средние оценки и распределение оценок в панели администратора.",
            projectInfoTitle: "О проекте",
            projectInfoFirst: "Feedback System — студенческий проект, разработанный в 2026 году в рамках изучения веб-приложений в Университете прикладных наук Хяме (HAMK).",
            projectInfoSecond: "Проект посвящён веб-разработке, реляционным базам данных, адаптивному дизайну и практической разработке программного обеспечения.",
            developmentNote: "Приложение находится в разработке. Некоторые функции демонстрируются на примерах данных.",
            getStarted: "Начать →",
            backHome: "На главную"
        },
        de: {
            pageTitle: "Über uns – Feedback System",
            chooseLanguage: "Sprache auswählen",
            openMenu: "Menü öffnen",
            mainNavigation: "Hauptnavigation",
            home: "Startseite",
            about: "Über uns",
            feedback: "Feedback",
            admin: "Verwaltung",
            results: "Ergebnisse",
            projectLabel: "ÜBER UNSER PROJEKT",
            aboutTitle: "Über Feedback System",
            aboutIntro: "Eine einfache und moderne Plattform, um Feedback zu sammeln und Ideen in Verbesserungen umzusetzen.",
            whatIsTitle: "Was ist Feedback System?",
            whatIsFirst: "Feedback System ist eine Webanwendung, die das Sammeln und Verwalten von Feedback erleichtert. Nutzerinnen und Nutzer können ihre Erfahrungen teilen, verschiedene Themen bewerten und Verbesserungen vorschlagen.",
            whatIsSecond: "Die Anwendung bietet eine Verwaltungsoberfläche zum Verwalten von Feedback-Themen und Prüfen der Ergebnisse.",
            howItWorks: "So funktioniert es",
            stepOneTitle: "Konto erstellen",
            stepOneText: "Registrieren und anmelden, um das Feedback-System zu nutzen.",
            stepTwoTitle: "Thema auswählen",
            stepTwoText: "Wählen Sie das Restaurant aus, das Sie bewerten möchten.",
            stepThreeTitle: "Feedback geben",
            stepThreeText: "Vergeben Sie eine Bewertung von 1 bis 5 und teilen Sie mit, was gut oder schlecht war und was verbessert werden könnte.",
            keyFeatures: "Wichtige Funktionen",
            ratingsTitle: "★ Bewertungen",
            ratingsText: "Geben Sie klare Bewertungen auf einer fünfstufigen Skala ab.",
            writtenTitle: "✎ Schriftliches Feedback",
            writtenText: "Teilen Sie positive Erfahrungen, Probleme und Verbesserungsvorschläge.",
            analysisTitle: "▥ Feedback-Analyse",
            analysisText: "Sehen Sie Zusammenfassungen, Durchschnittswerte und Bewertungsverteilungen in der Verwaltungsoberfläche ein.",
            projectInfoTitle: "Über das Projekt",
            projectInfoFirst: "Feedback System ist ein Studierendenprojekt aus dem Jahr 2026 im Rahmen des Studiums von Webanwendungen an der Fachhochschule Häme (HAMK).",
            projectInfoSecond: "Das Projekt befasst sich mit Webentwicklung, relationalen Datenbanken, responsivem Design und praktischer Softwareentwicklung.",
            developmentNote: "Die Anwendung befindet sich derzeit in Entwicklung. Einige Funktionen werden anhand von Beispieldaten gezeigt.",
            getStarted: "Jetzt starten →",
            backHome: "Zurück zur Startseite"
        },
        cs: {
            pageTitle: "O projektu – Feedback System",
            chooseLanguage: "Zvolit jazyk",
            openMenu: "Otevřít nabídku",
            mainNavigation: "Hlavní navigace",
            home: "Domů",
            about: "O projektu",
            feedback: "Zpětná vazba",
            admin: "Správa",
            results: "Výsledky",
            projectLabel: "O NAŠEM PROJEKTU",
            aboutTitle: "O Feedback System",
            aboutIntro: "Jednoduchá a moderní platforma pro sběr zpětné vazby a přeměnu nápadů ve zlepšení.",
            whatIsTitle: "Co je Feedback System?",
            whatIsFirst: "Feedback System je webová aplikace, která usnadňuje sběr a správu zpětné vazby. Uživatelé mohou sdílet své zkušenosti, hodnotit různá témata a navrhovat zlepšení.",
            whatIsSecond: "Aplikace nabízí administrační rozhraní pro správu témat zpětné vazby a prohlížení výsledků.",
            howItWorks: "Jak to funguje",
            stepOneTitle: "Vytvořte si účet",
            stepOneText: "Zaregistrujte se a přihlaste se, abyste mohli systém používat.",
            stepTwoTitle: "Vyberte téma",
            stepTwoText: "Vyberte restauraci, kterou chcete ohodnotit.",
            stepThreeTitle: "Napište zpětnou vazbu",
            stepThreeText: "Zvolte hodnocení od 1 do 5 a napište, co bylo dobré, co špatné a co lze zlepšit.",
            keyFeatures: "Hlavní funkce",
            ratingsTitle: "★ Hodnocení",
            ratingsText: "Udělte přehledné hodnocení na pětibodové škále.",
            writtenTitle: "✎ Písemná zpětná vazba",
            writtenText: "Sdílejte pozitivní zkušenosti, problémy a nápady na zlepšení.",
            analysisTitle: "▥ Analýza zpětné vazby",
            analysisText: "V administračním rozhraní prohlížejte souhrny, průměrná hodnocení a jejich rozložení.",
            projectInfoTitle: "O projektu",
            projectInfoFirst: "Feedback System je studentský projekt vyvíjený v roce 2026 v rámci studia webových aplikací na Vysoké škole aplikovaných věd Häme (HAMK).",
            projectInfoSecond: "Projekt se zaměřuje na vývoj webových aplikací, relační databáze, responzivní design a praktický vývoj softwaru.",
            developmentNote: "Aplikace je v současnosti ve vývoji. Některé funkce jsou předváděny na ukázkových datech.",
            getStarted: "Začít →",
            backHome: "Zpět na domovskou stránku"
        }
    };

    const languageNames = [
        ["en", "English"],
        ["fi", "Suomi"],
        ["sv", "Svenska"],
        ["ru", "Русский"],
        ["de", "Deutsch"],
        ["cs", "Čeština"]
    ];

    const languageFlags = {
        en: `<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false" role="presentation">
                <clipPath id="language-flag-en-clip"><path d="M15 10h15v10zv10h-15zh-15v-10zv-10h15z"/></clipPath>
                <rect width="30" height="20" fill="#012169"/>
                <path d="M0 0l30 20M30 0L0 20" stroke="#ffffff" stroke-width="4"/>
                <path d="M0 0l30 20M30 0L0 20" stroke="#c8102e" stroke-width="2.7" clip-path="url(#language-flag-en-clip)"/>
                <path d="M15 0v20M0 10h30" stroke="#ffffff" stroke-width="6.7"/>
                <path d="M15 0v20M0 10h30" stroke="#c8102e" stroke-width="4"/>
            </svg>`,
        fi: `<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false" role="presentation">
                <rect width="30" height="20" fill="#ffffff"/>
                <rect x="8.25" width="5.5" height="20" fill="#002f6c"/>
                <rect y="7.25" width="30" height="5.5" fill="#002f6c"/>
            </svg>`,
        sv: `<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false" role="presentation">
                <rect width="30" height="20" fill="#006aa7"/>
                <rect x="8.5" width="4" height="20" fill="#fecc00"/>
                <rect y="8" width="30" height="4" fill="#fecc00"/>
            </svg>`,
        ru: `<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false" role="presentation">
                <rect width="30" height="6.667" fill="#ffffff"/>
                <rect y="6.667" width="30" height="6.667" fill="#0039a6"/>
                <rect y="13.333" width="30" height="6.667" fill="#d52b1e"/>
            </svg>`,
        de: `<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false" role="presentation">
                <rect width="30" height="6.667" fill="#000000"/>
                <rect y="6.667" width="30" height="6.667" fill="#dd0000"/>
                <rect y="13.333" width="30" height="6.667" fill="#ffce00"/>
            </svg>`,
        cs: `<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false" role="presentation">
                <rect width="30" height="10" fill="#ffffff"/>
                <rect y="10" width="30" height="10" fill="#d7141a"/>
                <path d="M0 0l15 10L0 20z" fill="#11457e"/>
            </svg>`
    };

    let flagInstanceCount = 0;

    // Sama lippu voi esiintyä sivulla useita kertoja (valitsin ja lista),
    // joten clipPath-tunniste tehdään jokaiselle esiintymälle yksilölliseksi.
    function getLanguageFlagMarkup(code) {
        const markup = languageFlags[code] || "";
        if (!markup.includes("language-flag-en-clip")) {
            return markup;
        }
        const uniqueId = `language-flag-en-clip-${flagInstanceCount++}`;
        return markup.split("language-flag-en-clip").join(uniqueId);
    }

    const languageIndexes = { fi: 1, sv: 2, ru: 3, de: 4, cs: 5 };
    const textTranslations = {};

    function addTranslations(entries) {
        entries.forEach(([english, ...localized]) => {
            textTranslations[english] = localized;
        });
    }

    addTranslations([
        ["Home", "Etusivu", "Hem", "Главная", "Startseite", "Domů"],
        ["About", "Tietoa", "Om", "О проекте", "Über uns", "O projektu"],
        ["Feedback", "Palaute", "Respons", "Отзывы", "Feedback", "Zpětná vazba"],
        ["Feedback System – Home", "Feedback System – Etusivu", "Feedback System – Hem", "Feedback System – Главная", "Feedback System – Startseite", "Feedback System – Domů"],
        ["Give Feedback | Feedback System", "Anna palautetta | Feedback System", "Ge respons | Feedback System", "Оставить отзыв | Feedback System", "Feedback geben | Feedback System", "Napsat zpětnou vazbu | Feedback System"],
        ["Dashboard | Feedback System", "Koontinäyttö | Feedback System", "Översikt | Feedback System", "Панель | Feedback System", "Dashboard | Feedback System", "Panel | Feedback System"],
        ["Admin Dashboard – Feedback System", "Ylläpidon koontinäyttö – Feedback System", "Administratörsöversikt – Feedback System", "Панель администратора – Feedback System", "Admin-Dashboard – Feedback System", "Panel správce – Feedback System"],
        ["Manage Topics – Feedback System", "Aiheiden hallinta – Feedback System", "Hantera ämnen – Feedback System", "Управление темами – Feedback System", "Themen verwalten – Feedback System", "Správa témat – Feedback System"],
        ["Feedback Results – Feedback System", "Palautetulokset – Feedback System", "Responsresultat – Feedback System", "Результаты отзывов – Feedback System", "Feedback-Ergebnisse – Feedback System", "Výsledky zpětné vazby – Feedback System"],
        ["Login – Feedback System", "Kirjautuminen – Feedback System", "Inloggning – Feedback System", "Вход – Feedback System", "Anmeldung – Feedback System", "Přihlášení – Feedback System"],
        ["Register – Feedback System", "Rekisteröityminen – Feedback System", "Registrering – Feedback System", "Регистрация – Feedback System", "Registrierung – Feedback System", "Registrace – Feedback System"],
        ["Choose language", "Valitse kieli", "Välj språk", "Выберите язык", "Sprache auswählen", "Zvolit jazyk"],
        ["Main navigation", "Päänavigaatio", "Huvudnavigering", "Главная навигация", "Hauptnavigation", "Hlavní navigace"],
        ["Admin navigation", "Ylläpidon navigaatio", "Administratörsnavigering", "Навигация администратора", "Admin-Navigation", "Navigace správce"],
        ["Open menu", "Avaa valikko", "Öppna menyn", "Открыть меню", "Menü öffnen", "Otevřít nabídku"],
        ["Switch to light mode", "Vaihda vaaleaan teemaan", "Byt till ljust tema", "Переключить на светлую тему", "Zum hellen Design wechseln", "Přepnout na světlý motiv"],
        ["Switch to dark mode", "Vaihda tummaan teemaan", "Byt till mörkt tema", "Переключить на тёмную тему", "Zum dunklen Design wechseln", "Přepnout na tmavý motiv"],
        ["Change theme", "Vaihda teemaa", "Byt tema", "Изменить тему", "Design ändern", "Změnit motiv"],
        ["Admin", "Ylläpito", "Administration", "Администрирование", "Verwaltung", "Správa"],
        ["Topics", "aihetta", "ämnen", "тем", "Themen", "témata"],
        ["Active", "Aktiivinen", "Aktiv", "Активна", "Aktiv", "Aktivní"],
        ["Inactive", "Ei aktiivinen", "Inaktiv", "Неактивна", "Inaktiv", "Neaktivní"],
        ["Edit", "Muokkaa", "Redigera", "Редактировать", "Bearbeiten", "Upravit"],
        ["Deactivate", "Poista käytöstä", "Inaktivera", "Отключить", "Deaktivieren", "Deaktivovat"],
        ["Activate", "Ota käyttöön", "Aktivera", "Включить", "Aktivieren", "Aktivovat"],
        ["Edit Topic", "Muokkaa aihetta", "Redigera ämne", "Редактировать тему", "Thema bearbeiten", "Upravit téma"],
        ["Save Changes", "Tallenna muutokset", "Spara ändringar", "Сохранить изменения", "Änderungen speichern", "Uložit změny"],
        ["No topics available.", "Aiheita ei ole saatavilla.", "Inga ämnen tillgängliga.", "Темы недоступны.", "Keine Themen verfügbar.", "Nejsou dostupná žádná témata."],
        ["Topic activated successfully.", "Aihe otettiin käyttöön.", "Ämnet har aktiverats.", "Тема активирована.", "Thema erfolgreich aktiviert.", "Téma byla úspěšně aktivována."],
        ["Topic deactivated successfully.", "Aihe poistettiin käytöstä.", "Ämnet har inaktiverats.", "Тема отключена.", "Thema erfolgreich deaktiviert.", "Téma byla úspěšně deaktivována."],
        ["Please fill in all required fields.", "Täytä kaikki pakolliset kentät.", "Fyll i alla obligatoriska fält.", "Заполните все обязательные поля.", "Bitte füllen Sie alle Pflichtfelder aus.", "Vyplňte všechna povinná pole."],
        ["Topic updated successfully.", "Aihe päivitettiin.", "Ämnet har uppdaterats.", "Тема обновлена.", "Thema erfolgreich aktualisiert.", "Téma byla úspěšně aktualizována."],
        ["Topic added successfully.", "Aihe lisättiin.", "Ämnet har lagts till.", "Тема добавлена.", "Thema erfolgreich hinzugefügt.", "Téma byla úspěšně přidána."],
        ["Editing cancelled.", "Muokkaus peruutettiin.", "Redigeringen avbröts.", "Редактирование отменено.", "Bearbeitung abgebrochen.", "Úpravy byly zrušeny."],
        ["Form validated. Saving feedback requires the backend connection.", "Lomake tarkistettiin. Palautteen tallentaminen edellyttää taustajärjestelmän yhteyttä.", "Formuläret har validerats. För att spara respons krävs en anslutning till backend-systemet.", "Форма проверена. Для сохранения отзыва необходимо подключить серверную часть.", "Das Formular wurde überprüft. Zum Speichern des Feedbacks muss das Backend verbunden sein.", "Formulář byl ověřen. Uložení zpětné vazby vyžaduje připojení backendu."],
        ["course", "Kurssi", "Kurs", "Курс", "Kurs", "Kurz"],
        ["teacher", "Opettaja", "Lärare", "Преподаватель", "Lehrkraft", "Učitel"],
        ["website", "Verkkosivusto", "Webbplats", "Сайт", "Website", "Web"],
        ["materials", "Materiaalit", "Material", "Материалы", "Materialien", "Materiály"],
        ["classroom", "Luokkahuone", "Klassrum", "Аудитория", "Klassenzimmer", "Učebna"],
        ["services", "Palvelut", "Tjänster", "Службы", "Services", "Služby"],
        ["online", "Verkko-opiskelu", "Nätstudier", "Онлайн-обучение", "Online-Lernen", "Online výuka"],
        ["facilities", "Tilat", "Lokaler", "Помещения", "Einrichtungen", "Prostory"],
        ["event", "Tapahtuma", "Evenemang", "Мероприятие", "Veranstaltung", "Akce"],
        ["general", "Yleinen", "Allmänt", "Общее", "Allgemein", "Obecné"],
        ["Results", "Tulokset", "Resultat", "Результаты", "Ergebnisse", "Výsledky"],
        ["Log In", "Kirjaudu", "Logga in", "Войти", "Anmelden", "Přihlásit se"],
        ["Log in", "Kirjaudu", "Logga in", "Войти", "Anmelden", "Přihlásit se"],
        ["Log Out", "Kirjaudu ulos", "Logga ut", "Выйти", "Abmelden", "Odhlásit se"],
        ["Register", "Rekisteröidy", "Registrera dig", "Регистрация", "Registrieren", "Zaregistrovat se"],
        ["Sign Up", "Rekisteröidy", "Registrera dig", "Зарегистрироваться", "Registrieren", "Zaregistrovat se"],
        ["Give Feedback", "Anna palautetta", "Ge respons", "Оставить отзыв", "Feedback geben", "Napsat zpětnou vazbu"],
        ["Give Feedback →", "Anna palautetta →", "Ge respons →", "Оставить отзыв →", "Feedback geben →", "Napsat zpětnou vazbu →"],
        ["Give Feedback,", "Anna palautetta,", "Ge respons,", "Оставьте отзыв,", "Feedback geben,", "Napište zpětnou vazbu,"],
        ["Make It Better", "Tee siitä parempi", "Gör det bättre", "Сделайте лучше", "Mach es besser", "Zlepšete to"],
        ["Share your thoughts, rate your experience, and help us improve.", "Kerro ajatuksistasi, arvioi kokemuksesi ja auta meitä kehittymään.", "Dela dina tankar, betygsätt din upplevelse och hjälp oss att bli bättre.", "Поделитесь мнением, оцените свой опыт и помогите нам стать лучше.", "Teilen Sie Ihre Gedanken, bewerten Sie Ihre Erfahrungen und helfen Sie uns, besser zu werden.", "Podělte se o své názory, ohodnoťte svou zkušenost a pomozte nám se zlepšit."],
        ["Five-star review and feedback illustration", "Viiden tähden arvostelu- ja palautekuvitus", "Illustration av en femstjärnig recension och respons", "Иллюстрация отзыва с пятью звёздами", "Illustration einer Fünf-Sterne-Bewertung und eines Feedbacks", "Ilustrace pětihvězdičkového hodnocení a zpětné vazby"],
        ["How Feedback System works", "Näin Feedback System toimii", "Så fungerar Feedback System", "Как работает Feedback System", "So funktioniert Feedback System", "Jak Feedback System funguje"],
        ["Rate", "Arvioi", "Betygsätt", "Оцените", "Bewerten", "Ohodnoťte"],
        ["Give a score from", "Anna arvosana väliltä", "Ge ett betyg från", "Поставьте оценку от", "Geben Sie eine Bewertung von", "Ohodnoťte od"],
        ["1 to 5", "1–5", "1 till 5", "от 1 до 5", "1 bis 5", "1 až 5"],
        ["Tell what was good,", "Kerro, mikä oli hyvää,", "Berätta vad som var bra,", "Расскажите, что было хорошо,", "Sagen Sie, was gut war,", "Napište, co bylo dobré,"],
        ["bad and what to improve", "huonoa ja mitä voisi parantaa", "dåligt och vad som kan förbättras", "что плохо и что можно улучшить", "was schlecht war und was verbessert werden kann", "co bylo špatné a co lze zlepšit"],
        ["See Results", "Katso tuloksia", "Se resultat", "Посмотреть результаты", "Ergebnisse ansehen", "Zobrazit výsledky"],
        ["View feedback and", "Katso palautteita ja", "Visa respons och", "Просматривайте отзывы и", "Sehen Sie Feedback und", "Prohlédněte si zpětnou vazbu a"],
        ["average ratings", "keskiarvoja", "genomsnittliga betyg", "средние оценки", "Durchschnittsbewertungen", "průměrná hodnocení"],
        ["Log In ⟶", "Kirjaudu ⟶", "Logga in ⟶", "Войти ⟶", "Anmelden ⟶", "Přihlásit se ⟶"],

        ["SHARE YOUR EXPERIENCE", "JAA KOKEMUKSESI", "DELA DIN UPPLEVELSE", "ПОДЕЛИТЕСЬ ВПЕЧАТЛЕНИЯМИ", "TEILEN SIE IHRE ERFAHRUNG", "SDÍLEJTE SVOU ZKUŠENOST"],
        ["Your opinion matters. Tell us what you think!", "Mielipiteelläsi on merkitystä. Kerro, mitä ajattelet!", "Din åsikt är viktig. Berätta vad du tycker!", "Ваше мнение важно. Расскажите, что вы думаете!", "Ihre Meinung zählt. Sagen Sie uns, was Sie denken!", "Na vašem názoru záleží. Řekněte nám, co si myslíte!"],
        ["Feedback Topic", "Palautteen aihe", "Ämne för respons", "Тема отзыва", "Feedback-Thema", "Téma zpětné vazby"],
        ["Select a topic", "Valitse aihe", "Välj ett ämne", "Выберите тему", "Thema auswählen", "Vyberte téma"],
        ["Choose the area you would like to give feedback about.", "Valitse aihealue, josta haluat antaa palautetta.", "Välj det område du vill ge respons om.", "Выберите область, о которой хотите оставить отзыв.", "Wählen Sie den Bereich aus, zu dem Sie Feedback geben möchten.", "Vyberte oblast, ke které chcete napsat zpětnou vazbu."],
        ["Overall Rating", "Kokonaisarvio", "Helhetsbetyg", "Общая оценка", "Gesamtbewertung", "Celkové hodnocení"],
        ["How would you rate your experience?", "Miten arvioisit kokemustasi?", "Hur skulle du betygsätta din upplevelse?", "Как бы вы оценили свой опыт?", "Wie würden Sie Ihre Erfahrung bewerten?", "Jak byste ohodnotili svou zkušenost?"],
        ["Select a rating from 1 to 5.", "Valitse arvosana väliltä 1–5.", "Välj ett betyg mellan 1 och 5.", "Выберите оценку от 1 до 5.", "Wählen Sie eine Bewertung von 1 bis 5.", "Vyberte hodnocení od 1 do 5."],
        ["Tell us what you liked...", "Kerro, mistä pidit...", "Berätta vad du tyckte om...", "Расскажите, что вам понравилось...", "Sagen Sie uns, was Ihnen gefallen hat...", "Napište, co se vám líbilo..."],
        ["Tell us what could have been better...", "Kerro, mikä olisi voinut olla paremmin...", "Berätta vad som kunde ha varit bättre...", "Расскажите, что можно было сделать лучше...", "Sagen Sie uns, was besser hätte sein können...", "Napište, co mohlo být lepší..."],
        ["Share your ideas for improvement...", "Kerro parannusideoistasi...", "Dela dina idéer för förbättringar...", "Поделитесь идеями по улучшению...", "Teilen Sie Ihre Verbesserungsvorschläge...", "Podělte se o nápady na zlepšení..."],
        ["Submit Feedback →", "Lähetä palaute →", "Skicka respons →", "Отправить отзыв →", "Feedback senden →", "Odeslat zpětnou vazbu →"],
        ["Cancel / Back", "Peruuta / Takaisin", "Avbryt / Tillbaka", "Отмена / Назад", "Abbrechen / Zurück", "Zrušit / Zpět"],

        ["USER DASHBOARD", "KÄYTTÄJÄN KOONTINÄKYMÄ", "ANVÄNDARÖVERSIKT", "ПАНЕЛЬ ПОЛЬЗОВАТЕЛЯ", "BENUTZERÜBERSICHT", "UŽIVATELSKÝ PANEL"],
        ["Tell us about your experience. Your feedback helps us improve.", "Kerro kokemuksestasi. Palautteesi auttaa meitä kehittymään.", "Berätta om din upplevelse. Din respons hjälper oss att bli bättre.", "Расскажите о своих впечатлениях. Ваш отзыв поможет нам стать лучше.", "Erzählen Sie uns von Ihren Erfahrungen. Ihr Feedback hilft uns, besser zu werden.", "Řekněte nám o své zkušenosti. Vaše zpětná vazba nám pomáhá se zlepšovat."],
        ["Your opinion matters. Thank you for helping us improve!", "Mielipiteelläsi on merkitystä. Kiitos, että autat meitä kehittymään!", "Din åsikt är viktig. Tack för att du hjälper oss att bli bättre!", "Ваше мнение важно. Спасибо, что помогаете нам стать лучше!", "Ihre Meinung zählt. Vielen Dank, dass Sie uns helfen, besser zu werden!", "Na vašem názoru záleží. Děkujeme, že nám pomáháte se zlepšovat!"],
        ["Restaurant Feedback", "Ravintolapalaute", "Restaurangrespons", "Отзыв о ресторане", "Restaurant-Feedback", "Zpětná vazba k restauraci"],
        ["Rate the restaurants you have visited and tell us what was good, what could be better and how we can improve.", "Arvioi käymäsi ravintolat ja kerro, mikä oli hyvää, mikä voisi olla paremmin ja miten me voimme parantaa.", "Betygsätt restaurangerna du har besökt och berätta vad som var bra, vad som kunde vara bättre och hur vi kan förbättra oss.", "Оцените рестораны, в которых вы побывали, и расскажите, что было хорошо, что можно было бы улучшить и как нам стать лучше.", "Bewerten Sie die Restaurants, die Sie besucht haben, und sagen Sie uns, was gut war, was besser sein könnte und wie wir uns verbessern können.", "Ohodnoťte restaurace, které jste navštívili, a napište nám, co bylo dobré, co by mohlo být lepší a jak se můžeme zlepšit."],
        ["RESTAURANTS YOU CAN RATE", "ARVIOITAVAT RAVINTOLAT", "RESTAURANGER ATT BETYGSÄTTA", "РЕСТОРАНЫ ДЛЯ ОЦЕНКИ", "RESTAURANTS ZUM BEWERTEN", "RESTAURACE K OHODNOCENÍ"],
        ["TOPICS YOU CAN RATE", "ARVIOITAVAT AIHEET", "ÄMNEN ATT BETYGSÄTTA", "ТЕМЫ ДЛЯ ОЦЕНКИ", "THEMEN ZUM BEWERTEN", "TÉMATA K OHODNOCENÍ"],
        ["Tell us what you think and how we can improve.", "Kerro, mitä mieltä olet ja miten me voimme parantaa.", "Berätta vad du tycker och hur vi kan förbättra oss.", "Расскажите, что вы думаете и как нам стать лучше.", "Sagen Sie uns, was Sie denken und wie wir uns verbessern können.", "Řekněte nám, co si myslíte a jak se můžeme zlepšit."],
        ["Feedback topics", "Palautekohteet", "Responsämnen", "Темы отзывов", "Feedback-Themen", "Témata zpětné vazby"],
        ["Restaurant Feedback topics", "Ravintolapalautteen aiheet", "Restaurangresponsens ämnen", "Темы отзывов о ресторанах", "Themen für Restaurant-Feedback", "Témata zpětné vazby k restauraci"],

        ["ADMINISTRATION", "YLLÄPITO", "ADMINISTRATION", "АДМИНИСТРИРОВАНИЕ", "VERWALTUNG", "SPRÁVA"],
        ["Admin Dashboard", "Ylläpidon koontinäyttö", "Administratörsöversikt", "Панель администратора", "Admin-Dashboard", "Panel správce"],
        ["Manage feedback topics and monitor user feedback.", "Hallinnoi palautekohteita ja seuraa käyttäjäpalautetta.", "Hantera responsämnen och följ användarnas respons.", "Управляйте темами отзывов и следите за отзывами пользователей.", "Verwalten Sie Feedback-Themen und behalten Sie Nutzerfeedback im Blick.", "Spravujte témata zpětné vazby a sledujte názory uživatelů."],
        ["Demo preview – statistics are example data.", "Demoesikatselu – tilastot ovat esimerkkidataa.", "Demoförhandsvisning – statistiken är exempeldata.", "Демонстрация — статистика приведена для примера.", "Demo-Vorschau – die Statistiken sind Beispieldaten.", "Ukázka – statistiky jsou pouze ilustrační."],
        ["Feedback statistics", "Palautetilastot", "Responsstatistik", "Статистика отзывов", "Feedback-Statistiken", "Statistiky zpětné vazby"],
        ["Total Feedback", "Palautteita yhteensä", "Total respons", "Всего отзывов", "Feedback gesamt", "Celkem zpětných vazeb"],
        ["Submitted feedback", "Annetut palautteet", "Inskickad respons", "Отправленные отзывы", "Abgegebenes Feedback", "Odeslaná zpětná vazba"],
        ["Average Rating", "Keskiarvo", "Genomsnittsbetyg", "Средняя оценка", "Durchschnittsbewertung", "Průměrné hodnocení"],
        ["Average feedback score", "Palautteiden keskiarvo", "Genomsnittligt responsbetyg", "Средняя оценка отзывов", "Durchschnittliche Feedback-Bewertung", "Průměrné hodnocení zpětné vazby"],
        ["Active Topics", "Aktiiviset aiheet", "Aktiva ämnen", "Активные темы", "Aktive Themen", "Aktivní témata"],
        ["Available feedback topics", "Käytettävissä olevat palautekohteet", "Tillgängliga responsämnen", "Доступные темы отзывов", "Verfügbare Feedback-Themen", "Dostupná témata zpětné vazby"],
        ["Quick Actions", "Pikatoiminnot", "Snabbåtgärder", "Быстрые действия", "Schnellaktionen", "Rychlé akce"],
        ["Manage topics and explore feedback results.", "Hallinnoi aiheita ja tutustu palautetuloksiin.", "Hantera ämnen och utforska responsresultat.", "Управляйте темами и изучайте результаты отзывов.", "Verwalten Sie Themen und sehen Sie sich Feedback-Ergebnisse an.", "Spravujte témata a prohlížejte výsledky zpětné vazby."],
        ["Add, edit and manage available feedback topics.", "Lisää, muokkaa ja hallinnoi palautekohteita.", "Lägg till, redigera och hantera tillgängliga responsämnen.", "Добавляйте, редактируйте и управляйте темами отзывов.", "Fügen Sie verfügbare Feedback-Themen hinzu und verwalten Sie diese.", "Přidávejte a spravujte témata zpětné vazby."],
        ["Manage Topics →", "Hallinnoi aiheita →", "Hantera ämnen →", "Управление темами →", "Themen verwalten →", "Spravovat témata →"],
        ["View ratings, comments and feedback statistics.", "Tarkastele arvioita, kommentteja ja palautetilastoja.", "Visa betyg, kommentarer och responsstatistik.", "Просматривайте оценки, комментарии и статистику отзывов.", "Sehen Sie sich Bewertungen, Kommentare und Feedback-Statistiken an.", "Prohlížejte si hodnocení, komentáře a statistiky zpětné vazby."],
        ["View Results →", "Katso tuloksia →", "Visa resultat →", "Посмотреть результаты →", "Ergebnisse ansehen →", "Zobrazit výsledky →"],
        ["Recent Feedback", "Viimeisimmät palautteet", "Senaste respons", "Последние отзывы", "Aktuelles Feedback", "Nedávná zpětná vazba"],
        ["Latest feedback submitted by users.", "Käyttäjien viimeisimmät palautteet.", "Senaste responsen från användare.", "Последние отзывы пользователей.", "Zuletzt abgegebenes Nutzerfeedback.", "Poslední zpětná vazba od uživatelů."],
        ["Example recent feedback", "Esimerkkejä viimeaikaisista palautteista", "Exempel på senaste respons", "Примеры последних отзывов", "Beispiele für aktuelles Feedback", "Ukázky nedávné zpětné vazby"],
        ["Topic", "Aihe", "Ämne", "Тема", "Thema", "Téma"],
        ["Rating", "Arvio", "Betyg", "Оценка", "Bewertung", "Hodnocení"],
        ["Comment", "Kommentti", "Kommentar", "Комментарий", "Kommentar", "Komentář"],
        ["Date", "Päivämäärä", "Datum", "Дата", "Datum", "Datum"],

        ["Manage Topics", "Hallinnoi aiheita", "Hantera ämnen", "Управление темами", "Themen verwalten", "Spravovat témata"],
        ["Create, edit and manage feedback topics.", "Luo, muokkaa ja hallinnoi palautekohteita.", "Skapa, redigera och hantera responsämnen.", "Создавайте, редактируйте и управляйте темами отзывов.", "Erstellen und verwalten Sie Feedback-Themen.", "Vytvářejte a spravujte témata zpětné vazby."],
        ["Demo mode – changes are saved in this browser only.", "Demotila – muutokset tallentuvat vain tähän selaimeen.", "Demoläge – ändringar sparas endast i den här webbläsaren.", "Демо-режим — изменения сохраняются только в этом браузере.", "Demo-Modus – Änderungen werden nur in diesem Browser gespeichert.", "Demo režim – změny se ukládají pouze v tomto prohlížeči."],
        ["Add New Topic", "Lisää uusi aihe", "Lägg till ett ämne", "Добавить новую тему", "Neues Thema hinzufügen", "Přidat nové téma"],
        ["Create a new topic for users to give feedback on.", "Luo uusi aihe, josta käyttäjät voivat antaa palautetta.", "Skapa ett nytt ämne som användare kan ge respons om.", "Создайте новую тему, по которой пользователи смогут оставить отзыв.", "Erstellen Sie ein neues Thema, zu dem Nutzer Feedback geben können.", "Vytvořte nové téma, ke kterému mohou uživatelé napsat zpětnou vazbu."],
        ["Topic Name", "Aiheen nimi", "Ämnets namn", "Название темы", "Themenname", "Název tématu"],
        ["Enter topic name", "Anna aiheen nimi", "Ange ämnets namn", "Введите название темы", "Themenname eingeben", "Zadejte název tématu"],
        ["Description", "Kuvaus", "Beskrivning", "Описание", "Beschreibung", "Popis"],
        ["Describe the feedback topic...", "Kuvaile palautekohdetta...", "Beskriv responsämnet...", "Опишите тему отзыва...", "Beschreiben Sie das Feedback-Thema...", "Popište téma zpětné vazby..."],
        ["Active topic", "Aktiivinen aihe", "Aktivt ämne", "Активная тема", "Aktives Thema", "Aktivní téma"],
        ["Add Topic", "Lisää aihe", "Lägg till ämne", "Добавить тему", "Thema hinzufügen", "Přidat téma"],
        ["Cancel Edit", "Peruuta muokkaus", "Avbryt redigering", "Отменить редактирование", "Bearbeitung abbrechen", "Zrušit úpravy"],
        ["Existing Topics", "Nykyiset aiheet", "Befintliga ämnen", "Существующие темы", "Vorhandene Themen", "Existující témata"],
        ["Manage the topics available in the system.", "Hallinnoi järjestelmässä käytettävissä olevia aiheita.", "Hantera ämnena som finns i systemet.", "Управляйте темами, доступными в системе.", "Verwalten Sie die im System verfügbaren Themen.", "Spravujte témata dostupná v systému."],
        ["Status", "Tila", "Status", "Статус", "Status", "Stav"],
        ["Actions", "Toiminnot", "Åtgärder", "Действия", "Aktionen", "Akce"],
        ["List of feedback topics", "Palautekohteiden luettelo", "Lista över responsämnen", "Список тем отзывов", "Liste der Feedback-Themen", "Seznam témat zpětné vazby"],
        ["← Back to Admin", "← Takaisin ylläpitoon", "← Tillbaka till administrationen", "← Назад в панель администратора", "← Zurück zur Verwaltung", "← Zpět do správy"],
        ["← Back to Feedback", "← Takaisin palautteeseen", "← Tillbaka till responsen", "← Назад к отзывам", "← Zurück zum Feedback", "← Zpět ke zpětné vazbě"],

        // Tulossivu on julkinen, joten sen merkintä ei viittaa ylläpitoon.
        ["PUBLIC RESULTS", "JULKISET TULOKSET", "OFFENTLIGA RESULTAT", "ПУБЛИЧНЫЕ РЕЗУЛЬТАТЫ", "ÖFFENTLICHE ERGEBNISSE", "VEŘEJNÉ VÝSLEDKY"],

        ["Feedback Results", "Palautetulokset", "Responsresultat", "Результаты отзывов", "Feedback-Ergebnisse", "Výsledky zpětné vazby"],
        ["Explore feedback ratings and comments by topic.", "Tutustu aihekohtaisiin arvioihin ja kommentteihin.", "Utforska betyg och kommentarer per ämne.", "Изучайте оценки и комментарии по темам.", "Entdecken Sie Bewertungen und Kommentare nach Thema.", "Prohlížejte hodnocení a komentáře podle témat."],
        ["Demo preview – example feedback, not database results.", "Demoesikatselu – esimerkkipalautetta, ei tietokantatuloksia.", "Demoförhandsvisning – exempel på respons, inte databasresultat.", "Демонстрация — примеры отзывов, а не данные из базы.", "Demo-Vorschau – Beispiel-Feedback, keine Datenbankergebnisse.", "Ukázka – příklady zpětné vazby, nikoli výsledky z databáze."],
        ["Filter Results", "Suodata tuloksia", "Filtrera resultat", "Фильтр результатов", "Ergebnisse filtern", "Filtrovat výsledky"],
        ["Choose a topic to view its feedback.", "Valitse aihe, jonka palautteita haluat tarkastella.", "Välj ett ämne för att visa dess respons.", "Выберите тему, чтобы просмотреть отзывы.", "Wählen Sie ein Thema aus, um das Feedback anzuzeigen.", "Vyberte téma, jehož zpětnou vazbu chcete zobrazit."],
        ["All Topics", "Kaikki aiheet", "Alla ämnen", "Все темы", "Alle Themen", "Všechna témata"],
        ["Feedback summary", "Palauteyhteenveto", "Responssammanfattning", "Сводка отзывов", "Feedback-Zusammenfassung", "Souhrn zpětné vazby"],
        ["Submitted reviews", "Annetut arviot", "Inskickade omdömen", "Отправленные отзывы", "Abgegebene Bewertungen", "Odeslaná hodnocení"],
        ["Out of 5 stars", "Viidestä tähdestä", "Av 5 stjärnor", "Из 5 звёзд", "Von 5 Sternen", "Z 5 hvězdiček"],
        ["Topics with Feedback", "Aiheet, joista on palautetta", "Ämnen med respons", "Темы с отзывами", "Themen mit Feedback", "Témata se zpětnou vazbou"],
        ["Different topics", "Eri aihetta", "Olika ämnen", "Разные темы", "Verschiedene Themen", "Různá témata"],
        ["Rating Distribution", "Arvosanojen jakauma", "Betygsfördelning", "Распределение оценок", "Bewertungsverteilung", "Rozložení hodnocení"],
        ["Number of feedback entries for each rating.", "Palautteiden määrä kullakin arvosanalla.", "Antal responsinlägg för varje betyg.", "Количество отзывов для каждой оценки.", "Anzahl der Feedback-Einträge je Bewertung.", "Počet příspěvků zpětné vazby pro každé hodnocení."],
        ["Distribution of ratings 1 to 5", "Arvosanojen 1–5 jakauma", "Fördelning av betyg från 1 till 5", "Распределение оценок от 1 до 5", "Verteilung der Bewertungen von 1 bis 5", "Rozložení hodnocení od 1 do 5"],
        ["Feedback Comments", "Palautekommentit", "Responskommentarer", "Комментарии к отзывам", "Feedback-Kommentare", "Komentáře ke zpětné vazbě"],
        ["What went well, what went badly and improvement ideas.", "Mikä onnistui, mikä ei ja miten voisi parantaa.", "Vad som gick bra, vad som gick dåligt och idéer till förbättringar.", "Что прошло хорошо, что плохо и идеи по улучшению.", "Was gut und schlecht lief und Ideen zur Verbesserung.", "Co se povedlo, co ne a nápady na zlepšení."],
        ["reviews", "arviota", "omdömen", "отзывов", "Bewertungen", "hodnocení"],
        ["No feedback available for this topic.", "Tästä aiheesta ei ole palautetta.", "Ingen respons tillgänglig för det här ämnet.", "Для этой темы отзывов нет.", "Für dieses Thema ist kein Feedback verfügbar.", "Pro toto téma není dostupná žádná zpětná vazba."],

        ["Welcome Back!", "Tervetuloa takaisin!", "Välkommen tillbaka!", "С возвращением!", "Willkommen zurück!", "Vítejte zpět!"],
        ["Log in to share your feedback.", "Kirjaudu sisään antaaksesi palautetta.", "Logga in för att dela din respons.", "Войдите, чтобы оставить отзыв.", "Melden Sie sich an, um Feedback zu geben.", "Přihlaste se a napište zpětnou vazbu."],
        ["Username", "Käyttäjätunnus", "Användarnamn", "Имя пользователя", "Benutzername", "Uživatelské jméno"],
        ["Enter your username", "Anna käyttäjätunnuksesi", "Ange ditt användarnamn", "Введите имя пользователя", "Benutzernamen eingeben", "Zadejte své uživatelské jméno"],
        ["Password", "Salasana", "Lösenord", "Пароль", "Passwort", "Heslo"],
        ["Enter your password", "Anna salasanasi", "Ange ditt lösenord", "Введите пароль", "Passwort eingeben", "Zadejte heslo"],
        ["Don't have an account?", "Eikö sinulla ole käyttäjätiliä?", "Har du inget konto?", "Нет аккаунта?", "Sie haben noch kein Konto?", "Nemáte účet?"],
        ["Register here", "Rekisteröidy tästä", "Registrera dig här", "Зарегистрируйтесь", "Hier registrieren", "Zaregistrujte se zde"],
        ["Create Account", "Luo käyttäjätili", "Skapa konto", "Создать аккаунт", "Konto erstellen", "Vytvořit účet"],
        ["Join Feedback System and share your experience.", "Liity Feedback Systemiin ja jaa kokemuksesi.", "Gå med i Feedback System och dela din upplevelse.", "Присоединяйтесь к Feedback System и поделитесь впечатлениями.", "Werden Sie Teil von Feedback System und teilen Sie Ihre Erfahrungen.", "Připojte se k Feedback System a sdílejte svou zkušenost."],
        ["Choose a username", "Valitse käyttäjätunnus", "Välj ett användarnamn", "Придумайте имя пользователя", "Benutzernamen auswählen", "Zvolte uživatelské jméno"],
        ["Create a password", "Luo salasana", "Skapa ett lösenord", "Создайте пароль", "Passwort erstellen", "Vytvořte heslo"],
        ["Confirm Password", "Vahvista salasana", "Bekräfta lösenord", "Подтвердите пароль", "Passwort bestätigen", "Potvrdit heslo"],
        ["Confirm your password", "Vahvista salasanasi", "Bekräfta ditt lösenord", "Подтвердите пароль", "Passwort bestätigen", "Potvrďte heslo"],
        ["Already have an account?", "Onko sinulla jo käyttäjätili?", "Har du redan ett konto?", "Уже есть аккаунт?", "Sie haben bereits ein Konto?", "Už máte účet?"],
        ["Log in here", "Kirjaudu tästä", "Logga in här", "Войдите здесь", "Hier anmelden", "Přihlaste se zde"],
        ["Passwords do not match!", "Salasanat eivät täsmää!", "Lösenorden stämmer inte överens!", "Пароли не совпадают!", "Die Passwörter stimmen nicht überein!", "Hesla se neshodují!"],
        ["Registration will be available when the backend is connected.", "Rekisteröityminen on käytettävissä, kun taustajärjestelmä on yhdistetty.", "Registrering blir tillgänglig när backend-systemet är anslutet.", "Регистрация будет доступна после подключения серверной части.", "Die Registrierung ist verfügbar, sobald das Backend verbunden ist.", "Registrace bude dostupná po připojení backendu."],
        ["Selected rating:", "Valittu arvosana:", "Valt betyg:", "Выбранная оценка:", "Ausgewählte Bewertung:", "Vybrané hodnocení:"],

        ["What was good?", "Mikä oli hyvää?", "Vad var bra?", "Что было хорошо?", "Was war gut?", "Co bylo dobré?"],
        ["What was bad?", "Mikä oli huonoa?", "Vad var dåligt?", "Что было плохо?", "Was war schlecht?", "Co bylo špatné?"],
        ["What could be improved?", "Mitä voisi parantaa?", "Vad kunde förbättras?", "Что можно улучшить?", "Was könnte verbessert werden?", "Co by se dalo zlepšit?"],
        ["Clear teaching.", "Selkeää opetusta.", "Tydlig undervisning.", "Понятное преподавание.", "Klarer Unterricht.", "Srozumitelná výuka."],
        ["Nothing major.", "Ei mitään erityistä.", "Inget större.", "Ничего существенного.", "Nichts Wesentliches.", "Nic zásadního."],
        ["More exercises.", "Lisää harjoituksia.", "Fler övningar.", "Больше упражнений.", "Mehr Übungen.", "Více cvičení."],
        ["Useful content.", "Hyödyllistä sisältöä.", "Användbart innehåll.", "Полезное содержание.", "Nützliche Inhalte.", "Užitečný obsah."],
        ["Fast pace.", "Nopea tahti.", "Högt tempo.", "Быстрый темп.", "Hohes Tempo.", "Rychlé tempo."],
        ["More examples.", "Lisää esimerkkejä.", "Fler exempel.", "Больше примеров.", "Mehr Beispiele.", "Více příkladů."],
        ["Helpful teacher.", "Avulias opettaja.", "Hjälpsam lärare.", "Отзывчивый преподаватель.", "Hilfsbereite Lehrkraft.", "Ochotný učitel."],
        ["Limited time.", "Aikaa oli rajallisesti.", "Begränsad tid.", "Мало времени.", "Begrenzte Zeit.", "Omezený čas."],
        ["More Q&A sessions.", "Lisää kysymys- ja vastaustilaisuuksia.", "Fler frågestunder.", "Больше сессий вопросов и ответов.", "Mehr Frage-und-Antwort-Runden.", "Více diskusí s otázkami a odpověďmi."],
        ["Modern design.", "Moderni ulkoasu.", "Modern design.", "Современный дизайн.", "Modernes Design.", "Moderní design."],
        ["Navigation is confusing.", "Navigointi on sekavaa.", "Navigeringen är förvirrande.", "Навигация непонятна.", "Die Navigation ist verwirrend.", "Navigace je nepřehledná."],
        ["Improve menus.", "Paranna valikoita.", "Förbättra menyerna.", "Улучшить меню.", "Menüs verbessern.", "Vylepšit nabídky."],
        ["Good materials.", "Hyvät materiaalit.", "Bra material.", "Хорошие материалы.", "Gute Materialien.", "Dobré materiály."],
        ["Some outdated files.", "Osa tiedostoista on vanhentuneita.", "Vissa filer är inaktuella.", "Некоторые файлы устарели.", "Einige Dateien sind veraltet.", "Některé soubory jsou zastaralé."],
        ["Update documents.", "Päivitä dokumentit.", "Uppdatera dokumenten.", "Обновить документы.", "Dokumente aktualisieren.", "Aktualizovat dokumenty."],
        ["Comfortable environment.", "Viihtyisä ympäristö.", "Trevlig miljö.", "Комфортная обстановка.", "Angenehme Umgebung.", "Příjemné prostředí."],
        ["Room is sometimes noisy.", "Tila on joskus meluisa.", "Rummet är ibland bullrigt.", "В помещении иногда шумно.", "Der Raum ist manchmal laut.", "V místnosti je někdy hlučno."],
        ["Improve sound insulation.", "Paranna äänieristystä.", "Förbättra ljudisoleringen.", "Улучшить звукоизоляцию.", "Schalldämmung verbessern.", "Zlepšit zvukovou izolaci."],
        ["Friendly support.", "Ystävällistä tukea.", "Vänlig support.", "Доброжелательная поддержка.", "Freundlicher Support.", "Příjemná podpora."],
        ["Long waiting times.", "Pitkät odotusajat.", "Långa väntetider.", "Долгое ожидание.", "Lange Wartezeiten.", "Dlouhé čekací doby."],
        ["Add online appointments.", "Lisää verkkotapaamisia.", "Lägg till möten online.", "Добавить онлайн-запись.", "Online-Termine anbieten.", "Přidat online schůzky."],
        ["Flexible learning.", "Joustava opiskelu.", "Flexibelt lärande.", "Гибкое обучение.", "Flexibles Lernen.", "Flexibilní výuka."],
        ["Occasional technical problems.", "Satunnaisia teknisiä ongelmia.", "Enstaka tekniska problem.", "Периодические технические проблемы.", "Gelegentliche technische Probleme.", "Občasné technické problémy."],
        ["Improve video quality.", "Paranna videon laatua.", "Förbättra videokvaliteten.", "Улучшить качество видео.", "Videoqualität verbessern.", "Zlepšit kvalitu videa."],
        ["Clean facilities.", "Siistit tilat.", "Rena lokaler.", "Чистые помещения.", "Saubere Einrichtungen.", "Čisté prostory."],
        ["Limited study spaces.", "Opiskelutiloja on vähän.", "Begränsat med studieplatser.", "Мало мест для занятий.", "Begrenzte Lernplätze.", "Málo studijních míst."],
        ["Add more quiet areas.", "Lisää hiljaisia tiloja.", "Skapa fler tysta områden.", "Добавить тихие зоны.", "Mehr Ruhezonen schaffen.", "Přidat více tichých míst."],
        ["Interesting event.", "Mielenkiintoinen tapahtuma.", "Intressant evenemang.", "Интересное мероприятие.", "Interessante Veranstaltung.", "Zajímavá akce."],
        ["Crowded venue.", "Tapahtumapaikka oli ahdas.", "Trång lokal.", "Переполненное помещение.", "Überfüllter Veranstaltungsort.", "Přeplněné místo."],
        ["Choose a larger room.", "Valitse suurempi tila.", "Välj ett större rum.", "Выбрать помещение побольше.", "Einen größeren Raum wählen.", "Vybrat větší místnost."],
        ["Good overall experience.", "Kokonaisuutena hyvä kokemus.", "Bra helhetsupplevelse.", "В целом хороший опыт.", "Insgesamt eine gute Erfahrung.", "Celkově dobrá zkušenost."],
        ["Communication could improve.", "Viestintää voisi parantaa.", "Kommunikationen kunde förbättras.", "Коммуникацию можно улучшить.", "Die Kommunikation könnte verbessert werden.", "Komunikaci by bylo možné zlepšit."],
        ["Send updates more often.", "Lähetä päivityksiä useammin.", "Skicka uppdateringar oftare.", "Отправлять обновления чаще.", "Häufiger Updates senden.", "Posílat aktualizace častěji."],

        // Django-sovelluksen sivujen tekstit. Nämä eivät näy staattisessa
        // demossa, joten ne pidetään omana ryhmänään.
        ["Restaurants", "ravintolaa", "restauranger", "ресторанов", "Restaurants", "restaurací"],
        ["Thank you for your feedback!", "Kiitos palautteestasi!", "Tack för din respons!", "Спасибо за ваш отзыв!", "Vielen Dank für Ihr Feedback!", "Děkujeme za vaši zpětnou vazbu!"],
        ["Feedback saved successfully.", "Palaute tallennettiin onnistuneesti.", "Responsen sparades.", "Отзыв успешно сохранён.", "Feedback erfolgreich gespeichert.", "Zpětná vazba byla uložena."],
        ["Thanks! Your earlier feedback for this topic was updated.", "Kiitos! Aiempi palautteesi tästä aiheesta päivitettiin.", "Tack! Din tidigare respons om det här ämnet uppdaterades.", "Спасибо! Ваш предыдущий отзыв по этой теме обновлён.", "Danke! Ihr früheres Feedback zu diesem Thema wurde aktualisiert.", "Děkujeme! Vaše dřívější zpětná vazba k tomuto tématu byla aktualizována."],
        ["Give Another Feedback", "Anna uusi palaute", "Ge ny respons", "Оставить ещё отзыв", "Weiteres Feedback geben", "Napsat další zpětnou vazbu"],
        ["Close", "Sulje", "Stäng", "Закрыть", "Schließen", "Zavřít"],
        ["No feedback has been submitted yet.", "Palautetta ei ole vielä annettu.", "Ingen respons har lämnats ännu.", "Отзывов пока нет.", "Es wurde noch kein Feedback abgegeben.", "Zatím nebyla odeslána žádná zpětná vazba."],
        ["Add New Restaurant", "Lisää uusi ravintola", "Lägg till en restaurang", "Добавить новый ресторан", "Neues Restaurant hinzufügen", "Přidat novou restauraci"],
        ["Restaurant Name", "Ravintolan nimi", "Restaurangens namn", "Название ресторана", "Restaurantname", "Název restaurace"],
        ["Enter restaurant name", "Anna ravintolan nimi", "Ange restaurangens namn", "Введите название ресторана", "Restaurantnamen eingeben", "Zadejte název restaurace"],
        ["Add Restaurant", "Lisää ravintola", "Lägg till restaurang", "Добавить ресторан", "Restaurant hinzufügen", "Přidat restauraci"],
        ["Existing Restaurants", "Nykyiset ravintolat", "Befintliga restauranger", "Существующие рестораны", "Vorhandene Restaurants", "Existující restaurace"],
        ["Category", "Kategoria", "Kategori", "Категория", "Kategorie", "Kategorie"],
        ["These are the restaurants the feedback form currently offers.", "Nämä ovat ravintolat, joista palautetta voi tällä hetkellä antaa.", "Det här är restaurangerna som responsformuläret erbjuder just nu.", "Это рестораны, по которым сейчас можно оставить отзыв.", "Dies sind die Restaurants, zu denen derzeit Feedback gegeben werden kann.", "Toto jsou restaurace, ke kterým lze nyní napsat zpětnou vazbu."],
        ["Topics are defined in the feedback form configuration (feedback/constants.py). Every topic listed there appears in the feedback form and in this list automatically.", "Aiheet määritellään palautelomakkeen asetuksissa (feedback/constants.py). Jokainen siellä listattu aihe näkyy automaattisesti sekä lomakkeessa että tässä luettelossa.", "Ämnena definieras i responsformulärets konfiguration (feedback/constants.py). Varje ämne som listas där visas automatiskt i formuläret och i den här listan.", "Темы задаются в настройках формы отзыва (feedback/constants.py). Каждая тема из этого файла автоматически появляется в форме и в этом списке.", "Die Themen werden in der Konfiguration des Feedback-Formulars (feedback/constants.py) festgelegt. Jedes dort aufgeführte Thema erscheint automatisch im Formular und in dieser Liste.", "Témata se definují v konfiguraci formuláře zpětné vazby (feedback/constants.py). Každé zde uvedené téma se automaticky zobrazí ve formuláři i v tomto seznamu."],
        ["Restaurants you add here appear in the feedback form immediately.", "Täällä lisätyt ravintolat näkyvät heti palautelomakkeessa.", "Restauranger du lägger till här visas direkt i responsformuläret.", "Добавленные здесь рестораны сразу появятся в форме отзыва.", "Hier hinzugefügte Restaurants erscheinen sofort im Feedback-Formular.", "Zde přidané restaurace se okamžitě zobrazí ve formuláři zpětné vazby."],
        ["Delete", "Poista pysyvästi", "Ta bort permanent", "Удалить навсегда", "Endgültig löschen", "Trvale odstranit"],
        ["Delete this restaurant and all of its feedback permanently?", "Poistetaanko ravintola ja kaikki sen palautteet pysyvästi?", "Ta bort restaurangen och all dess respons permanent?", "Удалить ресторан и все его отзывы навсегда?", "Restaurant und das gesamte zugehörige Feedback endgültig löschen?", "Trvale odstranit restauraci a veškerou její zpětnou vazbu?"],
        ["Delete this feedback permanently?", "Poistetaanko palaute pysyvästi?", "Ta bort responsen permanent?", "Удалить отзыв навсегда?", "Dieses Feedback endgültig löschen?", "Trvale odstranit tuto zpětnou vazbu?"],
        ["Delete removes the restaurant from the database together with all of its feedback.", "Delete poistaa ravintolan tietokannasta ja kaikki sen palautteet.", "Delete tar bort restaurangen från databasen tillsammans med all dess respons.", "Delete удаляет ресторан из базы данных вместе со всеми его отзывами.", "Delete entfernt das Restaurant samt dem gesamten zugehörigen Feedback aus der Datenbank.", "Delete trvale odstraní restauraci z databáze i s veškerou její zpětnou vazbou."],
        ["Topic deleted permanently.", "Aihe poistettiin pysyvästi.", "Ämnet togs bort permanent.", "Тема удалена навсегда.", "Thema wurde endgültig gelöscht.", "Téma bylo trvale odstraněno."],
        ["Feedback deleted successfully.", "Palaute poistettiin.", "Responsen togs bort.", "Отзыв удалён.", "Feedback wurde gelöscht.", "Zpětná vazba byla odstraněna."],
        ["The feedback was not found.", "Palautetta ei löytynyt.", "Responsen hittades inte.", "Отзыв не найден.", "Das Feedback wurde nicht gefunden.", "Zpětná vazba nebyla nalezena."],
        ["Restaurant", "Ravintola", "Restaurang", "Ресторан", "Restaurant", "Restaurace"],
        ["A topic with this name already exists.", "Tämän niminen aihe on jo olemassa.", "Det finns redan ett ämne med det här namnet.", "Тема с таким названием уже существует.", "Ein Thema mit diesem Namen existiert bereits.", "Téma s tímto názvem již existuje."],
        ["The name can be at most 100 characters.", "Nimi voi olla enintään 100 merkkiä.", "Namnet får vara högst 100 tecken.", "Название может содержать не более 100 символов.", "Der Name darf höchstens 100 Zeichen lang sein.", "Název může mít nejvýše 100 znaků."],
        ["The topic was not found.", "Aihetta ei löytynyt.", "Ämnet hittades inte.", "Тема не найдена.", "Das Thema wurde nicht gefunden.", "Téma nebylo nalezeno."],
        ["Deactivate a restaurant to hide it from the feedback form. Its feedback is kept and the restaurant can be activated again at any time.", "Poista ravintola käytöstä, niin se piilotetaan palautelomakkeesta. Palautteet säilyvät ja ravintolan voi ottaa uudelleen käyttöön milloin tahansa.", "Inaktivera en restaurang för att dölja den i responsformuläret. Responsen sparas och restaurangen kan aktiveras igen när som helst.", "Отключите ресторан, чтобы скрыть его в форме отзыва. Отзывы сохраняются, и ресторан можно снова включить в любой момент.", "Deaktivieren Sie ein Restaurant, um es im Feedbackformular auszublenden. Das Feedback bleibt erhalten und das Restaurant kann jederzeit wieder aktiviert werden.", "Deaktivujte restauraci, aby se skryla ve formuláři zpětné vazby. Zpětná vazba zůstane zachována a restauraci lze kdykoli znovu aktivovat."],
        ["Hides the restaurant from the feedback form. Its feedback is kept.", "Piilottaa ravintolan palautelomakkeesta. Palautteet säilyvät.", "Döljer restaurangen i responsformuläret. Responsen sparas.", "Скрывает ресторан в форме отзыва. Отзывы сохраняются.", "Blendet das Restaurant im Feedbackformular aus. Das Feedback bleibt erhalten.", "Skryje restauraci ve formuláři zpětné vazby. Zpětná vazba zůstane zachována."],
        ["Shows the restaurant in the feedback form again.", "Näyttää ravintolan taas palautelomakkeessa.", "Visar restaurangen i responsformuläret igen.", "Снова показывает ресторан в форме отзыва.", "Zeigt das Restaurant wieder im Feedbackformular an.", "Znovu zobrazí restauraci ve formuláři zpětné vazby."],
        ["Comments", "Kommentit", "Kommentarer", "Комментарии", "Kommentare", "Komentáře"],
        ["Good:", "Hyvää:", "Bra:", "Хорошее:", "Gut:", "Dobré:"],
        ["Needs improvement:", "Kehitettävää:", "Behöver förbättras:", "Что улучшить:", "Verbesserungsbedarf:", "Co zlepšit:"],
        ["Ideas:", "Ideat:", "Idéer:", "Идеи:", "Ideen:", "Nápady:"],
        ["No feedback", "Ei palautteita", "Ingen respons", "Нет отзывов", "Kein Feedback", "Žádná zpětná vazba"],
        ["View results", "Näytä tulokset", "Visa resultat", "Посмотреть результаты", "Ergebnisse ansehen", "Zobrazit výsledky"],
        ["Manage topics", "Hallinnoi aiheita", "Hantera ämnen", "Управление темами", "Themen verwalten", "Spravovat témata"],
        ["Add restaurants, rename them or deactivate them in Django administration. Only active topics appear on the feedback form.", "Lisää ravintoloita, nimeä niitä uudelleen tai poista ne käytöstä Djangon ylläpidossa. Vain aktiiviset aiheet näkyvät palautelomakkeella.", "Lägg till restauranger, byt namn på dem eller inaktivera dem i Djangos administration. Endast aktiva ämnen visas i formuläret.", "Добавляйте рестораны, переименовывайте их или отключайте в панели Django. В форме отображаются только активные темы.", "Fügen Sie Restaurants hinzu, benennen Sie sie um oder deaktivieren Sie sie in der Django-Verwaltung. Im Feedbackformular erscheinen nur aktive Themen.", "Přidávejte restaurace, přejmenovávejte je nebo deaktivujte v administraci Django. Ve formuláři se zobrazují pouze aktivní témata."],
        ["Open topic management", "Avaa aiheiden hallinta", "Öppna ämneshanteringen", "Открыть управление темами", "Themenverwaltung öffnen", "Otevřít správu témat"],
        ["Back to Admin", "Takaisin ylläpitoon", "Tillbaka till administrationen", "Назад в панель администратора", "Zurück zum Admin-Dashboard", "Zpět na nástěnku správce"],
        ["Django topic management", "Aiheiden hallinta Djangossa", "Ämneshantering i Django", "Управление темами Django", "Django-Themenverwaltung", "Správa témat v Djangu"]

    ]);

    let languageTrigger = null;
    let languageMenu = null;

    function ensureLanguageControls() {
        const header = document.querySelector(".site-header");
        if (!header) {
            return [];
        }

        // Kirjautumispainikkeet varmistetaan ennen kielivalitsinta, jotta
        // kielivalitsin on jokaisella sivulla oikeassa reunassa.
        let actions = header.querySelector(".auth-actions");
        if (!actions) {
            actions = document.createElement("div");
            actions.className = "auth-actions";
            header.appendChild(actions);
        }

        actions.classList.add("has-theme-toggle");
        if (!actions.querySelector("#theme-toggle")) {
            const themeButton = document.createElement("button");
            themeButton.type = "button";
            themeButton.id = "theme-toggle";
            themeButton.className = "theme-toggle";
            const darkTheme = document.documentElement.getAttribute("data-theme") === "dark";
            themeButton.setAttribute("aria-label", darkTheme ? "Switch to light mode" : "Switch to dark mode");
            themeButton.title = "Change theme";
            themeButton.textContent = darkTheme ? "☀️" : "🌙";
            actions.insertBefore(themeButton, actions.firstChild);
        }

        let switcher = header.querySelector(".language-switcher");
        if (!switcher) {
            switcher = document.createElement("div");
            switcher.className = "language-switcher";
            switcher.setAttribute("role", "group");
            header.appendChild(switcher);
        }

        if (!switcher.hasAttribute("data-i18n-aria")) {
            switcher.dataset.i18nAria = "chooseLanguage";
        }

        // Selainten <select>-elementti ei näytä lippukuvia, joten kielivalitsin
        // rakennetaan painikkeesta ja avattavasta listasta.
        let trigger = switcher.querySelector(".language-current");
        if (!trigger) {
            trigger = document.createElement("button");
            trigger.type = "button";
            trigger.className = "language-current";
            trigger.setAttribute("aria-haspopup", "listbox");
            trigger.setAttribute("aria-expanded", "false");
            trigger.setAttribute("aria-controls", "language-menu");
            trigger.dataset.i18nAria = "chooseLanguage";

            const currentFlag = document.createElement("span");
            currentFlag.className = "language-current-flag";
            currentFlag.setAttribute("aria-hidden", "true");

            const currentName = document.createElement("span");
            currentName.className = "language-current-name";

            const chevron = document.createElement("span");
            chevron.className = "language-chevron";
            chevron.setAttribute("aria-hidden", "true");

            trigger.append(currentFlag, currentName, chevron);
            switcher.appendChild(trigger);
        }

        let menu = switcher.querySelector(".language-menu");
        if (!menu) {
            menu = document.createElement("ul");
            menu.className = "language-menu";
            menu.id = "language-menu";
            menu.setAttribute("role", "listbox");
            menu.dataset.i18nAria = "chooseLanguage";
            menu.hidden = true;
            switcher.appendChild(menu);
        }

        languageTrigger = trigger;
        languageMenu = menu;

        languageNames.forEach(([code, name]) => {
            if (menu.querySelector(`[data-language="${code}"]`)) {
                return;
            }

            const item = document.createElement("li");
            item.className = "language-menu-item";
            item.setAttribute("role", "none");

            const option = document.createElement("button");
            option.type = "button";
            option.className = "language-option";
            option.dataset.language = code;
            option.lang = code;
            option.setAttribute("role", "option");
            option.setAttribute("aria-selected", "false");
            option.innerHTML = getLanguageFlagMarkup(code);

            const nameLabel = document.createElement("span");
            nameLabel.className = "language-option-name";
            nameLabel.textContent = name;
            option.appendChild(nameLabel);

            item.appendChild(option);
            menu.appendChild(item);
        });

        const nav = header.querySelector(".nav-links");
        const isStaticPage = nav && nav.querySelector('a[href="index.html"]');
        if (isStaticPage && !nav.querySelector('a[href="feedback_results.html"]')) {
            const resultsLink = document.createElement("a");
            resultsLink.href = "feedback_results.html";
            resultsLink.textContent = "Results";
            nav.appendChild(resultsLink);
        }

        return Array.from(switcher.querySelectorAll(".language-option"));
    }

    const languageOptions = ensureLanguageControls();

    const themeStorageKey = "feedback-system-theme";
    const themeButton = document.getElementById("theme-toggle");

    function applyTheme(theme) {
        document.documentElement.setAttribute("data-theme", theme);

        // Sivuilla, joilla ei ole otsaketta, teema asetetaan ilman painiketta.
        if (!themeButton) {
            return;
        }

        themeButton.textContent = theme === "dark" ? "☀️" : "🌙";
        themeButton.setAttribute(
            "aria-label",
            getTranslation(theme === "dark" ? "Switch to light mode" : "Switch to dark mode", document.documentElement.lang)
        );
        themeButton.title = getTranslation("Change theme", document.documentElement.lang);
    }

    let savedTheme;
    try {
        savedTheme = localStorage.getItem(themeStorageKey);
    } catch (error) {
        console.error("Could not read the saved theme preference:", error);
    }

    const preferredTheme = savedTheme === "light" || savedTheme === "dark"
        ? savedTheme
        : window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    applyTheme(preferredTheme);

    if (themeButton) {
        themeButton.addEventListener("click", () => {
            const nextTheme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
            try {
                localStorage.setItem(themeStorageKey, nextTheme);
            } catch (error) {
                console.error("Could not save the theme preference:", error);
            }
            applyTheme(nextTheme);
        });
    }

    const originalText = new WeakMap();
    const originalAttributes = new WeakMap();
    let activeLanguage = "en";

    function getTranslation(value, language) {
        if (language === "en") {
            return value;
        }
        const topicCount = value.match(/^(\d+) Topics?$/);
        if (topicCount) {
            const word = topicCount[1] === "1" ? "Topic" : "Topics";
            return `${topicCount[1]} ${getTranslation(word, language)}`;
        }
        const reviewCount = value.match(/^(\d+) reviews$/);
        if (reviewCount) {
            const reviewWords = { fi: "arviota", sv: "omdömen", ru: "отзывов", de: "Bewertungen", cs: "hodnocení" };
            return `${reviewCount[1]} ${reviewWords[language]}`;
        }
        const resultHeading = value.match(/^(.+) – (\d)\/5 ★$/);
        if (resultHeading) {
            return `${getTranslation(resultHeading[1], language)} – ${resultHeading[2]}/5 ★`;
        }
        const selectedRating = value.match(/^Selected rating: (\d+) \/ 5$/);
        if (selectedRating) {
            return `${getTranslation("Selected rating:", language)} ${selectedRating[1]} / 5`;
        }
        const values = textTranslations[value];
        return values ? values[languageIndexes[language] - 1] || value : value;
    }

    function translateTextNode(node, language) {
        const parent = node.parentElement;
        if (!parent || parent.closest("[data-i18n], .language-switcher, script, style")) {
            return;
        }

        if (!originalText.has(node)) {
            originalText.set(node, node.nodeValue);
        }
        const original = originalText.get(node);
        const trimmed = original.trim().replace(/\s+/g, " ");
        if (!trimmed) {
            return;
        }
        const translated = getTranslation(trimmed, language);
        if (translated !== trimmed) {
            const leading = original.match(/^\s*/)[0];
            const trailing = original.match(/\s*$/)[0];
            node.nodeValue = leading + translated + trailing;
        } else if (node.nodeValue.trim() !== original.trim()) {
            node.nodeValue = original;
        }
    }

    function translateSubtree(root, language) {
        if (root.nodeType === Node.TEXT_NODE) {
            translateTextNode(root, language);
        } else {
            const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
            let node;
            while ((node = walker.nextNode())) {
                translateTextNode(node, language);
            }
        }

        const elements = root.nodeType === Node.ELEMENT_NODE
            ? [root, ...root.querySelectorAll("*")]
            : [];
        elements.forEach(element => {
            if (element.matches("[data-i18n], [data-i18n-aria]") || element.closest(".language-switcher")) {
                return;
            }
            ["placeholder", "aria-label", "title", "alt", "data-confirm"].forEach(attribute => {
                if (!element.hasAttribute(attribute)) {
                    return;
                }
                let values = originalAttributes.get(element);
                if (!values) {
                    values = {};
                    originalAttributes.set(element, values);
                }
                if (values[attribute] === undefined) {
                    values[attribute] = element.getAttribute(attribute);
                }
                const original = values[attribute];
                element.setAttribute(attribute, getTranslation(original, language));
            });
        });
    }

    function applyLanguage(language) {
        const messages = translations[language];

        if (!messages) {
            console.error("Unsupported language:", language);
            return;
        }

        document.documentElement.lang = language;
        activeLanguage = language;

        document.querySelectorAll("[data-i18n]").forEach(element => {
            const message = messages[element.dataset.i18n];
            if (message !== undefined) {
                element.textContent = message;
            }
        });

        document.querySelectorAll("[data-i18n-aria]").forEach(element => {
            const message = messages[element.dataset.i18nAria];
            if (message !== undefined) {
                element.setAttribute("aria-label", message);
            }
        });

        applyTheme(document.documentElement.dataset.theme);

        translateSubtree(document.documentElement, language);

        languageOptions.forEach(option => {
            const isActive = option.dataset.language === language;
            option.setAttribute("aria-selected", String(isActive));
            option.classList.toggle("is-active", isActive);
        });

        // Valittu kieli ja sen lippu näkyvät myös suljetussa valitsimessa.
        if (languageTrigger) {
            const current = languageNames.find(([code]) => code === language);
            const currentFlag = languageTrigger.querySelector(".language-current-flag");
            const currentName = languageTrigger.querySelector(".language-current-name");
            if (currentFlag) {
                currentFlag.innerHTML = getLanguageFlagMarkup(language);
            }
            if (currentName && current) {
                currentName.textContent = current[1];
            }
            languageTrigger.lang = language;
        }
    }

    let savedLanguage = "en";
    try {
        savedLanguage = localStorage.getItem("feedback-system-language") || "en";
    } catch (error) {
        console.error("Could not read the saved language preference:", error);
    }

    if (!translations[savedLanguage]) {
        console.error("Unsupported saved language preference:", savedLanguage);
        savedLanguage = "en";
    }

    applyLanguage(savedLanguage);

    function setLanguageMenuOpen(open) {
        if (!languageTrigger || !languageMenu) {
            return;
        }
        languageMenu.hidden = !open;
        languageTrigger.setAttribute("aria-expanded", String(open));
        if (open) {
            const selected = languageMenu.querySelector('.language-option[aria-selected="true"]');
            const first = languageMenu.querySelector(".language-option");
            (selected || first).focus();
        }
    }

    if (languageTrigger && languageMenu) {
        languageTrigger.addEventListener("click", () => {
            setLanguageMenuOpen(languageMenu.hidden);
        });

        languageTrigger.addEventListener("keydown", event => {
            if (event.key === "ArrowDown" || event.key === "ArrowUp") {
                event.preventDefault();
                setLanguageMenuOpen(true);
            }
        });

        languageMenu.addEventListener("keydown", event => {
            const options = Array.from(languageMenu.querySelectorAll(".language-option"));
            if (!options.length) {
                return;
            }
            const index = options.indexOf(document.activeElement);

            if (event.key === "ArrowDown" || event.key === "ArrowUp") {
                event.preventDefault();
                const step = event.key === "ArrowDown" ? 1 : -1;
                options[(index + step + options.length) % options.length].focus();
            } else if (event.key === "Home") {
                event.preventDefault();
                options[0].focus();
            } else if (event.key === "End") {
                event.preventDefault();
                options[options.length - 1].focus();
            }
        });

        document.addEventListener("click", event => {
            if (!languageMenu.hidden && !languageTrigger.parentElement.contains(event.target)) {
                setLanguageMenuOpen(false);
            }
        });

        document.addEventListener("keydown", event => {
            if (event.key === "Escape" && !languageMenu.hidden) {
                setLanguageMenuOpen(false);
                languageTrigger.focus();
            }
        });

        // Valikko suljetaan, kun fokus siirtyy valitsimen ulkopuolelle
        // esimerkiksi Tab-näppäimellä.
        languageTrigger.parentElement.addEventListener("focusout", event => {
            const nextFocus = event.relatedTarget;
            if (!languageMenu.hidden &&
                (!nextFocus || !languageTrigger.parentElement.contains(nextFocus))) {
                setLanguageMenuOpen(false);
            }
        });
    }

    // Valittu kieli vaihdetaan ja tallennetaan, kun listan kohdetta klikataan.
    languageOptions.forEach(option => {
        option.addEventListener("click", () => {
            const language = option.dataset.language;
            applyLanguage(language);
            setLanguageMenuOpen(false);
            if (languageTrigger) {
                languageTrigger.focus();
            }

            try {
                localStorage.setItem("feedback-system-language", language);
            } catch (error) {
                console.error("Could not save the language preference:", error);
            }
        });
    });

    window.feedbackTranslate = function (text) {
        return getTranslation(String(text), activeLanguage);
    };

    const observer = new MutationObserver(records => {
        records.forEach(record => {
            record.addedNodes.forEach(node => {
                if (node.nodeType === Node.ELEMENT_NODE || node.nodeType === Node.TEXT_NODE) {
                    translateSubtree(node, activeLanguage);
                }
            });
        });
    });
    observer.observe(document.body, { childList: true, subtree: true });
})();
