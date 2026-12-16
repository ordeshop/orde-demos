# -*- coding: utf-8 -*-
"""Baut den Entwurf für LONGevity Fitness (Trainingsstudio, Fort Wayne, Indiana).

Aufruf (im Repo-Ordner):
    python3 entwuerfe/longevity-fitness/build.py

Schreibt die Seiten nach demos/entwuerfe/longevity-fitness/ und kopiert site.css,
site.js und favicon.svg aus entwuerfe/longevity-fitness/quelle/ dorthin.
Bilder: bilder.py (einmalig).

Alles, was auf mehreren Seiten vorkommt (Adresse, Telefon, Mail, Zeiten,
Buchung), steht nur hier oben in BETRIEB und ZEITEN.
"""
import html
import json
import os
import re
import shutil

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HIER, "..", ".."))
ZIEL = os.path.join(REPO, "demos", "entwuerfe", "longevity-fitness")
BILDORDNER = os.path.join(ZIEL, "assets", "img")

e = html.escape

# ---------------------------------------------------------------------------
# Stammdaten: nur hier pflegen. Quellen: README.md, Fakten-Freigabeliste.
# ---------------------------------------------------------------------------
BETRIEB = {
    "name": "LONGevity Fitness",
    "strasse": "7127 West Jefferson Blvd",
    "ort": "Fort Wayne, IN 46804",
    "telefon": "260-739-7270",
    "telefon_link": "tel:+12607397270",
    "erin": "260-243-0739",
    "erin_tel": "tel:+12602430739",
    "erin_sms": "sms:+12602430739",
    "mail": "info@longevity-fitness.com",
    "buchen": "https://app.arketa.co/iframe/longevityfitness1/schedule",
    "route": "https://www.google.com/maps/search/?api=1&query=LONGevity+Fitness%2C+7127+West+Jefferson+Blvd%2C+Fort+Wayne%2C+IN+46804",
    "facebook": "https://www.facebook.com/LONGevityfit",
    "instagram": "https://instagram.com/longevityfitness",
}

# Öffnungszeiten (alte Seite, Fuß jeder Seite). Minuten ab Mitternacht; None = nur nach Termin.
# Reihenfolge Mo..So wie in JavaScript getDay() umgerechnet (0 = Montag).
ZEITEN = [
    ("Monday", 360, 1200), ("Tuesday", 360, 1200), ("Wednesday", 360, 1200), ("Thursday", 360, 1200),
    ("Friday", 360, 1080), ("Saturday", 360, 780), ("Sunday", None, None),
]
ZEITZONE = "America/Indiana/Indianapolis"  # Fort Wayne: Eastern Time

SEITEN = [  # Datei, Menütext
    ("index", "Home"),
    ("training", "Training"),
    ("coaches", "Coaches"),
    ("schedule", "Schedule"),
    ("contact", "Contact"),
]

TRAINER = [  # Bild, Name, Rolle, Angaben (alte Seite /studio, wörtlich)
    ("erin", "Erin Long", "Owner",
     "NSCA-CPT, B.A., Corrective Exercise Specialist, Barre Certified, Real Ryder Certified, "
     "Precision Nutrition Level 1, Golf Fitness Specialist, Pre &amp; Post Natal Certified"),
    ("elisabeth", "Elisabeth Anderson", "Trainer",
     "NASM CPT. Also certified in BOSU, TRX, Barre Above, Fitness Nutrition, Senior Fitness, Integrated "
     "Balance Training, Golf Fitness, Corrective Exercise, Flexibility and Stretching, and Real Ryder."),
    ("rosie", "Rosie Schwartz", "Trainer", "NASM-CPT"),
    ("aly", "Aly Parr", "Trainer", "NASM-CPT"),
    ("janna", "Janna Ross", "Trainer",
     "BS Health Sciences specializing in Healthy Lifestyles Coaching, AS Exercise Science, NASM-CPT, CES, "
     "PN L1 Nutrition Coach, L2 Health Coach"),
    ("jan", "Jan Evrard", "Yoga",
     "200 hr RYT. Specializes in slow flow vinyasa yoga, restorative, chair and Yoga 12 Step Recovery."),
    ("corey", "Corey Jackson", "Trainer",
     "ACE Certified Personal Trainer, Nutritional Specialist, Behavior Specialist, Orthopedic Specialist"),
]

KURSE = [  # Name, Zeile von der alten Seite /classes
    ("Strength", "Strength training that’s never dull."),
    ("Barre", "Take us to the Barre!"),
    ("Stations", "Station strength work!"),
    ("Mobility", "Get the results you want."),
    ("Cardio", "Your adrenaline will be pumping."),
    ("Yoga", "Move and relax!"),
]

# Preise: Zuordnung auf der alten Seite nicht eindeutig (siehe README) → gelb
FRAGE_PREIS_SEMI = "$30–$40 per hour: is this the semi-private rate?"
FRAGE_PREIS_GRUPPE = "Unlimited memberships starting at $159 per month: is this for small group classes?"
FRAGE_ZEHN = "“Book now and get 10%”: 10% off what, and for whom?"
FRAGE_MONAT = "“First month only $100”: which program does this cover?"


# ---------------------------------------------------------------------------
# Bausteine
# ---------------------------------------------------------------------------
def todo(text, tag="span"):
    return '<%s class="todo">%s</%s>' % (tag, text, tag)


def breiten(name):
    b = []
    for f in os.listdir(BILDORDNER):
        m = re.match(r"^%s-(\d+)\.webp$" % re.escape(name), f)
        if m:
            b.append(int(m.group(1)))
    if not b:
        raise SystemExit("Bild fehlt: %s (erst bilder.py laufen lassen)" % name)
    return sorted(b)


def webp_masse(pfad):
    with open(pfad, "rb") as f:
        kopf = f.read(40)
    art = kopf[12:16]
    if art == b"VP8 ":
        w = int.from_bytes(kopf[26:28], "little") & 0x3FFF
        h = int.from_bytes(kopf[28:30], "little") & 0x3FFF
    elif art == b"VP8L":
        bits = int.from_bytes(kopf[21:25], "little")
        w = (bits & 0x3FFF) + 1
        h = ((bits >> 14) & 0x3FFF) + 1
    elif art == b"VP8X":
        w = int.from_bytes(kopf[24:27], "little") + 1
        h = int.from_bytes(kopf[27:30], "little") + 1
    else:
        raise SystemExit("Unbekanntes WebP: %s" % pfad)
    return w, h


def bild(name, alt, sizes="100vw", vorrang=False, laden="lazy"):
    b = breiten(name)
    srcset = ", ".join("assets/img/%s-%d.webp %dw" % (name, w, w) for w in b)
    w, h = webp_masse(os.path.join(BILDORDNER, "%s-%d.webp" % (name, b[0])))
    zusatz = ' fetchpriority="high"' if vorrang else ' loading="%s" decoding="async"' % laden
    return ('<img src="assets/img/%s-%d.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s>'
            % (name, b[-1] if vorrang else b[0], srcset, sizes, w, h, e(alt), zusatz))


def knopf(href, text, art="voll", extern=False):
    ziel = ' rel="noopener"' if extern else ""
    return '<a class="knopf knopf-%s" href="%s"%s>%s</a>' % (art, e(href), ziel, text)


def uhr(minuten):
    h, m = divmod(minuten, 60)
    ampm = "am" if h < 12 else "pm"
    h = h % 12 or 12
    return "%d%s %s" % (h, (":%02d" % m) if m else "", ampm)


def zeiten_liste(klasse="zeiten"):
    zeilen = []
    for tag, auf, zu in ZEITEN:
        wert = "By appointment" if auf is None else "%s – %s" % (uhr(auf), uhr(zu))
        zeilen.append('<div><dt>%s</dt><dd>%s</dd></div>' % (tag, wert))
    return '<dl class="%s">%s</dl>' % (klasse, "".join(zeilen))


def kopf(aktiv):
    punkte = []
    for datei, text in SEITEN:
        cur = ' aria-current="page"' if datei == aktiv else ""
        punkte.append('<li><a href="%s.html"%s>%s</a></li>' % (datei, cur, e(text)))
    return (
        '<header class="kopf">'
        '<div class="kopf-innen">'
        '<a class="marke" href="index.html" aria-label="LONGevity Fitness, home">'
        '<img src="assets/img/logo-600.webp" width="600" height="149" alt="LONGevity Fitness"></a>'
        '<nav class="navigation" aria-label="Main"><ul id="menu">%s</ul></nav>'
        '<a class="knopf knopf-voll knopf-klein kopf-buchen" href="%s" rel="noopener">Book a free class</a>'
        '<button class="menue-knopf" type="button" aria-expanded="false" aria-controls="menu">'
        '<span>Menu</span>'
        '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24"><path class="strich-a" d="M3 8h18"/><path class="strich-b" d="M3 16h18"/></svg>'
        '</button>'
        '</div>'
        '</header>' % ("".join(punkte), e(BETRIEB["buchen"]))
    )


def fuss():
    b = BETRIEB
    return (
        '<footer class="fuss">'
        '<div class="fuss-innen">'
        '<div class="fuss-satz">'
        '<p>When you take care of your body, you set your soul free.</p>'
        '</div>'
        '<div>'
        '<h2>Studio</h2>'
        '<p>%s<br>%s</p>'
        '<p><a href="%s" rel="noopener">Get directions</a></p>'
        '</div>'
        '<div>'
        '<h2>Hours</h2>%s'
        '</div>'
        '<div>'
        '<h2>Contact</h2>'
        '<p><a href="%s">%s</a><br>'
        '<a href="mailto:%s">%s</a></p>'
        '<ul class="fuss-liste">'
        '<li><a href="%s" rel="noopener">Facebook</a></li>'
        '<li><a href="%s" rel="noopener">Instagram</a></li>'
        '<li><a href="legal.html">Privacy &amp; terms</a></li>'
        '</ul>'
        '</div>'
        '</div>'
        '<p class="fuss-zeile"><span>&copy; LONGevity Fitness</span>'
        '<span>Design draft by ORDÉ</span></p>'
        '</footer>'
        % (e(b["strasse"]), e(b["ort"]), e(b["route"]), zeiten_liste("zeiten zeiten-fuss"),
           e(b["telefon_link"]), e(b["telefon"]), e(b["mail"]), e(b["mail"]),
           e(b["facebook"]), e(b["instagram"]))
    )


def leiste():
    return (
        '<nav class="leiste" aria-label="Quick actions">'
        '<a href="%s" rel="noopener" class="leiste-haupt">Book a free class</a>'
        '<a href="%s">Call</a>'
        '</nav>' % (e(BETRIEB["buchen"]), e(BETRIEB["telefon_link"]))
    )


def seite(datei, titel, beschreibung, inhalt):
    zeiten_json = json.dumps([[a, z] for _, a, z in ZEITEN])
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>%s</title>\n'
        '<meta name="description" content="%s">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<meta name="theme-color" content="#201F1F">\n'
        '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
        '<link rel="preload" href="assets/fonts/darker-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
        '<link rel="stylesheet" href="assets/site.css">\n'
        '<script src="assets/site.js" defer></script>\n'
        '</head>\n<body class="seite-%s" data-zeiten=\'%s\' data-zone="%s">\n'
        '<a class="sprung" href="#inhalt">Skip to content</a>\n'
        '<div class="entwurf" role="note"><p><strong>Design draft</strong> for LONGevity Fitness by ORDÉ, '
        'not the live website. <span class="gelb-muster">Yellow notes</span> mark details we still need to confirm.</p></div>\n'
        '%s\n<main id="inhalt">\n%s\n</main>\n%s\n%s\n</body>\n</html>\n'
        % (e(titel), e(beschreibung), datei, zeiten_json, ZEITZONE, kopf(datei), inhalt, fuss(), leiste())
    )


def jetzt_offen():
    """Platz für die Live-Anzeige; ohne JavaScript steht die Woche da."""
    return ('<p class="jetzt" data-jetzt aria-live="polite">'
            'Mon – Thu 6 am – 8 pm · Fri 6 am – 6 pm · Sat 6 am – 1 pm</p>')


def wand(anzahl=None, gross=False):
    """Die Trainer-Wand: alle Porträts vor derselben Ziegelwand, Name auf dem blauen Band."""
    karten = []
    for name, voll, rolle, _ in TRAINER[:anzahl]:
        karten.append(
            '<li class="wand-karte">'
            '<figure>%s<figcaption><span class="wand-name">%s</span>'
            '<span class="wand-rolle">%s</span></figcaption></figure>'
            '</li>' % (bild(name, "%s, %s at LONGevity Fitness, in front of the studio" % (voll, rolle.lower()),
                            "(min-width: 1100px) 14vw, (min-width: 700px) 30vw, 46vw"),
                       e(voll), e(rolle))
        )
    return '<ul class="wand%s">%s</ul>' % (" wand-gross" if gross else "", "".join(karten))


# ---------------------------------------------------------------------------
# Seiten
# ---------------------------------------------------------------------------
def startseite():
    b = BETRIEB
    inhalt = (
        '<section class="start">'
        '<div class="start-text">'
        '<p class="start-ort">Personal &amp; small group training · West Jefferson Blvd, Fort Wayne</p>'
        '<h1>Your first class is <span class="band">always free.</span></h1>'
        '<p class="start-satz">One-on-one sessions, semi-private training for 2 to 5 people and small group classes, '
        'from strength and HIIT to barre and yoga. Come try any program and meet the coaches. '
        'There are just 15 spots per class.</p>'
        '<div class="knoepfe">%s%s</div>'
        '%s'
        '</div>'
        '<figure class="start-bild">%s</figure>'
        '</section>'
        % (knopf(b["buchen"], "Book your free class", "voll", True),
           knopf(b["telefon_link"], "Call " + b["telefon"], "linie"),
           jetzt_offen(),
           bild("team", "The LONGevity Fitness coaches with their hands stacked together inside the studio",
                "(min-width: 900px) 55vw, 100vw", vorrang=True))
    )

    inhalt += (
        '<section class="abschnitt wege" aria-labelledby="wege-titel">'
        '<div class="innen">'
        '<h2 id="wege-titel">Three ways to train</h2>'
        '<p class="einleitung">Every program is coached and adapted to you, whether you are a beginner or an athlete. '
        'Sessions run 25 to 55 minutes.</p>'
        '<div class="wege-liste">'
        '<a class="weg" href="training.html#one-on-one"><h3>One-on-one</h3>'
        '<p>A workout plan built around your goals, with a coach’s full attention.</p>'
        '<p class="weg-preis">$40 – $75 per session</p></a>'
        '<a class="weg" href="training.html#semi-private"><h3>Semi-private</h3>'
        '<p>Your own plan, trained alongside 2 to 5 others.</p>'
        '<p class="weg-preis">%s</p></a>'
        '<a class="weg" href="training.html#small-group"><h3>Small group classes</h3>'
        '<p>Strength, HIIT, cardio &amp; abs, mobility, barre, yoga and more.</p>'
        '<p class="weg-preis">%s</p></a>'
        '</div>'
        '</div>'
        '</section>' % (todo(FRAGE_PREIS_SEMI), todo(FRAGE_PREIS_GRUPPE))
    )

    inhalt += (
        '<section class="abschnitt trainer-start" aria-labelledby="trainer-titel">'
        '<div class="innen">'
        '<div class="kopfzeile">'
        '<h2 id="trainer-titel">Seven coaches, one studio</h2>'
        '<a class="textlink" href="coaches.html">Meet the coaches</a>'
        '</div>'
        '%s'
        '</div>'
        '</section>' % wand()
    )

    inhalt += (
        '<section class="abschnitt angebot" aria-labelledby="angebot-titel">'
        '<div class="innen angebot-raster">'
        '<div>'
        '<h2 id="angebot-titel">Start this month</h2>'
        '<p>Your first class is free, in any program. Come in, find the right fit and see how the studio feels.</p>'
        '<ul class="haken">'
        '<li>First month only $100 %s</li>'
        '<li>Book now and get 10%% %s</li>'
        '</ul>'
        '</div>'
        '<div class="angebot-aktion">'
        '%s'
        '<p class="leise">Questions first? Call or text Erin at <a href="%s">%s</a>.</p>'
        '</div>'
        '</div>'
        '</section>'
        % (todo(FRAGE_MONAT), todo(FRAGE_ZEHN),
           knopf(b["buchen"], "Book your free class", "voll", True), e(b["erin_sms"]), e(b["erin"]))
    )

    inhalt += (
        '<section class="abschnitt besuch" aria-labelledby="besuch-titel">'
        '<div class="innen besuch-raster">'
        '<div>'
        '<h2 id="besuch-titel">Find the studio</h2>'
        '<p class="adresse">%s<br>%s</p>'
        '<div class="knoepfe">%s%s</div>'
        '</div>'
        '<div><h3>Studio hours</h3>%s</div>'
        '</div>'
        '</section>'
        % (e(b["strasse"]), e(b["ort"]), knopf(b["route"], "Get directions", "linie", True),
           knopf(b["telefon_link"], "Call the studio", "linie"), zeiten_liste())
    )
    return seite("index", "LONGevity Fitness · Personal & Small Group Training in Fort Wayne, IN",
                 "Personal training, semi-private training and small group classes on West Jefferson Blvd, "
                 "Fort Wayne. Your first class is always free.", inhalt)


def training():
    b = BETRIEB
    kurse = "".join('<li><h3>%s</h3><p>%s</p></li>' % (e(n), e(t)) for n, t in KURSE)
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>Choose your program</h1>'
        '<p class="einleitung">One-on-one training for a fully personalized approach, semi-private training with '
        'your own plan in a group of 2 to 5, or small group classes. Each program comes with professional '
        'guidance in a motivating, inclusive environment.</p>'
        '</div>'
        '</section>'
        '<section class="abschnitt programm" id="one-on-one" aria-labelledby="p1">'
        '<div class="innen programm-raster">'
        '<div><h2 id="p1">One-on-one personal training</h2>'
        '<p>Your coach builds a workout plan around your goals: strength, endurance or overall well-being. '
        'Focused attention, professional guidance and motivation every step of the way.</p></div>'
        '<dl class="fakten">'
        '<div><dt>First session</dt><dd>Free success session</dd></div>'
        '<div><dt>Length</dt><dd>25 – 55 minutes</dd></div>'
        '<div><dt>Level</dt><dd>Beginner to athlete</dd></div>'
        '<div><dt>Price</dt><dd>$40 – $75 per session</dd></div>'
        '</dl>'
        '</div>'
        '</section>'
        '<section class="abschnitt programm" id="semi-private" aria-labelledby="p2">'
        '<div class="innen programm-raster">'
        '<div><h2 id="p2">Semi-private training</h2>'
        '<p>The best of both: a plan tailored to you, trained alongside 2 to 5 others. Your coach guides each '
        'person on their own path to strength, mobility and overall health.</p></div>'
        '<dl class="fakten">'
        '<div><dt>First session</dt><dd>Free success session</dd></div>'
        '<div><dt>Group size</dt><dd>2 – 5 people</dd></div>'
        '<div><dt>Length</dt><dd>25 – 55 minutes</dd></div>'
        '<div><dt>Price</dt><dd>%s</dd></div>'
        '</dl>'
        '</div>'
        '</section>'
        '<section class="abschnitt programm" id="small-group" aria-labelledby="p3">'
        '<div class="innen programm-raster">'
        '<div><h2 id="p3">Small group classes</h2>'
        '<p>Each class is adapted to individual needs, so you work toward your own goals in an energetic group '
        'setting. Just 15 spots per class, so book ahead.</p></div>'
        '<dl class="fakten">'
        '<div><dt>Spots</dt><dd>15 per class</dd></div>'
        '<div><dt>Level</dt><dd>Beginner to advanced</dd></div>'
        '<div><dt>Price</dt><dd>%s</dd></div>'
        '</dl>'
        '</div>'
        '<div class="innen"><ul class="kurse">%s</ul>'
        '<div class="knoepfe">%s%s</div></div>'
        '</section>'
        '<section class="abschnitt bald" aria-labelledby="bald-titel">'
        '<div class="innen">'
        '<h2 id="bald-titel">Online training &amp; nutrition coaching</h2>'
        '<p>Coming soon.</p>'
        '</div>'
        '</section>'
        % (todo(FRAGE_PREIS_SEMI), todo(FRAGE_PREIS_GRUPPE), kurse,
           knopf(b["buchen"], "See the class schedule", "voll", True),
           knopf("schedule.html", "How booking works", "linie"))
    )
    return seite("training", "Training programs · LONGevity Fitness, Fort Wayne",
                 "One-on-one personal training, semi-private training for 2 to 5 people and small group classes "
                 "(strength, barre, stations, mobility, cardio, yoga) at LONGevity Fitness in Fort Wayne.", inhalt)


def coaches():
    karten = []
    for name, voll, rolle, angaben in TRAINER:
        karten.append(
            '<li class="coach">'
            '<figure>%s</figure>'
            '<div><h2>%s</h2><p class="coach-rolle">%s</p><p class="coach-angaben">%s</p></div>'
            '</li>' % (bild(name, "%s in front of the LONGevity Fitness studio" % voll,
                            "(min-width: 900px) 22vw, 40vw"), e(voll), e(rolle), angaben)
        )
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>Meet the coaches</h1>'
        '<p class="einleitung">Passionate professionals with diverse backgrounds, in personal training and in '
        'group classes. Each coach tailors workouts to your needs and keeps the studio supportive and motivating.</p>'
        '</div>'
        '</section>'
        '<section class="abschnitt">'
        '<div class="innen">'
        '<ul class="coaches">%s</ul>'
        '</div>'
        '</section>'
        '<section class="abschnitt studio" aria-labelledby="studio-titel">'
        '<div class="innen studio-raster">'
        '<div><h2 id="studio-titel">Our studio, your space</h2>'
        '<p>Modern equipment and open, adaptable areas for every kind of workout, from an energizing group '
        'class to a focused one-on-one session.</p>'
        '%s</div>'
        '<figure>%s</figure>'
        '</div>'
        '</section>'
        % ("".join(karten), todo("Photos of the studio floor and equipment would go here. Do you have some?", "p"),
           bild("team", "The LONGevity Fitness team inside the studio", "(min-width: 900px) 50vw, 100vw"))
    )
    return seite("coaches", "Coaches · LONGevity Fitness, Fort Wayne",
                 "Meet Erin Long and the LONGevity Fitness coaches: certified personal trainers and yoga "
                 "instructors in Fort Wayne, Indiana.", inhalt)


def schedule():
    b = BETRIEB
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>Class schedule</h1>'
        '<p class="einleitung">There are just 15 spots per class, so sign up in advance to make sure you have a spot.</p>'
        '</div>'
        '</section>'
        '<section class="abschnitt">'
        '<div class="innen plan-raster">'
        '<div class="plan-feld">'
        '<p>The live schedule and booking open in your booking system, where you can pick a class and reserve your spot.</p>'
        '%s'
        '<p class="leise">In the finished site, the schedule sits right here on the page.</p>'
        '</div>'
        '<div><h2>Studio hours</h2>%s'
        '<p class="leise">One-on-one and semi-private sessions are booked with your coach. '
        'Call <a href="%s">%s</a> or text Erin at <a href="%s">%s</a>.</p></div>'
        '</div>'
        '</section>'
        % (knopf(b["buchen"], "Open the schedule &amp; book", "voll", True), zeiten_liste(),
           e(b["telefon_link"]), e(b["telefon"]), e(b["erin_sms"]), e(b["erin"]))
    )
    return seite("schedule", "Class schedule · LONGevity Fitness, Fort Wayne",
                 "Book a small group class at LONGevity Fitness in Fort Wayne. 15 spots per class, first class free.",
                 inhalt)


def contact():
    b = BETRIEB
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>We’re here to listen</h1>'
        '<p class="einleitung">Helping you reach your fitness goals is our top priority. Tell us what you want to '
        'get out of training, and we’ll recommend the coaches and classes that are right for you.</p>'
        '</div>'
        '</section>'
        '<section class="abschnitt">'
        '<div class="innen kontakt-raster">'
        '<div class="kontakt-wege">'
        '<h2>Call, text or write</h2>'
        '<p>Questions about memberships, classes or personal training?</p>'
        '<ul class="wege-kurz">'
        '<li><span>Studio</span><a href="%s">%s</a></li>'
        '<li><span>Call or text Erin</span><a href="%s">%s</a></li>'
        '<li><span>Email</span><a href="mailto:%s">%s</a></li>'
        '<li><span>Address</span><a href="%s" rel="noopener">%s, %s</a></li>'
        '</ul>'
        '<h3>Studio hours</h3>%s'
        '</div>'
        '<form class="formular" data-demo action="#" method="post">'
        '<h2>Send a message</h2>'
        '<div class="felder-2">'
        '<p><label for="vn">First name</label><input id="vn" name="vorname" autocomplete="given-name" required></p>'
        '<p><label for="nn">Last name</label><input id="nn" name="nachname" autocomplete="family-name"></p>'
        '</div>'
        '<p><label for="em">Email</label><input id="em" name="email" type="email" autocomplete="email" required></p>'
        '<p><label for="tel">Phone</label><input id="tel" name="telefon" type="tel" autocomplete="tel"></p>'
        '<p><label for="wie">How can we help?</label><textarea id="wie" name="nachricht" rows="5"></textarea></p>'
        '<button class="knopf knopf-voll" type="submit">Send message</button>'
        '<p class="formular-hinweis" aria-live="polite">This is a preview: nothing is sent yet.</p>'
        '</form>'
        '</div>'
        '</section>'
        % (e(b["telefon_link"]), e(b["telefon"]), e(b["erin_tel"]), e(b["erin"]),
           e(b["mail"]), e(b["mail"]), e(b["route"]), e(b["strasse"]), e(b["ort"]), zeiten_liste())
    )
    return seite("contact", "Contact · LONGevity Fitness, Fort Wayne",
                 "Call 260-739-7270, text Erin or email info@longevity-fitness.com. LONGevity Fitness, "
                 "7127 West Jefferson Blvd, Fort Wayne, IN 46804.", inhalt)


def rechtliches():
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>Privacy &amp; terms</h1>'
        '<p class="einleitung">These texts depend on how the finished site works (booking, contact form, '
        'any analytics), so they are written for the final version, not for this draft.</p>'
        '%s'
        '</div>'
        '</section>' % todo("Privacy policy and terms: to be added with the finished website.", "p")
    )
    return seite("legal", "Privacy & terms · LONGevity Fitness",
                 "Privacy policy and terms for the LONGevity Fitness website (placeholder in this design draft).",
                 inhalt)


def main():
    os.makedirs(ZIEL, exist_ok=True)
    seiten = {
        "index.html": startseite(), "training.html": training(), "coaches.html": coaches(),
        "schedule.html": schedule(), "contact.html": contact(), "legal.html": rechtliches(),
    }
    for datei, text in seiten.items():
        with open(os.path.join(ZIEL, datei), "w", encoding="utf-8") as f:
            f.write(text)
    for datei in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(HIER, "quelle", datei), os.path.join(ZIEL, "assets", datei))
    print("geschrieben:", ", ".join(seiten))


if __name__ == "__main__":
    main()
