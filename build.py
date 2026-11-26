"""Generates the static pages of driveorpass.tecknologiks.com (EN at the root, then fr/ de/ it/ es/).

Usage: python3 build.py .
"""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
SITE = "https://driveorpass.tecknologiks.com/"
STORE = "https://apps.apple.com/app/id1604373407"
APP_ID = "1604373407"
MAIL = "support@tecknologiks.com"
LANGS = ["en", "fr", "de", "it", "es"]
LANG_NAMES = {"en": "English", "fr": "Français", "de": "Deutsch", "it": "Italiano", "es": "Español"}

PAGES = {
    "en": {"home": "index.html", "privacy": "privacy.html", "support": "support.html", "legal": "legal.html"},
    "fr": {"home": "index.html", "privacy": "confidentialite.html", "support": "support.html", "legal": "mentions-legales.html"},
    "de": {"home": "index.html", "privacy": "datenschutz.html", "support": "support.html", "legal": "impressum.html"},
    "it": {"home": "index.html", "privacy": "privacy.html", "support": "supporto.html", "legal": "note-legali.html"},
    "es": {"home": "index.html", "privacy": "privacidad.html", "support": "soporte.html", "legal": "aviso-legal.html"},
}

L = {
    "en": dict(home="Home", privacy="Privacy", support="Support", legal="Legal notice", privacy_long="Privacy policy",
               nav="Navigation", legal_nav="Legal links", lang="Language", updated="Last updated: November 26, 2026",
               trademarks="App Store and Apple Maps are trademarks of Apple Inc. Google AdMob is a trademark of Google LLC.",
               store="Download on the App Store", free="Free, with ads. For iPhone."),
    "fr": dict(home="Accueil", privacy="Confidentialité", support="Support", legal="Mentions légales", privacy_long="Politique de confidentialité",
               nav="Navigation", legal_nav="Liens légaux", lang="Langue", updated="Dernière mise à jour : 26 novembre 2026",
               trademarks="App Store et Plans sont des marques d’Apple Inc. Google AdMob est une marque de Google LLC.",
               store="Télécharger sur l’App Store", free="Gratuit, avec des pubs. Pour iPhone."),
    "de": dict(home="Start", privacy="Datenschutz", support="Support", legal="Impressum", privacy_long="Datenschutzerklärung",
               nav="Navigation", legal_nav="Rechtliche Links", lang="Sprache", updated="Zuletzt aktualisiert: 26. November 2026",
               trademarks="App Store und Karten sind Marken von Apple Inc. Google AdMob ist eine Marke von Google LLC.",
               store="Laden im App Store", free="Kostenlos, mit Werbung. Für iPhone."),
    "it": dict(home="Home", privacy="Privacy", support="Supporto", legal="Note legali", privacy_long="Informativa sulla privacy",
               nav="Navigazione", legal_nav="Link legali", lang="Lingua", updated="Ultimo aggiornamento: 26 novembre 2026",
               trademarks="App Store e Mappe sono marchi di Apple Inc. Google AdMob è un marchio di Google LLC.",
               store="Scarica dall’App Store", free="Gratis, con pubblicità. Per iPhone."),
    "es": dict(home="Inicio", privacy="Privacidad", support="Soporte", legal="Aviso legal", privacy_long="Política de privacidad",
               nav="Navegación", legal_nav="Enlaces legales", lang="Idioma", updated="Última actualización: 26 de noviembre de 2026",
               trademarks="App Store y Mapas son marcas de Apple Inc. Google AdMob es una marca de Google LLC.",
               store="Descargar en el App Store", free="Gratis, con anuncios. Para iPhone."),
}

# Ready-made reminder shown on every page (rule: never "you can drive", always "when in doubt, don't drive").
DISCLAIMER = {
    "en": "Drive or Pass starts from a reading measured by your own breathalyzer. It does not replace a certified breathalyzer or the law: when in doubt, don't drive.",
    "fr": "Drive or Pass part d’une mesure de ton éthylotest. Il ne remplace ni un éthylotest homologué ni la loi : dans le doute, ne conduis pas.",
    "de": "Drive or Pass geht von deiner eigenen Messung aus. Es ersetzt weder einen zugelassenen Alkoholtester noch das Gesetz: Im Zweifel fahr nicht.",
    "it": "Drive or Pass parte dalla misura del tuo etilometro. Non sostituisce un etilometro omologato né la legge: nel dubbio, non guidare.",
    "es": "Drive or Pass parte de la medición de tu alcoholímetro. No sustituye a un alcoholímetro homologado ni a la ley: ante la duda, no conduzcas.",
}


CUR = ' aria-current="page"'
CURL = ' aria-current="true"'


def page_path(lang, page):
    return (OUT if lang == "en" else OUT / lang) / PAGES[lang][page]


def url_of(lang, page):
    """Absolute URL of a page."""
    name = "" if page == "home" else PAGES[lang][page]
    return SITE + ("" if lang == "en" else lang + "/") + name


def href(from_lang, to_lang, page):
    """Relative link from a page in from_lang to the page `page` in to_lang."""
    name = "" if page == "home" else PAGES[to_lang][page]
    if from_lang == to_lang:
        return name or "./"
    if from_lang == "en":
        return f"{to_lang}/{name}"
    if to_lang == "en":
        return f"../{name}"
    return f"../{to_lang}/{name}"


def render(lang, page, title, description, body):
    pre = "" if lang == "en" else "../"
    T = L[lang]
    nav = "\n".join(
        f'        <a href="{href(lang, lang, p)}"{CUR if p == page else ""}>{T[p]}</a>'
        for p in ("support", "privacy"))
    foot = "\n".join(
        f'        <a href="{href(lang, lang, p)}">{T["privacy_long"] if p == "privacy" else T[p]}</a>'
        for p in ("home", "support", "privacy", "legal"))
    langs = "\n".join(
        f'        <a href="{href(lang, o, page)}" hreflang="{o}" lang="{o}"{CURL if o == lang else ""}>{LANG_NAMES[o]}</a>'
        for o in LANGS)
    alts = "\n".join(f'  <link rel="alternate" hreflang="{o}" href="{url_of(o, page)}">' for o in LANGS)
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{url_of("en", page)}">'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#1c1d20" media="(prefers-color-scheme: dark)">
  <meta name="theme-color" content="#e8e9ec" media="(prefers-color-scheme: light)">
  <meta name="apple-itunes-app" content="app-id={APP_ID}">
  <link rel="icon" href="{pre}assets/icon.png">
  <link rel="canonical" href="{url_of(lang, page)}">
{alts}
  <link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
  <div class="wrap">
    <header class="site">
      <a class="brand" href="{href(lang, lang, "home")}"><img src="{pre}assets/icon.png" width="36" height="36" alt="">Drive or Pass</a>
      <nav class="site" aria-label="{T['nav']}">
{nav}
      </nav>
    </header>
    <nav class="langs" aria-label="{T['lang']}">
{langs}
    </nav>

{body}

    <footer class="site">
      <nav aria-label="{T['legal_nav']}">
{foot}
      </nav>
      <p>{T['trademarks']}</p>
      <p>© 2026 <a href="https://tecknologiks.com/">TecKnologikS</a></p>
    </footer>
  </div>
</body>
</html>
"""


# ---------------------------------------------------------------- Home

HOME = {
    "en": dict(
        title="Drive or Pass: your breathalyzer vs. the law",
        desc="Type your breathalyzer reading and Drive or Pass compares it with the legal limit where you are. Free on iPhone.",
        lead="Just blew into a breathalyzer? Type the reading and Drive or Pass compares it with the legal limit of the place where you are, then gives you a clear verdict.",
        shots=("Reading entry", "Verdict under the legal limit", "PASS with ways to get home"),
        features=[
            ("Your reading, your limit", "Enter the level in mg/L, g/L, µg/100 mL, mg/100 mL or % BAC. The limit applies for your country and driver type."),
            ("Over 110 countries and regions", "Including all 50 US states, the Canadian provinces and the UK nations. Limits are built into the app: no connection needed."),
            ("The verdict at a glance", "“Under the legal limit”, a warning when you are close, or a big PASS."),
            ("Get home without driving", "Over the limit? Directions home, nearby taxis or someone to call, in one tap. Plus an estimated time to test again, with a reminder."),
            ("Private by design", "No account, no analytics. Your home and contact stay on your phone."),
            ("Free", "No purchase. A banner ad is shown, with your consent first."),
        ]),
    "fr": dict(
        title="Drive or Pass : ton éthylotest face à la loi",
        desc="Tape le taux mesuré par ton éthylotest : Drive or Pass le compare à la limite légale de l’endroit où tu es. Gratuit sur iPhone.",
        lead="Tu viens de souffler dans un éthylotest ? Tape le taux mesuré : Drive or Pass le compare à la limite légale de l’endroit où tu es et te donne un verdict clair.",
        shots=("Saisie du taux", "Verdict sous la limite légale", "PASS avec des solutions pour rentrer"),
        features=[
            ("Ton taux, ta limite", "Saisis le taux en mg/L, g/L, µg/100 mL, mg/100 mL ou % BAC. La limite s’applique selon ton pays et ton type de conducteur."),
            ("Plus de 110 pays et régions", "Dont les 50 États américains, les provinces canadiennes et les nations du Royaume-Uni. Les limites sont dans l’app : aucune connexion nécessaire."),
            ("Le verdict en un regard", "« Sous la limite légale », un avertissement quand tu frôles la limite, ou PASS en grand."),
            ("Rentrer sans conduire", "Au-dessus de la limite : itinéraire vers chez toi, taxi à proximité ou un proche à appeler, en un geste. Plus une heure estimée pour refaire un test, avec un rappel."),
            ("Discret par conception", "Pas de compte, pas d’analytics. Ton domicile et ton proche restent sur ton téléphone."),
            ("Gratuit", "Aucun achat. Une bannière de pub s’affiche, avec ton consentement d’abord."),
        ]),
    "de": dict(
        title="Drive or Pass: dein Alkoholtest vs. Grenzwert",
        desc="Gib den Wert deines Alkoholtesters ein: Drive or Pass vergleicht ihn mit dem gesetzlichen Limit an deinem Ort. Kostenlos für iPhone.",
        lead="Gerade in einen Alkoholtester gepustet? Gib den Wert ein: Drive or Pass vergleicht ihn mit dem gesetzlichen Limit dort, wo du bist, und gibt dir ein klares Ergebnis.",
        shots=("Eingabe des Werts", "Ergebnis unter dem gesetzlichen Limit", "PASS mit Wegen nach Hause"),
        features=[
            ("Dein Wert, dein Limit", "Gib den Wert in mg/L, g/L, µg/100 mL, mg/100 mL oder % BAC ein. Das Limit gilt für dein Land und deinen Fahrertyp."),
            ("Über 110 Länder und Regionen", "Darunter alle 50 US-Bundesstaaten, die kanadischen Provinzen und die Landesteile des Vereinigten Königreichs. Die Limits sind in der App: keine Verbindung nötig."),
            ("Das Ergebnis auf einen Blick", "„Unter dem gesetzlichen Limit“, ein Hinweis, wenn du knapp darunter liegst, oder ein großes PASS."),
            ("Heimkommen ohne Auto", "Über dem Limit? Route nach Hause, Taxis in der Nähe oder jemanden anrufen, mit einem Tippen. Dazu eine geschätzte Uhrzeit für einen neuen Test, mit Erinnerung."),
            ("Datensparsam", "Kein Konto, keine Analyse-Tools. Dein Zuhause und dein Kontakt bleiben auf deinem Telefon."),
            ("Kostenlos", "Kein Kauf nötig. Es wird ein Werbebanner angezeigt, vorher mit deiner Einwilligung."),
        ]),
    "it": dict(
        title="Drive or Pass: il tuo etilometro e la legge",
        desc="Inserisci il tasso misurato dal tuo etilometro: Drive or Pass lo confronta con il limite legale del luogo in cui sei. Gratis su iPhone.",
        lead="Hai appena soffiato in un etilometro? Inserisci il tasso misurato: Drive or Pass lo confronta con il limite legale del luogo in cui sei e ti dà un verdetto chiaro.",
        shots=("Inserimento del tasso", "Verdetto sotto il limite legale", "PASS con modi per tornare a casa"),
        features=[
            ("Il tuo tasso, il tuo limite", "Inserisci il tasso in mg/L, g/L, µg/100 mL, mg/100 mL o % BAC. Il limite vale per il tuo paese e il tuo tipo di conducente."),
            ("Oltre 110 paesi e regioni", "Tra cui i 50 stati USA, le province canadesi e le nazioni del Regno Unito. I limiti sono nell’app: nessuna connessione necessaria."),
            ("Il verdetto a colpo d’occhio", "«Sotto il limite legale», un avviso quando sei vicino al limite, oppure un grande PASS."),
            ("Tornare a casa senza guidare", "Oltre il limite? Percorso verso casa, taxi nelle vicinanze o qualcuno da chiamare, con un tocco. Più un’ora stimata per rifare il test, con un promemoria."),
            ("Riservata per natura", "Nessun account, nessuna analisi. La tua casa e il tuo contatto restano sul telefono."),
            ("Gratis", "Nessun acquisto. Viene mostrato un banner pubblicitario, prima con il tuo consenso."),
        ]),
    "es": dict(
        title="Drive or Pass: tu alcoholímetro y la ley",
        desc="Introduce la tasa de tu alcoholímetro: Drive or Pass la compara con el límite legal del lugar donde estás. Gratis en iPhone.",
        lead="¿Acabas de soplar en un alcoholímetro? Introduce la tasa medida: Drive or Pass la compara con el límite legal del lugar donde estás y te da un veredicto claro.",
        shots=("Entrada de la tasa", "Veredicto por debajo del límite legal", "PASS con formas de volver a casa"),
        features=[
            ("Tu tasa, tu límite", "Introduce la tasa en mg/L, g/L, µg/100 mL, mg/100 mL o % BAC. El límite se aplica según tu país y tu tipo de conductor."),
            ("Más de 110 países y regiones", "Entre ellos los 50 estados de EE. UU., las provincias de Canadá y las naciones del Reino Unido. Los límites están en la app: no necesita conexión."),
            ("El veredicto de un vistazo", "«Por debajo del límite legal», un aviso cuando estás cerca del límite, o un gran PASS."),
            ("Volver a casa sin conducir", "¿Por encima del límite? Ruta a casa, taxis cercanos o alguien a quien llamar, con un toque. Además, una hora estimada para repetir la prueba, con un recordatorio."),
            ("Privada por diseño", "Sin cuenta, sin analíticas. Tu domicilio y tu contacto se quedan en tu teléfono."),
            ("Gratis", "Sin compras. Se muestra un banner publicitario, antes con tu consentimiento."),
        ]),
}


def home_body(lang):
    h, T = HOME[lang], L[lang]
    pre = "" if lang == "en" else "../"
    shots = "\n".join(
        f'        <img src="{pre}assets/shots/{lang}-{n}.jpg" width="480" height="1043" alt="{a}" loading="lazy">'
        for n, a in zip(("01-input", "02-drive", "03-passDock"), h["shots"]))
    feats = "\n".join(f'        <div class="feature"><h3>{a}</h3><p>{b}</p></div>' for a, b in h["features"])
    return f"""    <main>
      <section class="hero">
        <img class="icon" src="{pre}assets/icon.png" width="120" height="120" alt="Drive or Pass">
        <h1><span class="drive">Drive</span> or <span class="pass">PASS</span>?</h1>
        <p class="lead">{h['lead']}</p>
        <a class="button" href="{STORE}">{T['store']}</a>
        <p class="note">{T['free']}</p>
      </section>

      <div class="shots">
{shots}
      </div>

      <section class="features">
{feats}
      </section>

      <div class="warning"><p>{DISCLAIMER[lang]}</p></div>
    </main>"""


# ---------------------------------------------------------------- Privacy
# Each section: (anchor id or "", heading, html). "@@MAIL@@" is replaced by the contact address.

AD_TABLE_HEAD = {
    "en": ("Data", "Purpose"), "fr": ("Donnée", "Finalité"), "de": ("Daten", "Zweck"),
    "it": ("Dato", "Finalità"), "es": ("Dato", "Finalidad"),
}


def table(head, rows):
    r = "\n".join(f"          <tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return f"""<div class="table-wrap"><table>
        <thead><tr><th>{head[0]}</th><th>{head[1]}</th></tr></thead>
        <tbody>
{r}
        </tbody>
      </table></div>"""


def ad_table(lang):
    rows = {
        "en": [("Device identifier (advertising identifier, only if you allow tracking)", "Third-party advertising, developer’s advertising, analytics; used to track you across other companies’ apps and websites only with your permission"),
               ("Advertising data (ads seen)", "Third-party advertising, developer’s advertising, analytics"),
               ("Product interactions (app launches, taps on the ad)", "Third-party advertising, analytics, app functionality"),
               ("Approximate location (from your IP address)", "Third-party advertising, analytics, app functionality"),
               ("Crash data, performance data and other diagnostics", "Analytics, app functionality")],
        "fr": [("Identifiant de l’appareil (identifiant publicitaire, seulement si tu autorises le suivi)", "Publicité tierce, publicité du développeur, mesure d’audience ; sert à te suivre sur les apps et sites d’autres sociétés uniquement avec ton accord"),
               ("Données publicitaires (annonces vues)", "Publicité tierce, publicité du développeur, mesure d’audience"),
               ("Interactions avec le produit (lancements de l’app, touches sur la pub)", "Publicité tierce, mesure d’audience, fonctionnement de l’app"),
               ("Localisation approximative (à partir de l’adresse IP)", "Publicité tierce, mesure d’audience, fonctionnement de l’app"),
               ("Données de plantage, de performance et autres diagnostics", "Mesure d’audience, fonctionnement de l’app")],
        "de": [("Gerätekennung (Werbe-ID, nur wenn du Tracking erlaubst)", "Werbung Dritter, Werbung des Entwicklers, Analyse; dient nur mit deiner Erlaubnis dazu, dich über Apps und Websites anderer Unternehmen hinweg zu verfolgen"),
               ("Werbedaten (gesehene Anzeigen)", "Werbung Dritter, Werbung des Entwicklers, Analyse"),
               ("Produktinteraktionen (App-Starts, Tippen auf die Anzeige)", "Werbung Dritter, Analyse, App-Funktionalität"),
               ("Ungefährer Standort (aus deiner IP-Adresse)", "Werbung Dritter, Analyse, App-Funktionalität"),
               ("Absturz-, Leistungs- und sonstige Diagnosedaten", "Analyse, App-Funktionalität")],
        "it": [("Identificatore del dispositivo (identificatore pubblicitario, solo se consenti il tracciamento)", "Pubblicità di terzi, pubblicità dello sviluppatore, analisi; serve a seguirti tra app e siti di altre società solo con il tuo consenso"),
               ("Dati pubblicitari (annunci visti)", "Pubblicità di terzi, pubblicità dello sviluppatore, analisi"),
               ("Interazioni con il prodotto (avvii dell’app, tocchi sull’annuncio)", "Pubblicità di terzi, analisi, funzionalità dell’app"),
               ("Posizione approssimativa (dal tuo indirizzo IP)", "Pubblicità di terzi, analisi, funzionalità dell’app"),
               ("Dati su arresti anomali, prestazioni e altra diagnostica", "Analisi, funzionalità dell’app")],
        "es": [("Identificador del dispositivo (identificador publicitario, solo si permites el seguimiento)", "Publicidad de terceros, publicidad del desarrollador, analíticas; sirve para seguirte por apps y sitios web de otras empresas solo con tu permiso"),
               ("Datos publicitarios (anuncios vistos)", "Publicidad de terceros, publicidad del desarrollador, analíticas"),
               ("Interacciones con el producto (inicios de la app, toques en el anuncio)", "Publicidad de terceros, analíticas, funcionalidad de la app"),
               ("Ubicación aproximada (a partir de tu dirección IP)", "Publicidad de terceros, analíticas, funcionalidad de la app"),
               ("Datos de fallos, de rendimiento y otros diagnósticos", "Analíticas, funcionalidad de la app")],
    }[lang]
    return table(AD_TABLE_HEAD[lang], rows)


def provider_table(lang):
    head = {"en": ("Provider", "Role"), "fr": ("Prestataire", "Rôle"), "de": ("Anbieter", "Rolle"),
            "it": ("Fornitore", "Ruolo"), "es": ("Proveedor", "Función")}[lang]
    rows = {
        "en": [("Google LLC / Google Ireland Ltd", "Ads (AdMob) and the consent form (User Messaging Platform)"),
               ("Apple Inc.", "App Store, App Tracking Transparency, Apple Maps links, and the place-name lookup that turns your approximate position into a country or region"),
               ("GitHub, Inc. (United States)", "Hosting of this website (technical connection data such as your IP address)")],
        "fr": [("Google LLC / Google Ireland Ltd", "Publicité (AdMob) et formulaire de consentement (User Messaging Platform)"),
               ("Apple Inc.", "App Store, App Tracking Transparency, liens Plans, et recherche du nom de lieu qui transforme ta position approximative en pays ou région"),
               ("GitHub, Inc. (États-Unis)", "Hébergement de ce site (données techniques de connexion, comme l’adresse IP)")],
        "de": [("Google LLC / Google Ireland Ltd", "Werbung (AdMob) und Einwilligungsformular (User Messaging Platform)"),
               ("Apple Inc.", "App Store, App Tracking Transparency, Links zu Karten und die Ortsabfrage, die deine ungefähre Position in ein Land oder eine Region umwandelt"),
               ("GitHub, Inc. (USA)", "Hosting dieser Website (technische Verbindungsdaten wie deine IP-Adresse)")],
        "it": [("Google LLC / Google Ireland Ltd", "Pubblicità (AdMob) e modulo di consenso (User Messaging Platform)"),
               ("Apple Inc.", "App Store, App Tracking Transparency, link a Mappe e ricerca del nome del luogo che trasforma la tua posizione approssimativa in un paese o una regione"),
               ("GitHub, Inc. (Stati Uniti)", "Hosting di questo sito (dati tecnici di connessione come l’indirizzo IP)")],
        "es": [("Google LLC / Google Ireland Ltd", "Publicidad (AdMob) y formulario de consentimiento (User Messaging Platform)"),
               ("Apple Inc.", "App Store, App Tracking Transparency, enlaces a Mapas y la búsqueda del nombre del lugar que convierte tu posición aproximada en un país o una región"),
               ("GitHub, Inc. (Estados Unidos)", "Alojamiento de este sitio (datos técnicos de conexión como la dirección IP)")],
    }[lang]
    return table(head, rows)


PRIVACY = {
    "en": dict(
        title="Privacy policy | Drive or Pass",
        desc="How Drive or Pass handles your data: everything on your phone, approximate location, Google AdMob ads, consent and tracking choices.",
        h1="Privacy policy",
        summary="<strong>In short:</strong> Drive or Pass has no account and no server of its own. Your readings, your home and your contact stay on your phone. The app shows a banner ad through Google AdMob, which collects data to serve and measure ads, and may track you across other companies’ apps and websites only if you allow it. Your approximate position is used once to pick the country and region, sent only to Apple’s place-name lookup, and never stored.",
        sections=[
            ("", "1. Who is responsible", "<p>Drive or Pass and this website are published by TecKnologikS, data controller under the General Data Protection Regulation (GDPR). Contact for any question about your data: <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>.</p>"),
            ("", "2. Data that stays on your phone",
             "<p>The legal limits are built into the app: it does not contact any server of ours to compute a verdict. The readings you type and the verdicts are calculated and kept on your phone. The country and region you choose, and your home address, the name and phone number of your contact (picked with the iOS contact picker or typed by you), are stored on your phone only. They are never sent to TecKnologikS or to a third party by the app. Deleting the app erases them.</p>"),
            ("", "3. Location",
             "<p>If you allow it, the app uses your approximate position (reduced precision), only while you are using the app, to select the country and region whose limit applies. The position is sent only to Apple’s place-name lookup (reverse geocoding) to find the country or region, and is never stored: only the resulting country or region code is kept. If you refuse, you choose the country and region yourself.</p>"),
            ("", "4. Directions, taxis and phone calls",
             "<p>Under a PASS, the app opens Apple Maps links: directions home (the address you stored is part of the link) or a search for nearby taxis. iOS opens them in your default navigation app, or in Maps. The app can also start a phone call to your contact. Those apps then handle the data under their own policies.</p>"),
            ("", "5. Notifications",
             "<p>The “take a new test” reminder is a local notification scheduled on your phone. It needs no server. You can turn notifications off in iOS Settings.</p>"),
            ("", "6. Advertising (Google AdMob)",
             "<p>The app shows a banner ad on the entry screen, provided by Google AdMob. No ad is requested before you have answered the consent form where it applies. The Google Mobile Ads SDK collects the following data:</p>\n      @@ADTABLE@@\n      <p>Learn more in <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from sites or apps that use its services</a> and in <a href=\"https://policies.google.com/privacy\">Google’s privacy policy</a>.</p>\n      <h3>Your consent</h3>\n      <ul>\n        <li><strong>In the European Economic Area, the United Kingdom and Switzerland</strong>, a consent form from Google is shown at launch. You can accept, refuse or choose by purpose. If you refuse, ads may still be shown, without personalisation.</li>\n        <li><strong>On iOS</strong>, the system then asks whether the app may track you across other companies’ apps and websites (App Tracking Transparency). If you refuse, the advertising identifier is not shared.</li>\n      </ul>"),
            ("", "7. Service providers", "@@PROVIDERS@@\n      <p>Some providers are located outside the European Union. These transfers are covered by the safeguards provided by the GDPR (in particular the EU–US Data Privacy Framework or standard contractual clauses).</p>"),
            ("", "8. Legal bases",
             "<ul>\n        <li>Your consent: personalised ads, the advertising identifier, and storing or reading information on your device for advertising; your position, which you allow in iOS.</li>\n        <li>Our legitimate interest: showing non-personalised ads that keep the app free, and measuring and protecting them against fraud.</li>\n      </ul>"),
            ("", "9. How long",
             "<ul>\n        <li>Data on your phone: until you delete the app, or until you change it in the app.</li>\n        <li>Advertising data: kept by Google under its own retention rules.</li>\n        <li>Apple services: under Apple’s own rules.</li>\n      </ul>"),
            ("choices", "10. Changing your choices and deleting your data",
             "<ul>\n        <li><strong>Tracking and advertising identifier:</strong> iOS Settings → Privacy &amp; Security → Tracking, then turn off Drive or Pass.</li>\n        <li><strong>Location:</strong> iOS Settings → Privacy &amp; Security → Location Services → Drive or Pass.</li>\n        <li><strong>Consent form (EEA, UK, Switzerland):</strong> write to <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a> to change or withdraw your choice.</li>\n        <li><strong>Notifications:</strong> iOS Settings → Notifications → Drive or Pass.</li>\n        <li><strong>Home and contact:</strong> edit or remove them in the app, or delete the app to erase everything it stored.</li>\n      </ul>\n      <p>TecKnologikS has no account and no user database, so there is nothing else to delete on our side.</p>"),
            ("", "11. Your rights", "<p>You have the right to access, rectify, erase, object to, restrict and port your data, and to withdraw your consent. To exercise them, write to <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. For data held by Google or Apple, you can also contact them directly. You can lodge a complaint with your data protection authority (in France, the CNIL: <a href=\"https://www.cnil.fr\">www.cnil.fr</a>).</p>"),
            ("", "12. Children", "<p>Drive or Pass is not intended for children under 13. TecKnologikS does not knowingly collect personal data from children under 13.</p>"),
            ("", "13. This website", "<p>This website sets no cookies, runs no script and loads no third-party resources.</p>"),
            ("", "14. Changes", "<p>If this policy changes, the date at the top of the page will be updated.</p>"),
        ]),
    "fr": dict(
        title="Politique de confidentialité | Drive or Pass",
        desc="Comment Drive or Pass traite tes données : tout sur ton téléphone, position approximative, pubs Google AdMob, choix de consentement et de suivi.",
        h1="Politique de confidentialité",
        summary="<strong>En bref :</strong> Drive or Pass n’a ni compte ni serveur à lui. Tes taux, ton domicile et ton proche restent sur ton téléphone. L’app affiche une bannière de pub via Google AdMob, qui collecte des données pour diffuser et mesurer les annonces, et ne peut te suivre sur les apps et sites d’autres sociétés que si tu l’autorises. Ta position approximative sert une fois à choisir le pays et la région, n’est envoyée qu’à la recherche de lieu d’Apple, et n’est jamais stockée.",
        sections=[
            ("", "1. Responsable du traitement", "<p>Drive or Pass et ce site sont édités par TecKnologikS, responsable du traitement au sens du Règlement général sur la protection des données (RGPD). Contact pour toute question sur tes données : <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>.</p>"),
            ("", "2. Données qui restent sur ton téléphone",
             "<p>Les limites légales sont dans l’app : elle ne contacte aucun serveur à nous pour calculer un verdict. Les taux que tu saisis et les verdicts sont calculés et gardés sur ton téléphone. Le pays et la région que tu choisis, ton adresse de domicile, le nom et le numéro de ton proche (choisi dans Contacts avec le sélecteur d’iOS ou tapé par toi) sont stockés uniquement sur ton téléphone. L’app ne les envoie ni à TecKnologikS ni à un tiers. Supprimer l’app les efface.</p>"),
            ("", "3. Position",
             "<p>Si tu l’autorises, l’app utilise ta position approximative (précision réduite), seulement pendant que tu l’utilises, pour choisir le pays et la région dont la limite s’applique. La position est envoyée uniquement à la recherche de lieu d’Apple (géocodage inverse) pour trouver le pays ou la région, et n’est jamais stockée : seul le code du pays ou de la région obtenu est gardé. Si tu refuses, tu choisis toi-même le pays et la région.</p>"),
            ("", "4. Itinéraire, taxis et appels",
             "<p>Sous un PASS, l’app ouvre des liens Plans d’Apple : itinéraire vers chez toi (l’adresse enregistrée fait partie du lien) ou recherche de taxis à proximité. iOS les ouvre dans ton app de navigation par défaut, ou dans Plans. L’app peut aussi lancer un appel vers ton proche. Ces apps traitent ensuite les données selon leurs propres règles.</p>"),
            ("", "5. Notifications",
             "<p>Le rappel « Refais un test » est une notification locale programmée sur ton téléphone. Elle n’utilise aucun serveur. Tu peux désactiver les notifications dans les Réglages iOS.</p>"),
            ("", "6. Publicité (Google AdMob)",
             "<p>L’app affiche une bannière de pub sur l’écran de saisie, fournie par Google AdMob. Aucune pub n’est demandée avant que tu aies répondu au formulaire de consentement là où il s’applique. Le SDK Google Mobile Ads collecte les données suivantes :</p>\n      @@ADTABLE@@\n      <p>Pour en savoir plus : <a href=\"https://policies.google.com/technologies/partner-sites?hl=fr\">Comment Google utilise les informations des sites ou applications qui utilisent ses services</a> et <a href=\"https://policies.google.com/privacy?hl=fr\">les règles de confidentialité de Google</a>.</p>\n      <h3>Ton consentement</h3>\n      <ul>\n        <li><strong>Dans l’Espace économique européen, au Royaume-Uni et en Suisse</strong>, un formulaire de consentement de Google s’affiche au lancement. Tu peux accepter, refuser ou choisir finalité par finalité. Si tu refuses, des pubs peuvent quand même s’afficher, sans personnalisation.</li>\n        <li><strong>Sur iOS</strong>, le système demande ensuite si l’app peut te suivre sur les apps et sites d’autres sociétés (App Tracking Transparency). Si tu refuses, l’identifiant publicitaire n’est pas partagé.</li>\n      </ul>"),
            ("", "7. Prestataires", "@@PROVIDERS@@\n      <p>Certains prestataires sont situés hors de l’Union européenne. Ces transferts sont encadrés par les garanties prévues par le RGPD (notamment le Data Privacy Framework UE–États-Unis ou des clauses contractuelles types).</p>"),
            ("", "8. Bases légales",
             "<ul>\n        <li>Ton consentement : publicité personnalisée, identifiant publicitaire, stockage ou lecture d’informations sur ton appareil à des fins publicitaires ; ta position, que tu autorises dans iOS.</li>\n        <li>Notre intérêt légitime : afficher des pubs non personnalisées qui gardent l’app gratuite, les mesurer et les protéger contre la fraude.</li>\n      </ul>"),
            ("", "9. Durées de conservation",
             "<ul>\n        <li>Données sur ton téléphone : jusqu’à la suppression de l’app, ou jusqu’à ce que tu les modifies dans l’app.</li>\n        <li>Données publicitaires : conservées par Google selon ses propres règles.</li>\n        <li>Services d’Apple : selon les règles d’Apple.</li>\n      </ul>"),
            ("choix", "10. Changer tes choix et supprimer tes données",
             "<ul>\n        <li><strong>Suivi et identifiant publicitaire :</strong> Réglages iOS → Confidentialité et sécurité → Suivi, puis désactive Drive or Pass.</li>\n        <li><strong>Position :</strong> Réglages iOS → Confidentialité et sécurité → Service de localisation → Drive or Pass.</li>\n        <li><strong>Formulaire de consentement (EEE, Royaume-Uni, Suisse) :</strong> écris à <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a> pour modifier ou retirer ton choix.</li>\n        <li><strong>Notifications :</strong> Réglages iOS → Notifications → Drive or Pass.</li>\n        <li><strong>Domicile et proche :</strong> modifie-les ou supprime-les dans l’app, ou supprime l’app pour effacer tout ce qu’elle a stocké.</li>\n      </ul>\n      <p>TecKnologikS n’a ni compte ni base d’utilisateurs : il n’y a rien d’autre à supprimer de notre côté.</p>"),
            ("", "11. Tes droits", "<p>Tu disposes d’un droit d’accès, de rectification, d’effacement, d’opposition, de limitation et de portabilité, ainsi que du droit de retirer ton consentement. Pour les exercer, écris à <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Pour les données détenues par Google ou Apple, tu peux aussi les contacter directement. Tu peux introduire une réclamation auprès de la CNIL : <a href=\"https://www.cnil.fr\">www.cnil.fr</a>.</p>"),
            ("", "12. Enfants", "<p>Drive or Pass n’est pas destinée aux moins de 13 ans. TecKnologikS ne collecte sciemment aucune donnée personnelle d’enfants de moins de 13 ans.</p>"),
            ("", "13. Ce site", "<p>Ce site ne dépose aucun cookie, n’exécute aucun script et ne charge aucune ressource tierce.</p>"),
            ("", "14. Modifications", "<p>Si cette politique change, la date en haut de la page sera mise à jour.</p>"),
        ]),
    "de": dict(
        title="Datenschutzerklärung | Drive or Pass",
        desc="Wie Drive or Pass mit deinen Daten umgeht: alles auf deinem Telefon, ungefährer Standort, Google-AdMob-Werbung, Einwilligung und Tracking.",
        h1="Datenschutzerklärung",
        summary="<strong>Kurz gesagt:</strong> Drive or Pass hat kein Konto und keinen eigenen Server. Deine Messwerte, dein Zuhause und dein Kontakt bleiben auf deinem Telefon. Die App zeigt ein Werbebanner über Google AdMob, das Daten erhebt, um Anzeigen auszuliefern und zu messen, und dich nur mit deiner Erlaubnis über Apps und Websites anderer Unternehmen hinweg verfolgen darf. Deine ungefähre Position wird einmal genutzt, um Land und Region zu wählen, nur an die Ortsabfrage von Apple gesendet und nie gespeichert.",
        sections=[
            ("", "1. Verantwortlicher", "<p>Drive or Pass und diese Website werden von TecKnologikS herausgegeben, Verantwortlicher im Sinne der Datenschutz-Grundverordnung (DSGVO). Kontakt bei Fragen zu deinen Daten: <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>.</p>"),
            ("", "2. Daten, die auf deinem Telefon bleiben",
             "<p>Die gesetzlichen Limits sind in der App enthalten: Für ein Ergebnis kontaktiert sie keinen Server von uns. Die Werte, die du eingibst, und die Ergebnisse werden auf deinem Telefon berechnet und gespeichert. Das gewählte Land und die Region, deine Heimatadresse sowie Name und Telefonnummer deines Kontakts (mit der iOS-Kontaktauswahl gewählt oder von dir eingegeben) werden nur auf deinem Telefon gespeichert. Die App sendet sie weder an TecKnologikS noch an Dritte. Beim Löschen der App werden sie gelöscht.</p>"),
            ("", "3. Standort",
             "<p>Wenn du es erlaubst, nutzt die App deine ungefähre Position (reduzierte Genauigkeit), nur während du die App verwendest, um das Land und die Region zu wählen, deren Limit gilt. Die Position wird nur an die Ortsabfrage von Apple (Reverse-Geocoding) gesendet, um Land oder Region zu finden, und nie gespeichert: Nur der ermittelte Länder- oder Regionscode bleibt erhalten. Wenn du ablehnst, wählst du Land und Region selbst.</p>"),
            ("", "4. Route, Taxis und Anrufe",
             "<p>Unter einem PASS öffnet die App Links zu Apple Karten: Route nach Hause (die gespeicherte Adresse ist Teil des Links) oder Suche nach Taxis in der Nähe. iOS öffnet sie in deiner Standard-Navigations-App oder in Karten. Die App kann außerdem einen Anruf bei deinem Kontakt starten. Diese Apps verarbeiten die Daten dann nach ihren eigenen Regeln.</p>"),
            ("", "5. Mitteilungen",
             "<p>Die Erinnerung „Neuen Test machen“ ist eine lokale Mitteilung, die auf deinem Telefon geplant wird. Sie braucht keinen Server. Du kannst Mitteilungen in den iOS-Einstellungen ausschalten.</p>"),
            ("", "6. Werbung (Google AdMob)",
             "<p>Die App zeigt auf dem Eingabebildschirm ein Werbebanner von Google AdMob. Bevor du das Einwilligungsformular beantwortet hast (wo es gilt), wird keine Anzeige angefordert. Das Google Mobile Ads SDK erhebt folgende Daten:</p>\n      @@ADTABLE@@\n      <p>Mehr dazu: <a href=\"https://policies.google.com/technologies/partner-sites?hl=de\">Wie Google Informationen von Websites oder Apps verwendet, die seine Dienste nutzen</a> und <a href=\"https://policies.google.com/privacy?hl=de\">Datenschutzerklärung von Google</a>.</p>\n      <h3>Deine Einwilligung</h3>\n      <ul>\n        <li><strong>Im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz</strong> wird beim Start ein Einwilligungsformular von Google angezeigt. Du kannst zustimmen, ablehnen oder nach Zwecken wählen. Wenn du ablehnst, können trotzdem Anzeigen erscheinen, aber ohne Personalisierung.</li>\n        <li><strong>Unter iOS</strong> fragt das System danach, ob die App dich über Apps und Websites anderer Unternehmen hinweg verfolgen darf (App Tracking Transparency). Wenn du ablehnst, wird die Werbe-ID nicht weitergegeben.</li>\n      </ul>"),
            ("", "7. Dienstleister", "@@PROVIDERS@@\n      <p>Einige Anbieter sitzen außerhalb der Europäischen Union. Diese Übermittlungen sind durch die Garantien der DSGVO abgedeckt (insbesondere das EU-US Data Privacy Framework oder Standardvertragsklauseln).</p>"),
            ("", "8. Rechtsgrundlagen",
             "<ul>\n        <li>Deine Einwilligung: personalisierte Werbung, Werbe-ID sowie Speichern oder Lesen von Informationen auf deinem Gerät zu Werbezwecken; dein Standort, den du in iOS erlaubst.</li>\n        <li>Unser berechtigtes Interesse: nicht personalisierte Anzeigen, die die App kostenlos halten, sowie deren Messung und Schutz vor Betrug.</li>\n      </ul>"),
            ("", "9. Speicherdauer",
             "<ul>\n        <li>Daten auf deinem Telefon: bis du die App löschst oder sie in der App änderst.</li>\n        <li>Werbedaten: von Google nach eigenen Aufbewahrungsregeln gespeichert.</li>\n        <li>Apple-Dienste: nach den Regeln von Apple.</li>\n      </ul>"),
            ("einstellungen", "10. Deine Entscheidungen ändern und Daten löschen",
             "<ul>\n        <li><strong>Tracking und Werbe-ID:</strong> iOS-Einstellungen → Datenschutz &amp; Sicherheit → Tracking, dann Drive or Pass ausschalten.</li>\n        <li><strong>Standort:</strong> iOS-Einstellungen → Datenschutz &amp; Sicherheit → Ortungsdienste → Drive or Pass.</li>\n        <li><strong>Einwilligungsformular (EWR, Vereinigtes Königreich, Schweiz):</strong> schreibe an <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>, um deine Entscheidung zu ändern oder zu widerrufen.</li>\n        <li><strong>Mitteilungen:</strong> iOS-Einstellungen → Mitteilungen → Drive or Pass.</li>\n        <li><strong>Zuhause und Kontakt:</strong> ändere oder entferne sie in der App oder lösche die App, um alles zu löschen, was sie gespeichert hat.</li>\n      </ul>\n      <p>TecKnologikS hat kein Konto und keine Nutzerdatenbank, auf unserer Seite gibt es also nichts weiter zu löschen.</p>"),
            ("", "11. Deine Rechte", "<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Widerspruch, Einschränkung und Übertragbarkeit deiner Daten sowie auf Widerruf deiner Einwilligung. Schreibe dazu an <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Für Daten bei Google oder Apple kannst du dich auch direkt an diese wenden. Du kannst dich bei deiner Datenschutzbehörde beschweren (in Frankreich bei der CNIL: <a href=\"https://www.cnil.fr\">www.cnil.fr</a>).</p>"),
            ("", "12. Kinder", "<p>Drive or Pass richtet sich nicht an Kinder unter 13 Jahren. TecKnologikS erhebt wissentlich keine personenbezogenen Daten von Kindern unter 13 Jahren.</p>"),
            ("", "13. Diese Website", "<p>Diese Website setzt keine Cookies, führt kein Skript aus und lädt keine Ressourcen von Dritten.</p>"),
            ("", "14. Änderungen", "<p>Wenn sich diese Erklärung ändert, wird das Datum oben auf der Seite aktualisiert.</p>"),
        ]),
    "it": dict(
        title="Informativa sulla privacy | Drive or Pass",
        desc="Come Drive or Pass tratta i tuoi dati: tutto sul telefono, posizione approssimativa, pubblicità Google AdMob, consenso e tracciamento.",
        h1="Informativa sulla privacy",
        summary="<strong>In breve:</strong> Drive or Pass non ha account né un server proprio. I tuoi tassi, la tua casa e il tuo contatto restano sul telefono. L’app mostra un banner pubblicitario tramite Google AdMob, che raccoglie dati per erogare e misurare gli annunci e può seguirti tra app e siti di altre società solo se lo consenti. La tua posizione approssimativa serve una volta per scegliere paese e regione, viene inviata solo alla ricerca di luoghi di Apple e non viene mai memorizzata.",
        sections=[
            ("", "1. Titolare del trattamento", "<p>Drive or Pass e questo sito sono pubblicati da TecKnologikS, titolare del trattamento ai sensi del Regolamento generale sulla protezione dei dati (GDPR). Contatto per qualsiasi domanda sui tuoi dati: <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>.</p>"),
            ("", "2. Dati che restano sul tuo telefono",
             "<p>I limiti legali sono nell’app: per dare un verdetto non contatta alcun nostro server. I tassi che inserisci e i verdetti sono calcolati e conservati sul tuo telefono. Il paese e la regione che scegli, l’indirizzo di casa, il nome e il numero del tuo contatto (scelto con il selettore contatti di iOS o digitato da te) sono memorizzati solo sul tuo telefono. L’app non li invia né a TecKnologikS né a terzi. Eliminare l’app li cancella.</p>"),
            ("", "3. Posizione",
             "<p>Se lo consenti, l’app usa la tua posizione approssimativa (precisione ridotta), solo mentre la usi, per scegliere il paese e la regione il cui limite si applica. La posizione viene inviata solo alla ricerca di luoghi di Apple (geocodifica inversa) per trovare il paese o la regione e non viene mai memorizzata: viene conservato solo il codice del paese o della regione. Se rifiuti, scegli tu paese e regione.</p>"),
            ("", "4. Percorso, taxi e chiamate",
             "<p>Sotto un PASS, l’app apre link di Mappe di Apple: percorso verso casa (l’indirizzo memorizzato fa parte del link) o ricerca di taxi nelle vicinanze. iOS li apre nella tua app di navigazione predefinita o in Mappe. L’app può anche avviare una chiamata al tuo contatto. Queste app trattano poi i dati secondo le proprie regole.</p>"),
            ("", "5. Notifiche",
             "<p>Il promemoria «Rifai un test» è una notifica locale programmata sul tuo telefono. Non usa alcun server. Puoi disattivare le notifiche nelle Impostazioni di iOS.</p>"),
            ("", "6. Pubblicità (Google AdMob)",
             "<p>L’app mostra un banner pubblicitario nella schermata di inserimento, fornito da Google AdMob. Nessun annuncio viene richiesto prima che tu abbia risposto al modulo di consenso, dove si applica. Il Google Mobile Ads SDK raccoglie i dati seguenti:</p>\n      @@ADTABLE@@\n      <p>Per saperne di più: <a href=\"https://policies.google.com/technologies/partner-sites?hl=it\">Come Google usa le informazioni dei siti o delle app che usano i suoi servizi</a> e <a href=\"https://policies.google.com/privacy?hl=it\">l’informativa sulla privacy di Google</a>.</p>\n      <h3>Il tuo consenso</h3>\n      <ul>\n        <li><strong>Nello Spazio economico europeo, nel Regno Unito e in Svizzera</strong> all’avvio viene mostrato un modulo di consenso di Google. Puoi accettare, rifiutare o scegliere per finalità. Se rifiuti, possono comunque comparire annunci, senza personalizzazione.</li>\n        <li><strong>Su iOS</strong> il sistema chiede poi se l’app può seguirti tra app e siti di altre società (App Tracking Transparency). Se rifiuti, l’identificatore pubblicitario non viene condiviso.</li>\n      </ul>"),
            ("", "7. Fornitori", "@@PROVIDERS@@\n      <p>Alcuni fornitori si trovano fuori dall’Unione europea. Questi trasferimenti sono coperti dalle garanzie previste dal GDPR (in particolare il Data Privacy Framework UE-USA o le clausole contrattuali tipo).</p>"),
            ("", "8. Basi giuridiche",
             "<ul>\n        <li>Il tuo consenso: pubblicità personalizzata, identificatore pubblicitario, memorizzazione o lettura di informazioni sul tuo dispositivo a fini pubblicitari; la tua posizione, che autorizzi in iOS.</li>\n        <li>Il nostro legittimo interesse: mostrare annunci non personalizzati che mantengono l’app gratuita, misurarli e proteggerli dalle frodi.</li>\n      </ul>"),
            ("", "9. Per quanto tempo",
             "<ul>\n        <li>Dati sul tuo telefono: finché non elimini l’app o non li modifichi nell’app.</li>\n        <li>Dati pubblicitari: conservati da Google secondo le proprie regole.</li>\n        <li>Servizi Apple: secondo le regole di Apple.</li>\n      </ul>"),
            ("scelte", "10. Cambiare le tue scelte ed eliminare i dati",
             "<ul>\n        <li><strong>Tracciamento e identificatore pubblicitario:</strong> Impostazioni iOS → Privacy e sicurezza → Tracciamento, poi disattiva Drive or Pass.</li>\n        <li><strong>Posizione:</strong> Impostazioni iOS → Privacy e sicurezza → Localizzazione → Drive or Pass.</li>\n        <li><strong>Modulo di consenso (SEE, Regno Unito, Svizzera):</strong> scrivi a <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a> per cambiare o revocare la tua scelta.</li>\n        <li><strong>Notifiche:</strong> Impostazioni iOS → Notifiche → Drive or Pass.</li>\n        <li><strong>Casa e contatto:</strong> modificali o rimuovili nell’app, oppure elimina l’app per cancellare tutto ciò che ha memorizzato.</li>\n      </ul>\n      <p>TecKnologikS non ha account né database di utenti: da parte nostra non c’è altro da eliminare.</p>"),
            ("", "11. I tuoi diritti", "<p>Hai il diritto di accesso, rettifica, cancellazione, opposizione, limitazione e portabilità dei tuoi dati, e il diritto di revocare il consenso. Per esercitarli, scrivi a <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Per i dati detenuti da Google o Apple puoi anche contattarli direttamente. Puoi presentare un reclamo alla tua autorità per la protezione dei dati (in Italia, il Garante per la protezione dei dati personali: <a href=\"https://www.garanteprivacy.it\">www.garanteprivacy.it</a>; in Francia, la CNIL: <a href=\"https://www.cnil.fr\">www.cnil.fr</a>).</p>"),
            ("", "12. Minori", "<p>Drive or Pass non è destinata ai minori di 13 anni. TecKnologikS non raccoglie consapevolmente dati personali di minori di 13 anni.</p>"),
            ("", "13. Questo sito", "<p>Questo sito non imposta cookie, non esegue script e non carica risorse di terzi.</p>"),
            ("", "14. Modifiche", "<p>Se questa informativa cambia, la data in cima alla pagina verrà aggiornata.</p>"),
        ]),
    "es": dict(
        title="Política de privacidad | Drive or Pass",
        desc="Cómo trata Drive or Pass tus datos: todo en tu teléfono, ubicación aproximada, anuncios de Google AdMob, consentimiento y seguimiento.",
        h1="Política de privacidad",
        summary="<strong>En resumen:</strong> Drive or Pass no tiene cuenta ni servidor propio. Tus tasas, tu domicilio y tu contacto se quedan en tu teléfono. La app muestra un banner publicitario a través de Google AdMob, que recoge datos para servir y medir anuncios y solo puede seguirte por apps y sitios web de otras empresas si lo permites. Tu posición aproximada sirve una vez para elegir el país y la región, solo se envía a la búsqueda de lugares de Apple y nunca se guarda.",
        sections=[
            ("", "1. Responsable del tratamiento", "<p>Drive or Pass y este sitio web son publicados por TecKnologikS, responsable del tratamiento según el Reglamento General de Protección de Datos (RGPD). Contacto para cualquier duda sobre tus datos: <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>.</p>"),
            ("", "2. Datos que se quedan en tu teléfono",
             "<p>Los límites legales están dentro de la app: no contacta ningún servidor nuestro para dar un veredicto. Las tasas que introduces y los veredictos se calculan y se guardan en tu teléfono. El país y la región que eliges, tu dirección de domicilio y el nombre y el número de tu contacto (elegido con el selector de contactos de iOS o escrito por ti) se guardan solo en tu teléfono. La app no los envía ni a TecKnologikS ni a terceros. Eliminar la app los borra.</p>"),
            ("", "3. Ubicación",
             "<p>Si lo permites, la app usa tu posición aproximada (precisión reducida), solo mientras la usas, para elegir el país y la región cuyo límite se aplica. La posición se envía únicamente a la búsqueda de lugares de Apple (geocodificación inversa) para encontrar el país o la región, y nunca se guarda: solo se conserva el código del país o de la región. Si lo rechazas, eliges tú el país y la región.</p>"),
            ("", "4. Ruta, taxis y llamadas",
             "<p>Bajo un PASS, la app abre enlaces de Mapas de Apple: ruta a casa (la dirección guardada forma parte del enlace) o búsqueda de taxis cercanos. iOS los abre en tu app de navegación predeterminada o en Mapas. La app también puede iniciar una llamada a tu contacto. Esas apps tratan después los datos según sus propias normas.</p>"),
            ("", "5. Notificaciones",
             "<p>El recordatorio «Repite la prueba» es una notificación local programada en tu teléfono. No usa ningún servidor. Puedes desactivar las notificaciones en los Ajustes de iOS.</p>"),
            ("", "6. Publicidad (Google AdMob)",
             "<p>La app muestra un banner publicitario en la pantalla de entrada, proporcionado por Google AdMob. No se solicita ningún anuncio antes de que hayas respondido al formulario de consentimiento donde se aplica. El SDK Google Mobile Ads recoge los datos siguientes:</p>\n      @@ADTABLE@@\n      <p>Más información: <a href=\"https://policies.google.com/technologies/partner-sites?hl=es\">Cómo usa Google la información de sitios o aplicaciones que utilizan sus servicios</a> y <a href=\"https://policies.google.com/privacy?hl=es\">la política de privacidad de Google</a>.</p>\n      <h3>Tu consentimiento</h3>\n      <ul>\n        <li><strong>En el Espacio Económico Europeo, el Reino Unido y Suiza</strong> se muestra un formulario de consentimiento de Google al iniciar la app. Puedes aceptar, rechazar o elegir por finalidades. Si rechazas, pueden mostrarse anuncios igualmente, sin personalización.</li>\n        <li><strong>En iOS</strong>, el sistema pregunta después si la app puede seguirte por apps y sitios web de otras empresas (App Tracking Transparency). Si rechazas, el identificador publicitario no se comparte.</li>\n      </ul>"),
            ("", "7. Proveedores", "@@PROVIDERS@@\n      <p>Algunos proveedores están fuera de la Unión Europea. Estas transferencias están cubiertas por las garantías del RGPD (en particular el Marco de Privacidad de Datos UE-EE. UU. o las cláusulas contractuales tipo).</p>"),
            ("", "8. Bases jurídicas",
             "<ul>\n        <li>Tu consentimiento: publicidad personalizada, identificador publicitario, y almacenamiento o lectura de información en tu dispositivo con fines publicitarios; tu ubicación, que permites en iOS.</li>\n        <li>Nuestro interés legítimo: mostrar anuncios no personalizados que mantienen la app gratuita, medirlos y protegerlos contra el fraude.</li>\n      </ul>"),
            ("", "9. Cuánto tiempo",
             "<ul>\n        <li>Datos en tu teléfono: hasta que elimines la app o los cambies en la app.</li>\n        <li>Datos publicitarios: conservados por Google según sus propias normas.</li>\n        <li>Servicios de Apple: según las normas de Apple.</li>\n      </ul>"),
            ("opciones", "10. Cambiar tus decisiones y eliminar tus datos",
             "<ul>\n        <li><strong>Seguimiento e identificador publicitario:</strong> Ajustes de iOS → Privacidad y seguridad → Seguimiento, y desactiva Drive or Pass.</li>\n        <li><strong>Ubicación:</strong> Ajustes de iOS → Privacidad y seguridad → Localización → Drive or Pass.</li>\n        <li><strong>Formulario de consentimiento (EEE, Reino Unido, Suiza):</strong> escribe a <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a> para cambiar o retirar tu decisión.</li>\n        <li><strong>Notificaciones:</strong> Ajustes de iOS → Notificaciones → Drive or Pass.</li>\n        <li><strong>Domicilio y contacto:</strong> edítalos o bórralos en la app, o elimina la app para borrar todo lo que guardó.</li>\n      </ul>\n      <p>TecKnologikS no tiene cuenta ni base de datos de usuarios: por nuestra parte no hay nada más que eliminar.</p>"),
            ("", "11. Tus derechos", "<p>Tienes derecho de acceso, rectificación, supresión, oposición, limitación y portabilidad de tus datos, y a retirar tu consentimiento. Para ejercerlos, escribe a <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Para los datos que tienen Google o Apple, también puedes contactarles directamente. Puedes presentar una reclamación ante tu autoridad de protección de datos (en España, la AEPD: <a href=\"https://www.aepd.es\">www.aepd.es</a>; en Francia, la CNIL: <a href=\"https://www.cnil.fr\">www.cnil.fr</a>).</p>"),
            ("", "12. Menores", "<p>Drive or Pass no está dirigida a menores de 13 años. TecKnologikS no recoge a sabiendas datos personales de menores de 13 años.</p>"),
            ("", "13. Este sitio web", "<p>Este sitio web no instala cookies, no ejecuta scripts y no carga recursos de terceros.</p>"),
            ("", "14. Cambios", "<p>Si esta política cambia, se actualizará la fecha en la parte superior de la página.</p>"),
        ]),
}

# Anchor of the "choices" section per language (linked from the support page).
CHOICES_ID = {"en": "choices", "fr": "choix", "de": "einstellungen", "it": "scelte", "es": "opciones"}


def privacy_body(lang):
    p, T = PRIVACY[lang], L[lang]
    parts = []
    for anchor, heading, html in p["sections"]:
        idattr = f' id="{anchor}"' if anchor else ""
        html = html.replace("@@ADTABLE@@", ad_table(lang)).replace("@@PROVIDERS@@", provider_table(lang))
        parts.append(f"      <h2{idattr}>{heading}</h2>\n      {html}")
    return f"""    <main class="doc">
      <h1>{p['h1']}</h1>
      <p class="updated">{T['updated']}</p>
      <p class="summary">{p['summary']}</p>

{chr(10).join(parts)}
    </main>""".replace("@@MAIL@@", MAIL)


# ---------------------------------------------------------------- Support

SUPPORT = {
    "en": dict(
        title="Support | Drive or Pass", desc="Contact and frequently asked questions about Drive or Pass.",
        h1="Support",
        intro="A question, a bug, an idea? Write to <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. If something goes wrong, tell us your iPhone model and iOS version.",
        faq_h="Frequently asked questions",
        faq=[
            ("Which units can I use?", "<p>mg/L, g/L, µg/100 mL, mg/100 mL or % BAC, in breath or blood, as shown by your breathalyzer. The app converts the reading to the unit of the country’s law. If a unit can’t be converted for the country, the app asks you to choose another one.</p>"),
            ("How are the country and region chosen? Why does the app ask for my location?", "<p>If you allow it, the app uses your approximate position, only while you use it, to select the country and region. The position is sent only to Apple’s place-name lookup and is never stored. You can refuse and pick them yourself from the country list, or change them any time.</p>"),
            ("What is the driver type?", "<p>In some places the limit depends on who you are: standard driver, young or novice driver, professional, under 21… The app asks the questions that apply to the country you chose, then shows the matching limit.</p>"),
            ("What does “take a new test around…” mean?", "<p>It is a rough estimate, based on an average elimination rate, of when to take a new breathalyzer test. It is not a time at which you may drive. A reminder notification can be scheduled for that time; if it doesn’t arrive, check iOS Settings → Notifications → Drive or Pass. When in doubt, don’t drive.</p>"),
            ("What are the buttons to get home?", "<p>Under a PASS, the app offers directions home, a search for nearby taxis and a call to someone you chose. Set your home address and contact with “Edit home and contact”. They stay on your phone.</p>"),
            ("Which navigation app opens?", "<p>The links are Apple Maps links that iOS opens in your default navigation app, or in Maps. You can change the default app in the iOS settings.</p>"),
            ("Ads and consent", "<p>The app is free and shows a banner ad. Where the law requires it (European Economic Area, United Kingdom, Switzerland), a consent form is shown first, then iOS asks whether the app may track you. To change your choices, see <a href=\"@@PRIV@@\">“Changing your choices” in the privacy policy</a>.</p>"),
        ],
        notice="Drive or Pass starts from a reading measured by your own breathalyzer. It does not replace a certified breathalyzer or the law: when in doubt, don't drive."),
    "fr": dict(
        title="Support | Drive or Pass", desc="Contact et questions fréquentes sur Drive or Pass.",
        h1="Support",
        intro="Une question, un bug, une idée ? Écris à <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Si quelque chose ne marche pas, indique ton modèle d’iPhone et ta version d’iOS.",
        faq_h="Questions fréquentes",
        faq=[
            ("Quelles unités puis-je utiliser ?", "<p>mg/L, g/L, µg/100 mL, mg/100 mL ou % BAC, en air expiré ou dans le sang, selon ce qu’affiche ton éthylotest. L’app convertit le taux dans l’unité de la loi du pays. Si une unité ne peut pas être convertie pour le pays, l’app te demande d’en choisir une autre.</p>"),
            ("Comment le pays et la région sont-ils choisis ? Pourquoi l’app demande-t-elle ma position ?", "<p>Si tu l’autorises, l’app utilise ta position approximative, seulement pendant que tu l’utilises, pour choisir le pays et la région. La position n’est envoyée qu’à la recherche de lieu d’Apple et n’est jamais stockée. Tu peux refuser et les choisir toi-même dans la liste des pays, ou les changer à tout moment.</p>"),
            ("C’est quoi le type de conducteur ?", "<p>À certains endroits, la limite dépend de qui tu es : conducteur standard, jeune conducteur, professionnel, moins de 21 ans… L’app pose les questions qui concernent le pays choisi, puis affiche la limite correspondante.</p>"),
            ("Que veut dire « Refais un test vers… » ?", "<p>C’est une estimation approximative, fondée sur une vitesse d’élimination moyenne, de l’heure à laquelle refaire un test d’éthylotest. Ce n’est pas une heure à laquelle tu peux conduire. Un rappel peut être programmé à cette heure ; s’il n’arrive pas, vérifie Réglages iOS → Notifications → Drive or Pass. Dans le doute, ne conduis pas.</p>"),
            ("À quoi servent les boutons pour rentrer ?", "<p>Sous un PASS, l’app propose un itinéraire vers chez toi, une recherche de taxis à proximité et l’appel d’un proche que tu as choisi. Renseigne ton domicile et ton proche avec « Modifier domicile et proche ». Ils restent sur ton téléphone.</p>"),
            ("Quelle app de navigation s’ouvre ?", "<p>Ce sont des liens Plans d’Apple que iOS ouvre dans ton app de navigation par défaut, ou dans Plans. Tu peux changer l’app par défaut dans les réglages d’iOS.</p>"),
            ("Pubs et consentement", "<p>L’app est gratuite et affiche une bannière de pub. Là où la loi l’exige (Espace économique européen, Royaume-Uni, Suisse), un formulaire de consentement s’affiche d’abord, puis iOS demande si l’app peut te suivre. Pour changer tes choix, voir <a href=\"@@PRIV@@\">« Changer tes choix » dans la politique de confidentialité</a>.</p>"),
        ],
        notice="Drive or Pass part d’une mesure de ton éthylotest. Il ne remplace ni un éthylotest homologué ni la loi : dans le doute, ne conduis pas."),
    "de": dict(
        title="Support | Drive or Pass", desc="Kontakt und häufige Fragen zu Drive or Pass.",
        h1="Support",
        intro="Eine Frage, ein Fehler, eine Idee? Schreibe an <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Wenn etwas nicht klappt, nenne uns dein iPhone-Modell und deine iOS-Version.",
        faq_h="Häufige Fragen",
        faq=[
            ("Welche Einheiten kann ich verwenden?", "<p>mg/L, g/L, µg/100 mL, mg/100 mL oder % BAC, in Atemluft oder Blut, so wie dein Alkoholtester sie anzeigt. Die App rechnet den Wert in die Einheit des Gesetzes des Landes um. Lässt sich eine Einheit für das Land nicht umrechnen, bittet dich die App, eine andere zu wählen.</p>"),
            ("Wie werden Land und Region gewählt? Warum fragt die App nach meinem Standort?", "<p>Wenn du es erlaubst, nutzt die App deine ungefähre Position, nur während du sie verwendest, um Land und Region zu wählen. Die Position wird nur an die Ortsabfrage von Apple gesendet und nie gespeichert. Du kannst ablehnen und Land und Region selbst aus der Länderliste wählen oder jederzeit ändern.</p>"),
            ("Was ist der Fahrertyp?", "<p>Manchmal hängt das Limit davon ab, wer du bist: Standard-Fahrer, Fahranfänger, Berufsfahrer, unter 21… Die App stellt die Fragen, die für das gewählte Land gelten, und zeigt dann das passende Limit.</p>"),
            ("Was bedeutet „Neuen Test machen gegen …“?", "<p>Das ist eine grobe Schätzung auf Basis einer durchschnittlichen Abbaurate, wann du einen neuen Alkoholtest machen kannst. Es ist keine Uhrzeit, zu der du fahren darfst. Für diese Zeit kann eine Erinnerung geplant werden; kommt sie nicht an, prüfe iOS-Einstellungen → Mitteilungen → Drive or Pass. Im Zweifel fahr nicht.</p>"),
            ("Wofür sind die Schaltflächen zum Heimkommen?", "<p>Unter einem PASS bietet die App eine Route nach Hause, eine Suche nach Taxis in der Nähe und einen Anruf bei einer von dir gewählten Person. Lege dein Zuhause und deinen Kontakt über „Zuhause und Kontakt bearbeiten“ fest. Sie bleiben auf deinem Telefon.</p>"),
            ("Welche Navigations-App öffnet sich?", "<p>Es sind Links zu Apple Karten, die iOS in deiner Standard-Navigations-App oder in Karten öffnet. Die Standard-App kannst du in den iOS-Einstellungen ändern.</p>"),
            ("Werbung und Einwilligung", "<p>Die App ist kostenlos und zeigt ein Werbebanner. Wo das Gesetz es verlangt (Europäischer Wirtschaftsraum, Vereinigtes Königreich, Schweiz), erscheint zuerst ein Einwilligungsformular, danach fragt iOS, ob die App dich verfolgen darf. Zum Ändern deiner Entscheidungen siehe <a href=\"@@PRIV@@\">„Deine Entscheidungen ändern“ in der Datenschutzerklärung</a>.</p>"),
        ],
        notice="Drive or Pass geht von deiner eigenen Messung aus. Es ersetzt weder einen zugelassenen Alkoholtester noch das Gesetz: Im Zweifel fahr nicht."),
    "it": dict(
        title="Supporto | Drive or Pass", desc="Contatto e domande frequenti su Drive or Pass.",
        h1="Supporto",
        intro="Una domanda, un bug, un’idea? Scrivi a <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Se qualcosa non va, indica il modello del tuo iPhone e la versione di iOS.",
        faq_h="Domande frequenti",
        faq=[
            ("Quali unità posso usare?", "<p>mg/L, g/L, µg/100 mL, mg/100 mL o % BAC, nell’aria espirata o nel sangue, come mostrato dal tuo etilometro. L’app converte il tasso nell’unità della legge del paese. Se un’unità non può essere convertita per il paese, l’app ti chiede di sceglierne un’altra.</p>"),
            ("Come vengono scelti paese e regione? Perché l’app chiede la mia posizione?", "<p>Se lo consenti, l’app usa la tua posizione approssimativa, solo mentre la usi, per scegliere paese e regione. La posizione viene inviata solo alla ricerca di luoghi di Apple e non viene mai memorizzata. Puoi rifiutare e sceglierli tu dall’elenco dei paesi, o cambiarli in qualsiasi momento.</p>"),
            ("Che cos’è il tipo di conducente?", "<p>In alcuni luoghi il limite dipende da chi sei: conducente standard, neopatentato, professionale, under 21… L’app pone le domande che riguardano il paese scelto e poi mostra il limite corrispondente.</p>"),
            ("Che cosa significa «Rifai un test verso…»?", "<p>È una stima approssimativa, basata su una velocità di eliminazione media, dell’ora in cui rifare un test con l’etilometro. Non è un’ora in cui puoi guidare. Per quell’ora si può programmare un promemoria; se non arriva, controlla Impostazioni iOS → Notifiche → Drive or Pass. Nel dubbio, non guidare.</p>"),
            ("A cosa servono i pulsanti per tornare a casa?", "<p>Sotto un PASS, l’app propone un percorso verso casa, una ricerca di taxi nelle vicinanze e la chiamata a una persona che hai scelto. Imposta casa e contatto con «Modifica casa e contatto». Restano sul tuo telefono.</p>"),
            ("Quale app di navigazione si apre?", "<p>Sono link di Mappe di Apple che iOS apre nella tua app di navigazione predefinita o in Mappe. Puoi cambiare l’app predefinita nelle impostazioni di iOS.</p>"),
            ("Pubblicità e consenso", "<p>L’app è gratuita e mostra un banner pubblicitario. Dove la legge lo richiede (Spazio economico europeo, Regno Unito, Svizzera) viene mostrato prima un modulo di consenso, poi iOS chiede se l’app può seguirti. Per cambiare le tue scelte, vedi <a href=\"@@PRIV@@\">«Cambiare le tue scelte» nell’informativa sulla privacy</a>.</p>"),
        ],
        notice="Drive or Pass parte dalla misura del tuo etilometro. Non sostituisce un etilometro omologato né la legge: nel dubbio, non guidare."),
    "es": dict(
        title="Soporte | Drive or Pass", desc="Contacto y preguntas frecuentes sobre Drive or Pass.",
        h1="Soporte",
        intro="¿Una duda, un fallo, una idea? Escribe a <a href=\"mailto:@@MAIL@@\">@@MAIL@@</a>. Si algo falla, indica el modelo de tu iPhone y tu versión de iOS.",
        faq_h="Preguntas frecuentes",
        faq=[
            ("¿Qué unidades puedo usar?", "<p>mg/L, g/L, µg/100 mL, mg/100 mL o % BAC, en aire espirado o en sangre, según lo que muestre tu alcoholímetro. La app convierte la tasa a la unidad de la ley del país. Si una unidad no se puede convertir para el país, la app te pide que elijas otra.</p>"),
            ("¿Cómo se eligen el país y la región? ¿Por qué pide la app mi ubicación?", "<p>Si lo permites, la app usa tu posición aproximada, solo mientras la usas, para elegir el país y la región. La posición solo se envía a la búsqueda de lugares de Apple y nunca se guarda. Puedes rechazarlo y elegirlos tú en la lista de países, o cambiarlos cuando quieras.</p>"),
            ("¿Qué es el tipo de conductor?", "<p>En algunos lugares el límite depende de quién eres: conductor estándar, novel, profesional, menor de 21… La app hace las preguntas que corresponden al país elegido y muestra el límite que corresponde.</p>"),
            ("¿Qué significa «Repite la prueba hacia las…»?", "<p>Es una estimación aproximada, basada en una velocidad de eliminación media, de la hora a la que repetir la prueba con el alcoholímetro. No es una hora a la que puedas conducir. Se puede programar un recordatorio a esa hora; si no llega, revisa Ajustes de iOS → Notificaciones → Drive or Pass. Ante la duda, no conduzcas.</p>"),
            ("¿Para qué sirven los botones para volver a casa?", "<p>Bajo un PASS, la app ofrece una ruta a casa, una búsqueda de taxis cercanos y una llamada a alguien que hayas elegido. Indica tu domicilio y tu contacto con «Editar domicilio y contacto». Se quedan en tu teléfono.</p>"),
            ("¿Qué app de navegación se abre?", "<p>Son enlaces de Mapas de Apple que iOS abre en tu app de navegación predeterminada o en Mapas. Puedes cambiar la app predeterminada en los ajustes de iOS.</p>"),
            ("Anuncios y consentimiento", "<p>La app es gratuita y muestra un banner publicitario. Donde la ley lo exige (Espacio Económico Europeo, Reino Unido, Suiza) se muestra primero un formulario de consentimiento y después iOS pregunta si la app puede seguirte. Para cambiar tus decisiones, consulta <a href=\"@@PRIV@@\">«Cambiar tus decisiones» en la política de privacidad</a>.</p>"),
        ],
        notice="Drive or Pass parte de la medición de tu alcoholímetro. No sustituye a un alcoholímetro homologado ni a la ley: ante la duda, no conduzcas."),
}


def support_body(lang):
    s = SUPPORT[lang]
    priv = href(lang, lang, "privacy") + "#" + CHOICES_ID[lang]
    faq = "\n".join(f"      <h3>{q}</h3>\n      {a}" for q, a in s["faq"])
    return f"""    <main class="doc">
      <h1>{s['h1']}</h1>
      <p>{s['intro']}</p>

      <h2>{s['faq_h']}</h2>
{faq}

      <div class="warning"><p>{s['notice']}</p></div>
    </main>""".replace("@@MAIL@@", MAIL).replace("@@PRIV@@", priv)


# ---------------------------------------------------------------- Legal notice

LEGAL = {
    "en": dict(title="Legal notice | Drive or Pass", desc="Publisher and hosting of the Drive or Pass website.", h1="Legal notice",
               pub="Publisher", contact="Contact", director="Publication director: TecKnologikS",
               host="Website hosting", hosting="GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States — github.com.",
               ip="Intellectual property", ip_t="The texts, visuals and code of Drive or Pass are the property of the publisher. App Store and Apple Maps are trademarks of Apple Inc.; Google AdMob is a trademark of Google LLC.",
               data="Personal data", data_t="See the <a href=\"@@PRIV@@\">privacy policy</a>. This website sets no cookies."),
    "fr": dict(title="Mentions légales | Drive or Pass", desc="Éditeur et hébergeur du site de Drive or Pass.", h1="Mentions légales",
               pub="Éditeur", contact="Contact", director="Directeur de la publication : TecKnologikS",
               host="Hébergement", hosting="GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — github.com.",
               ip="Propriété intellectuelle", ip_t="Les textes, visuels et le code de Drive or Pass sont la propriété de l’éditeur. App Store et Plans sont des marques d’Apple Inc. ; Google AdMob est une marque de Google LLC.",
               data="Données personnelles", data_t="Voir la <a href=\"@@PRIV@@\">politique de confidentialité</a>. Ce site ne dépose aucun cookie."),
    "de": dict(title="Impressum | Drive or Pass", desc="Herausgeber und Hosting der Drive-or-Pass-Website.", h1="Impressum",
               pub="Herausgeber", contact="Kontakt", director="Verantwortlich für den Inhalt: TecKnologikS",
               host="Hosting", hosting="GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA — github.com.",
               ip="Geistiges Eigentum", ip_t="Die Texte, Bilder und der Code von Drive or Pass sind Eigentum des Herausgebers. App Store und Karten sind Marken von Apple Inc.; Google AdMob ist eine Marke von Google LLC.",
               data="Personenbezogene Daten", data_t="Siehe die <a href=\"@@PRIV@@\">Datenschutzerklärung</a>. Diese Website setzt keine Cookies."),
    "it": dict(title="Note legali | Drive or Pass", desc="Editore e hosting del sito di Drive or Pass.", h1="Note legali",
               pub="Editore", contact="Contatto", director="Direttore della pubblicazione: TecKnologikS",
               host="Hosting", hosting="GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Stati Uniti — github.com.",
               ip="Proprietà intellettuale", ip_t="I testi, le immagini e il codice di Drive or Pass sono di proprietà dell’editore. App Store e Mappe sono marchi di Apple Inc.; Google AdMob è un marchio di Google LLC.",
               data="Dati personali", data_t="Vedi l’<a href=\"@@PRIV@@\">informativa sulla privacy</a>. Questo sito non imposta cookie."),
    "es": dict(title="Aviso legal | Drive or Pass", desc="Editor y alojamiento del sitio web de Drive or Pass.", h1="Aviso legal",
               pub="Editor", contact="Contacto", director="Director de la publicación: TecKnologikS",
               host="Alojamiento", hosting="GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos — github.com.",
               ip="Propiedad intelectual", ip_t="Los textos, imágenes y el código de Drive or Pass son propiedad del editor. App Store y Mapas son marcas de Apple Inc.; Google AdMob es una marca de Google LLC.",
               data="Datos personales", data_t="Consulta la <a href=\"@@PRIV@@\">política de privacidad</a>. Este sitio web no instala cookies."),
}


def legal_body(lang):
    g = LEGAL[lang]
    return f"""    <main class="doc">
      <h1>{g['h1']}</h1>
      <h2>{g['pub']}</h2>
      <p>TecKnologikS<br>{g['contact']}: <a href="mailto:@@MAIL@@">@@MAIL@@</a></p>
      <p>{g['director']}</p>
      <h2>{g['host']}</h2>
      <p>{g['hosting']}</p>
      <h2>{g['ip']}</h2>
      <p>{g['ip_t']}</p>
      <h2>{g['data']}</h2>
      <p>{g['data_t']}</p>
    </main>""".replace("@@MAIL@@", MAIL).replace("@@PRIV@@", href(lang, lang, "privacy"))


# ---------------------------------------------------------------- Build

for lang in LANGS:
    (OUT / lang).mkdir(exist_ok=True) if lang != "en" else None
    items = {
        "home": (HOME[lang]["title"], HOME[lang]["desc"], home_body(lang)),
        "privacy": (PRIVACY[lang]["title"], PRIVACY[lang]["desc"], privacy_body(lang)),
        "support": (SUPPORT[lang]["title"], SUPPORT[lang]["desc"], support_body(lang)),
        "legal": (LEGAL[lang]["title"], LEGAL[lang]["desc"], legal_body(lang)),
    }
    for page, (title, desc, body) in items.items():
        path = page_path(lang, page)
        path.write_text(render(lang, page, title, desc, body), encoding="utf-8")
        print("wrote", path.relative_to(OUT))
