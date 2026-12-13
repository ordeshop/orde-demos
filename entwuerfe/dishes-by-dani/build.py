# -*- coding: utf-8 -*-
"""Baut den Entwurf für Dishes by Dani (Meal Prep, Evansville, Indiana).

Aufruf (im Repo-Ordner):
    python3 entwuerfe/dishes-by-dani/build.py

Schreibt die Seiten nach demos/entwuerfe/dishes-by-dani/ und kopiert site.css,
site.js und favicon.svg aus entwuerfe/dishes-by-dani/quelle/ dorthin.
Bilder: bilder.py (einmalig).

Alles, was auf mehreren Seiten vorkommt (Adresse, Telefon, Mail, Zeiten,
Links), steht nur hier oben in BETRIEB und WOCHE.
"""
import html
import os
import re
import shutil

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HIER, "..", ".."))
ZIEL = os.path.join(REPO, "demos", "entwuerfe", "dishes-by-dani")
BILDORDNER = os.path.join(ZIEL, "assets", "img")

e = html.escape

# ---------------------------------------------------------------------------
# Stammdaten: nur hier pflegen. Quellen: README.md, Fakten-Freigabeliste.
# ---------------------------------------------------------------------------
BETRIEB = {
    "name": "Dishes by Dani",
    "inhaberin": "Dani Schiffer",
    "strasse": "421 Read St",
    "ort": "Evansville, IN 47710",
    "telefon": "812-470-2615",
    "telefon_link": "tel:+18124702615",
    "sms_link": "sms:+18124702615",
    "mail": "dishesbydani@yahoo.com",
    "bestellen": "https://dishesbydanievv.goprep.com",
    "route": "https://www.google.com/maps/search/?api=1&query=Dishes+by+Dani%2C+421+Read+St%2C+Evansville%2C+IN+47710",
    "facebook": "https://www.facebook.com/dishebydani",
    "instagram": "https://www.instagram.com/dishes_bydani",
    "snapchat": "https://t.snapchat.com/LrmwhHu4",
    "bewerten": "https://g.page/r/Cds3a7GTXl18EB0/review",
    "owensboro_ort": "Shiloh's, 1846 Triplett St, Owensboro",
    "owensboro_route": "https://www.google.com/maps/search/?api=1&query=1846+Triplett+St%2C+Owensboro%2C+KY",
}

FRIST = "Thursday by 10 pm"

# Zeiten, die sich auf der alten Seite widersprechen → gelb (siehe README)
FRAGE_ABHOLEN = (
    "Tuesday pickup hours: the homepage says 11 am – 6 pm, the FAQ page says "
    "11 am – 1 pm and 4 pm – 6 pm, and the banner lists “Summer Hours” Tuesday and "
    "Thursday 10:30 am – 6 pm. Which is current?"
)
FRAGE_KUEHLER = (
    "“Always items in cooler (ALL days)”: which hours can people stop by for the cooler?"
)

# Die Woche als Fahrplan, beginnend mit der Bestellfrist.
# (Kürzel, Tag, Einträge [(Art, Text)]). Art: frist | abholen | heiss | owensboro
WOCHE = [
    ("thu", "Thursday", [("frist", "Order deadline, 10 pm"), ("heiss", "Hot food")]),
    ("fri", "Friday", []),
    ("sat", "Saturday", []),
    ("sun", "Sunday", []),
    ("mon", "Monday", []),
    ("tue", "Tuesday", [("abholen", "Pickup at Read St"), ("abholen", "Delivery 12 – 4 pm"), ("heiss", "Hot food")]),
    ("wed", "Wednesday", [("owensboro", "Owensboro pickup 11 am – 7 pm")]),
]

SEITEN = [  # Datei, Menütext
    ("index", "Home"),
    ("about", "About Dani"),
    ("faq", "FAQs"),
    ("gallery", "Gallery"),
    ("catering", "Catering"),
    ("events", "Event space"),
    ("private-dinners", "Private dinners"),
]


# ---------------------------------------------------------------------------
# Bausteine
# ---------------------------------------------------------------------------
def todo(text, tag="span"):
    return '<%s class="todo">%s</%s>' % (tag, text, tag)


def breiten(name):
    """Vorhandene Breiten eines Bildes aus assets/img lesen."""
    b = []
    for f in os.listdir(BILDORDNER):
        m = re.match(r"^%s-(\d+)\.webp$" % re.escape(name), f)
        if m:
            b.append(int(m.group(1)))
    if not b:
        raise SystemExit("Bild fehlt: %s (erst bilder.py laufen lassen)" % name)
    return sorted(b)


def bild(name, alt, sizes="(min-width: 900px) 50vw, 100vw", klasse="", vorrang=False):
    b = breiten(name)
    srcset = ", ".join("assets/img/%s-%d.webp %dw" % (name, w, w) for w in b)
    gross = b[-1]
    # Höhe aus Seitenverhältnis der Datei lesen (aus dem Dateinamen nicht ablesbar): einfache WebP-Kopfauswertung
    w, h = webp_masse(os.path.join(BILDORDNER, "%s-%d.webp" % (name, b[0])))
    attr = ' fetchpriority="high"' if vorrang else ""
    return ('<img src="assets/img/%s-%d.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s%s>'
            % (name, b[0] if not vorrang else gross, srcset, sizes, w, h, e(alt),
               (' class="%s"' % klasse) if klasse else "", attr))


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


PFEIL = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6"/></svg>'


def knopf(href, text, art="voll", extern=False):
    ziel = ' rel="noopener"' if extern else ""
    return '<a class="knopf knopf-%s" href="%s"%s>%s</a>' % (art, e(href), ziel, text)


def kopf(aktiv):
    punkte = []
    for datei, text in SEITEN:
        cur = ' aria-current="page"' if datei == aktiv else ""
        punkte.append('<li><a href="%s.html"%s>%s</a></li>' % (datei, cur, e(text)))
    return (
        '<header class="kopf">'
        '<div class="kopf-innen">'
        '<a class="marke" href="index.html">'
        '<img src="assets/img/logo-400.webp" width="400" height="396" alt="">'
        '<span>Dishes by Dani</span></a>'
        '<nav class="navigation" aria-label="Main"><ul id="menu">%s</ul></nav>'
        '<a class="knopf knopf-voll knopf-klein kopf-bestellen" href="%s" rel="noopener">Order meals</a>'
        '<button class="menue-knopf" type="button" aria-expanded="false" aria-controls="menu">'
        '<span>Menu</span>'
        '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24"><path class="strich-a" d="M3 8h18"/><path class="strich-b" d="M3 16h18"/></svg>'
        '</button>'
        '</div>'
        '</header>' % ("".join(punkte), e(BETRIEB["bestellen"]))
    )


def fuss():
    b = BETRIEB
    return (
        '<footer class="fuss">'
        '<div class="fuss-innen">'
        '<div class="fuss-marke">'
        '<img src="assets/img/logo-400.webp" width="400" height="396" alt="Dishes by Dani logo">'
        '<p class="fuss-frist">Order %s<br>for pickup or delivery the following Tuesday.</p>'
        '</div>'
        '<div>'
        '<h2>Kitchen</h2>'
        '<p>%s<br>%s</p>'
        '<p><a href="%s" rel="noopener">Get directions</a></p>'
        '<p>Serving Evansville, IN, Newburgh and the surrounding area, plus Owensboro and Henderson, KY.</p>'
        '</div>'
        '<div>'
        '<h2>Contact</h2>'
        '<p><a href="%s">Text %s</a> <span class="leise">(text preferred)</span><br>'
        '<a href="%s">Call %s</a><br>'
        '<a href="mailto:%s">%s</a></p>'
        '</div>'
        '<div>'
        '<h2>Follow</h2>'
        '<ul class="fuss-liste">'
        '<li><a href="%s" rel="noopener">Facebook <span class="leise">(weekly menu)</span></a></li>'
        '<li><a href="%s" rel="noopener">Instagram</a></li>'
        '<li><a href="%s" rel="noopener">Snapchat</a></li>'
        '<li><a href="legal.html">Privacy &amp; terms</a></li>'
        '</ul>'
        '</div>'
        '</div>'
        '<p class="fuss-zeile"><span>&copy; Dishes by Dani</span>'
        '<span>Design draft by ORDÉ</span></p>'
        '</footer>'
        % (FRIST, e(b["strasse"]), e(b["ort"]), e(b["route"]),
           e(b["sms_link"]), e(b["telefon"]), e(b["telefon_link"]), e(b["telefon"]),
           e(b["mail"]), e(b["mail"]),
           e(b["facebook"]), e(b["instagram"]), e(b["snapchat"]))
    )


def leiste():
    """Feste Leiste unten am Handy."""
    return (
        '<nav class="leiste" aria-label="Quick actions">'
        '<a href="%s" rel="noopener" class="leiste-haupt">Order meals</a>'
        '<a href="%s">Text Dani</a>'
        '</nav>' % (e(BETRIEB["bestellen"]), e(BETRIEB["sms_link"]))
    )


def seite(datei, titel, beschreibung, inhalt):
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>%s</title>\n'
        '<meta name="description" content="%s">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<meta name="theme-color" content="#151515">\n'
        '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
        '<link rel="stylesheet" href="assets/site.css">\n'
        '<script src="assets/site.js" defer></script>\n'
        '</head>\n<body class="seite-%s">\n'
        '<a class="sprung" href="#inhalt">Skip to content</a>\n'
        '<div class="entwurf" role="note"><p><strong>Design draft</strong> for Dishes by Dani by ORDÉ, '
        'not the live website. <span class="gelb-muster">Yellow notes</span> mark details we still need to confirm.</p></div>\n'
        '%s\n<main id="inhalt">\n%s\n</main>\n%s\n%s\n</body>\n</html>\n'
        % (e(titel), e(beschreibung), datei, kopf(datei), inhalt, fuss(), leiste())
    )


def wochenplan():
    """Die Woche als Fahrplan: Bestellfrist bis Abholung. Das Merkmal der Seite."""
    tage = []
    for kurz, tag, eintraege in WOCHE:
        punkte = "".join('<li class="art-%s">%s</li>' % (art, e(text)) for art, text in eintraege)
        tage.append(
            '<li class="tag%s" data-tag="%s">'
            '<span class="tag-name"><abbr title="%s">%s</abbr></span>'
            '%s'
            '</li>' % ("" if eintraege else " tag-leer", kurz, tag, tag[:3],
                       ('<ul class="tag-punkte">%s</ul>' % punkte) if punkte else "")
        )
    return (
        '<section class="woche" aria-labelledby="woche-titel">'
        '<div class="woche-innen">'
        '<div class="woche-text">'
        '<h2 id="woche-titel">Your week with Dani</h2>'
        '<p class="frist-live" data-frist aria-live="polite">Order %s for pickup or delivery the following Tuesday.</p>'
        '</div>'
        '<ol class="woche-band">%s<li class="woche-linie" aria-hidden="true"></li></ol>'
        '</div>'
        '</section>' % (FRIST, "".join(tage))
    )


# ---------------------------------------------------------------------------
# Seiten
# ---------------------------------------------------------------------------
def startseite():
    b = BETRIEB
    inhalt = (
        '<section class="start">'
        '<div class="start-text">'
        '<p class="start-ort">Meal prep kitchen · 421 Read St, Evansville</p>'
        '<h1>Fully cooked meals, <em>ready every Tuesday.</em></h1>'
        '<p class="start-satz">Order %s. Dani cooks with fresh ingredients, and you pick up at the kitchen '
        'or have your meals delivered the following Tuesday. Heat, eat, done.</p>'
        '<div class="knoepfe">%s%s</div>'
        '<p class="start-klein">Questions or changes? Text %s, it is the fastest way to reach Dani.</p>'
        '</div>'
        '<figure class="start-bild">%s</figure>'
        '</section>'
        % (FRIST,
           knopf(b["bestellen"], "Order this week’s meals", "voll", True),
           knopf(b["sms_link"], "Text Dani", "linie"),
           '<a href="%s">%s</a>' % (e(b["sms_link"]), e(b["telefon"])),
           bild("drei-boxen", "Three meal prep containers with roasted vegetables, chickpeas and a side of dressing",
                "(min-width: 900px) 45vw, 100vw", vorrang=True))
    )
    inhalt += wochenplan()

    inhalt += (
        '<section class="abschnitt ablauf" id="how-it-works" aria-labelledby="ablauf-titel">'
        '<div class="innen">'
        '<h2 id="ablauf-titel">Four steps, then dinner is handled</h2>'
        '<ol class="schritte">'
        '<li><h3>Place your order by the deadline</h3>'
        '<p>Build your meal prep order online by Thursday at 10 pm. It is for the following Tuesday. '
        'You can order one meal or a whole week, and for more than one week at a time.</p></li>'
        '<li><h3>Dani cooks for you</h3>'
        '<p>Meal options for all different dietary preferences. The freshest ingredients, all the prep, '
        'all the cooking. Non-comfort-food items use salt-free seasonings.</p></li>'
        '<li><h3>Pick up or get delivery</h3>'
        '<p>Curbside pickup at the kitchen on Read St, or delivery to your home or office. '
        'Owensboro has its own pickup on Wednesdays.</p></li>'
        '<li><h3>Enjoy</h3>'
        '<p>Every meal is fully cooked. Eat it now or keep it in the fridge, where most meals last 5 to 7 days. '
        'Microwave 1.5 to 2 minutes and you are set.</p></li>'
        '</ol>'
        '</div>'
        '</section>'
    )

    inhalt += (
        '<section class="abschnitt fahrplan" aria-labelledby="fahrplan-titel">'
        '<div class="innen fahrplan-raster">'
        '<div>'
        '<h2 id="fahrplan-titel">Pickup &amp; delivery</h2>'
        '<p>Meals are delivered fresh, ready to heat and eat.</p>'
        '%s'
        '</div>'
        '<dl class="zeiten">'
        '<div><dt>Tuesday · Pickup</dt><dd>421 Read St, Evansville<br>%s</dd></div>'
        '<div><dt>Tuesday · Delivery</dt><dd>Evansville &amp; surrounding area<br>12 pm – 4 pm · fee depends on area</dd></div>'
        '<div><dt>Wednesday · Owensboro</dt><dd>Pickup at %s<br>11 am – 7 pm · delivery available</dd></div>'
        '<div><dt>Tuesday &amp; Thursday · Hot food</dt><dd>At the kitchen. The weekly hot menu is posted on '
        '<a href="%s" rel="noopener">Facebook</a>.</dd></div>'
        '<div><dt>Every day · The cooler</dt><dd>There are always items in the cooler. %s</dd></div>'
        '</dl>'
        '</div>'
        '</section>'
        % (knopf(b["route"], "Get directions to Read St", "linie", True),
           todo(FRAGE_ABHOLEN), e(b["owensboro_ort"]), e(b["facebook"]), todo(FRAGE_KUEHLER))
    )

    teller = [
        ("gemuese", "Roasted sweet potato, broccoli, peppers and chickpeas on a sheet pan"),
        ("meatballs", "Glazed meatballs over macaroni and cheese in a foil pan"),
        ("beerensalat", "Salad with blueberries, cranberries, walnuts and goat cheese in a meal prep box"),
        ("shrimp", "Seasoned shrimp with a creamy drizzle in a foil pan"),
    ]
    inhalt += (
        '<section class="abschnitt essen" aria-labelledby="essen-titel">'
        '<div class="innen">'
        '<div class="essen-kopf">'
        '<h2 id="essen-titel">Something for every plan</h2>'
        '<p>Keto meals, big salads, comfort food. Meals are between $8 and $15 depending on the meal. '
        'The menu changes, so the current one is always in the order shop. %s</p>'
        '</div>'
        '<ul class="essen-reihe">%s</ul>'
        '<p class="essen-weiter"><a href="gallery.html">See more from Dani’s kitchen</a> %s</p>'
        '</div>'
        '</section>'
        % (todo("The banner on the current site says “November 2026 NEW MENU!!” and “Working on NEW FALL MENU”. "
                "Should the new menu get a mention here?"),
           "".join('<li>%s</li>' % bild(n, a, "(min-width: 900px) 25vw, 70vw") for n, a in teller),
           PFEIL)
    )

    inhalt += (
        '<section class="abschnitt stimme" aria-labelledby="stimme-titel">'
        '<div class="innen stimme-innen">'
        '<h2 id="stimme-titel" class="sr">What customers say</h2>'
        '<blockquote><p>“Down 11lbs by eating Dishes By Dani meals! You are missing out if you haven’t tried '
        'her amazing meals! Best meals on the run with our busy schedule!”</p>'
        '<footer>Ashley Brooke</footer></blockquote>'
        '<p class="stimme-weiter">%s <a href="%s" rel="noopener">Leave Dani a Google review</a></p>'
        '</div>'
        '</section>'
        % (todo("More reviews: may we show a few of your Google reviews here, with the customers’ first names?"),
           e(b["bewerten"]))
    )

    inhalt += (
        '<section class="abschnitt mehr" aria-labelledby="mehr-titel">'
        '<div class="innen">'
        '<h2 id="mehr-titel">Beyond the weekly meals</h2>'
        '<ul class="mehr-liste">'
        '<li><a href="catering.html"><span class="mehr-name">Catering</span>'
        '<span class="mehr-text">Business lunches, family get-togethers, showers, birthdays. Book at least 72 hours ahead.</span>%s</a></li>'
        '<li><a href="events.html"><span class="mehr-name">Event space</span>'
        '<span class="mehr-text">A cozy venue for smaller events, with patio seating, parking and Wi-Fi.</span>%s</a></li>'
        '<li><a href="private-dinners.html"><span class="mehr-name">Private dinners</span>'
        '<span class="mehr-text">A full-course menu, a private setting and your own chef for the evening.</span>%s</a></li>'
        '</ul>'
        '</div>'
        '</section>' % (PFEIL, PFEIL, PFEIL)
    )

    inhalt += (
        '<section class="abschnitt dani-kurz" aria-labelledby="dani-titel">'
        '<div class="innen dani-raster">'
        '<figure>%s</figure>'
        '<div>'
        '<h2 id="dani-titel">Hi, I’m Dani.</h2>'
        '<p>It started in 2018 with keto meals for one friend from work. Orders kept rolling in, and in July 2021 '
        'Dishes by Dani opened in its own commercial kitchen. The promise has not changed: '
        'fresh quality ingredients, and meals that make your week easier.</p>'
        '<p><a href="about.html">Read Dani’s story</a> %s</p>'
        '</div>'
        '</div>'
        '</section>'
        % (bild("dani", "Dani Schiffer, chef and owner of Dishes by Dani", "(min-width: 900px) 30vw, 60vw"), PFEIL)
    )
    return seite("index", "Dishes by Dani · Meal prep in Evansville, IN",
                 "Fully cooked meal prep from Dishes by Dani in Evansville, Indiana. Order by Thursday 10 pm, "
                 "pick up or get delivery the following Tuesday.", inhalt)


def ueber():
    inhalt = (
        '<section class="seitenkopf seitenkopf-dani">'
        '<div class="innen dani-kopf">'
        '<div>'
        '<h1>Hello, I’m Dani.</h1>'
        '<p class="gross">Dani Schiffer, better known as Dishes by Dani, is a meal prep chef based out of '
        'Evansville, Indiana. “Ultimately, I love to cook for others. Others enjoying the food prepared is what '
        'really makes my heart warm.”</p>'
        '<p class="hashtag">#EatItUp</p>'
        '</div>'
        '<figure>%s</figure>'
        '</div>'
        '</section>'
        % bild("dani", "Portrait of Dani Schiffer", "(min-width: 900px) 35vw, 80vw", vorrang=True)
    )
    inhalt += (
        '<section class="abschnitt geschichte" aria-labelledby="story-titel">'
        '<div class="innen text-spalte">'
        '<h2 id="story-titel">My story</h2>'
        '<p class="jahr-zeile"><span class="jahr">2017</span></p>'
        '<p>Dishes by Dani was never a vision until I had two close friends/co-workers persuade me in a very vague way '
        'I had something going. In 2017, I was extremely overweight and decided I needed to make changes for myself. '
        'Once I’m determined, it’s no stopping me. So I started going to the gym daily and with that you need to eat '
        'healthy, right? So, I began prepping my own meals and posting my dedication to social media.</p>'
        '<p>I had some people ask me to prep for them (because let’s face it, that is one of the most dreaded parts '
        'of being “healthy”). I said “No!” I was working a full-time job, had a part-time job, two growing boys, '
        'and going to the gym daily. Where in the heck would I find time?</p>'
        '<p class="jahr-zeile"><span class="jahr">2018</span></p>'
        '<p>One day a good friend/coworker convinced me to cook some keto items for him &amp; his wife and well, '
        'the rest was history. It went from one customer, to a few, and then before you know it orders were rolling '
        'in. Whew, it got to be exhausting, BUT I loved it. It was a major satisfaction providing meals for people '
        'that were delicious and made their daily lives easier.</p>'
        '<p>I carried bags and bags of food to my second job and customers met me there to pick up. It was almost '
        'mind blowing. Now don’t get me wrong, major lack of sleep and I was missing out on a lot of things, '
        'but I don’t regret it.</p>'
        '<p class="jahr-zeile"><span class="jahr">2021</span></p>'
        '<p>In 2021, I knew I had to make a decision because I was running on fumes. So, I went for it. It took three '
        'signed contracts for things to actually work in my favor, but I finally had my own spot. Like it was really '
        'my own commercial kitchen. WOW! After many roadblocks and setbacks, in July 2021 I officially opened for '
        'business.</p>'
        '<blockquote class="versprechen"><p>My goal from the beginning was to provide a convenience for people '
        '&amp; my promise was to use fresh quality ingredients. To this day, I stand on that.</p></blockquote>'
        '<p>The brick and mortar was a big step. Now it’s like oohhh, just thinking of the next step for growth. '
        'One day, I hope to be near a beach in some warm weather.</p>'
        '</div>'
        '</section>'
    )
    inhalt += (
        '<section class="abschnitt kontakt-band" aria-labelledby="kontakt-titel">'
        '<div class="innen kontakt-raster">'
        '<div><h2 id="kontakt-titel">Let’s connect</h2>'
        '<p>I’m always looking for new and exciting opportunities.</p></div>'
        '<ul class="kontakt-liste">'
        '<li><span>Email</span><a href="mailto:%s">%s</a></li>'
        '<li><span>Text or call</span><a href="%s">%s</a></li>'
        '<li><span>Kitchen</span><a href="%s" rel="noopener">%s, %s</a></li>'
        '</ul>'
        '</div>'
        '</section>'
        % (e(BETRIEB["mail"]), e(BETRIEB["mail"]), e(BETRIEB["sms_link"]), e(BETRIEB["telefon"]),
           e(BETRIEB["route"]), e(BETRIEB["strasse"]), e(BETRIEB["ort"]))
    )
    return seite("about", "About Dani · Dishes by Dani, Evansville",
                 "How Dani Schiffer went from prepping her own meals in 2017 to her own commercial kitchen "
                 "in Evansville in July 2021.", inhalt)


FAQ = [
    ("Ordering", [
        ("How many meals do I have to order?",
         "<p>Why do I care? lol. If you want to order one meal each time, I am totally ok with that. "
         "Delivery does require a minimum. %s</p>" % todo("What is the delivery minimum?")),
        ("Can I select a delivery address that isn’t mine?",
         "<p>Of course! We’d love for you to gift someone else food.</p>"),
        ("When is ordering cut off?", "<p>Simple! Thursdays at 10 pm.</p>"),
        ("Can I order for more than one week at a time?",
         "<p>HECK YES! You select time and date at checkout. Once you complete one order you can immediately do the next one.</p>"),
        ("I’ve submitted my order, but need to make a change?",
         "<p>Text <a href=\"%s\">%s</a>, typically it will be no problem. I try to be as accommodating as possible.</p>"
         % (e(BETRIEB["sms_link"]), e(BETRIEB["telefon"]))),
    ]),
    ("Meal info", [
        ("How long do meals keep?",
         "<p>If kept refrigerated, meals last 5 to 7 days. This way you can plan for the entire week. If you aren’t sure "
         "you will get to it in time, just throw it in the freezer (not literally). I do however recommend fish and "
         "cold meals within 5 days and all others within 6 to 7 days.</p>"),
        ("How do I heat up meals?",
         "<p>All microwaves are different! Pop the corner of the container (yes, they are microwave safe) and heat to "
         "your liking, typically 1.5 to 2 minutes. All meals are fully cooked. Please do not overheat them!</p>"),
        ("How much are meals?",
         "<p>Between $8 and $15 per meal, depending on the meal. We strive to use quality fresh ingredients, so prices "
         "match accordingly.</p>"),
        ("What seasonings do you use?",
         "<p>In all the non-comfort food items we use salt-free seasonings. If you order any type of comfort food, "
         "it is possible that it will contain some salt unless requested otherwise.</p>"),
        ("What if I don’t want one of the ingredients in a dish?",
         "<p>Please leave a note under the item in the “note to chef” section if it is not an option. If it is not "
         "possible to accommodate, I will personally reach out to you.</p>"),
    ]),
    ("Delivery & pickup", [
        ("Can I pick up?",
         "<p>Well heck yeah! I’d love for you to stop by and see us. We are just cool like that! "
         "Pickup is on Tuesdays at 421 Read St. %s</p>" % todo(FRAGE_ABHOLEN)),
        ("Is delivery available?",
         "<p>Yes! Tuesdays from 12 pm to 4 pm in Evansville and the surrounding area. A fee is included depending on "
         "the area. Owensboro has pickup on Wednesdays (11 am – 7 pm at %s) and delivery.</p>" % e(BETRIEB["owensboro_ort"])),
        ("What if I won’t be home for delivery?",
         "<p>No problem! We offer insulated bags for a fee. If not, I suggest you leave a cooler by the front door "
         "(or somewhere we can access) and we will put it in the cooler. We can also put it in the garage "
         "refrigerator or house if you feel comfortable giving us access.</p>"),
        ("Should I tip the driver upon delivery?",
         "<p>I do not require a tip; however, they are definitely appreciated by my staff. We work hard to make sure "
         "we provide you with the best service possible and appreciate all the support.</p>"),
    ]),
    ("Payment", [
        ("Can I pay online?", "<p>Yes, payment can be made online at the end of checkout.</p>"),
        ("Can I order online and pay cash?",
         "<p>Yes, just select pay by cash at checkout and you will pay upon pickup or delivery. I do ask that you "
         "actually pay with cash at pickup if possible.</p>"),
        ("What type of payment is accepted?",
         "<p>Cash, card, Venmo, PayPal and Apple Pay. Overall, we prefer cash because of all the fees.</p>"),
        ("What fees am I being charged?",
         "<p>Sales tax and Food &amp; Beverage tax. If you select delivery, you will also have a delivery fee.</p>"),
        ("Are gift cards taxed?", "<p>No! Gift cards, tips and delivery are not taxed.</p>"),
    ]),
]


def fragen():
    gruppen = []
    for titel, liste in FAQ:
        punkte = "".join(
            '<details><summary><span>%s</span><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24">'
            '<path d="M5 12h14"/><path class="plus" d="M12 5v14"/></svg></summary>%s</details>' % (e(f), a)
            for f, a in liste)
        anker = re.sub(r"[^a-z]+", "-", titel.lower()).strip("-")
        gruppen.append('<section class="faq-gruppe" id="%s" aria-labelledby="g-%s"><h2 id="g-%s">%s</h2>%s</section>'
                       % (anker, anker, anker, e(titel), punkte))
    sprung = "".join('<li><a href="#%s">%s</a></li>' % (re.sub(r"[^a-z]+", "-", t.lower()).strip("-"), e(t))
                     for t, _ in FAQ)
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>Questions, answered by Dani</h1>'
        '<p class="gross">How to order prepared meals in Evansville and Newburgh, IN, and Owensboro and Henderson, KY. '
        'Something missing? <a href="%s">Text %s</a>.</p>'
        '<ul class="sprungliste">%s</ul>'
        '</div>'
        '</section>'
        '<div class="abschnitt"><div class="innen faq">%s</div></div>'
        % (e(BETRIEB["sms_link"]), e(BETRIEB["telefon"]), sprung, "".join(gruppen))
    )
    return seite("faq", "FAQs · Dishes by Dani meal prep",
                 "Order deadline, pickup and delivery, how long meals keep, how to heat them and how to pay: "
                 "answers from Dishes by Dani in Evansville.", inhalt)


GALERIE = [
    ("drei-boxen", "Three meal prep boxes with roasted vegetables and chickpeas"),
    ("lasagne", "Baked lasagna with golden cheese in a foil pan"),
    ("erdbeersalat", "Spinach salad with strawberries, walnuts and feta"),
    ("mac-bacon", "Baked macaroni and cheese with bacon"),
    ("shrimp-blech", "Tray of seasoned shrimp with black beans, corn and diced tomatoes"),
    ("paprika", "Two stuffed bell peppers topped with cheese"),
    ("platte", "Tray of sliced cheeses, grapes and strawberries"),
    ("cobb", "Tray salad with eggs, cucumber, cheddar, tomatoes and red onion"),
    ("box-gemuese", "Meal prep box with broccoli, sweet potato and chickpeas"),
    ("cobbler", "Baked fruit cobbler with crumble topping"),
    ("chefsalat", "Chef salad with ham, turkey, egg, pickles and peppers in a to-go box"),
    ("blumenkohl", "Loaded cauliflower with bacon and melted cheese"),
    ("antipasti", "Salad with salami, pepperoni, banana peppers and red pepper strips"),
    ("auflauf", "White casserole with bacon and herbs in a foil pan"),
    ("kartoffel", "Stuffed baked potato with barbecue sauce, cheese and black beans"),
    ("nudelsalat", "Pasta salad with tomatoes, olives and cucumber"),
    ("meatballs", "Glazed meatballs over macaroni and cheese"),
    ("dip", "Baked dip with a hot sauce drizzle in a foil pan"),
    ("auflauf-2", "Cheesy baked casserole in a foil pan"),
    ("muffins", "Baked oatmeal cups with strawberries and blueberries in a muffin tin"),
    ("shrimp-pasta", "Creamy shrimp pasta with spinach"),
    ("gemuese", "Roasted vegetables with chickpeas"),
    ("boxen-reihe", "Rows of meal prep containers with meatballs, zucchini and rice"),
    ("shrimp", "Seasoned shrimp with a creamy drizzle"),
]


def galerie():
    bilder = "".join('<li>%s</li>' % bild(n, a, "(min-width: 1100px) 22vw, (min-width: 700px) 30vw, 46vw")
                     for n, a in GALERIE)
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen galerie-kopf">'
        '<div><h1>From Dani’s kitchen</h1>'
        '<p class="gross">Weekly meals, catering trays and the occasional dessert. All photos are from Dani’s kitchen.</p></div>'
        '<blockquote class="stimme-klein"><p>“Down 11lbs by eating Dishes By Dani meals! You are missing out if you '
        'haven’t tried her amazing meals! Best meals on the run with our busy schedule!”</p>'
        '<footer>Ashley Brooke</footer></blockquote>'
        '</div>'
        '</section>'
        '<section class="abschnitt" aria-label="Photos"><div class="innen"><ul class="galerie">%s</ul></div></section>'
        '<section class="abschnitt bewerten" aria-labelledby="bew-titel">'
        '<div class="innen bewerten-innen">'
        '<h2 id="bew-titel">Small businesses thrive on Google reviews</h2>'
        '<p>Keep the love growing and let us know what you think. We would love to hear from you.</p>'
        '%s'
        '<p>%s</p>'
        '</div>'
        '</section>'
        % (bilder, knopf(BETRIEB["bewerten"], "Leave a Google review", "voll", True),
           todo("Dish names for the photos would help customers. Which meals are these?"))
    )
    return seite("gallery", "Reviews & gallery · Dishes by Dani",
                 "Photos of meal prep boxes, catering trays and desserts from Dishes by Dani in Evansville, "
                 "plus how to leave a Google review.", inhalt)


def formular(felder, knopftext, antwortzeit):
    zeilen = []
    for name, beschriftung, art, pflicht, hilfe in felder:
        pid = "f-" + name
        stern = ' <span aria-hidden="true">*</span>' if pflicht else ""
        req = " required" if pflicht else ""
        hilfe_html = ('<span class="feld-hilfe" id="%s-h">%s</span>' % (pid, hilfe)) if hilfe else ""
        beschr = (' aria-describedby="%s-h"' % pid) if hilfe else ""
        if art == "textarea":
            feld = '<textarea id="%s" name="%s" rows="4"%s%s></textarea>' % (pid, name, req, beschr)
        elif art == "auswahl":
            feld = ('<select id="%s" name="%s"%s%s><option value="">Choose one</option>'
                    '<option>Delivery</option><option>Pick up</option></select>' % (pid, name, req, beschr))
        elif art == "check":
            zeilen.append('<div class="feld feld-check"><input type="checkbox" id="%s" name="%s"%s>'
                          '<label for="%s">%s%s</label></div>' % (pid, name, req, pid, beschriftung, stern))
            continue
        else:
            auto = {"vorname": "given-name", "nachname": "family-name", "email": "email", "telefon": "tel"}.get(name, "off")
            feld = '<input type="%s" id="%s" name="%s" autocomplete="%s"%s%s>' % (art, pid, name, auto, req, beschr)
        breit = " feld-breit" if art == "textarea" or name in ("adresse",) else ""
        zeilen.append('<div class="feld%s"><label for="%s">%s%s</label>%s%s</div>'
                      % (breit, pid, beschriftung, stern, hilfe_html, feld))
    return (
        '<form class="formular" data-demo novalidate>'
        '<div class="felder">%s</div>'
        '<p class="formular-fuss"><button class="knopf knopf-voll" type="submit">%s</button>'
        '<span>%s</span></p>'
        '<p class="formular-hinweis">In this preview nothing is sent.</p>'
        '<p class="formular-meldung" role="status" aria-live="polite" hidden></p>'
        '</form>' % ("".join(zeilen), e(knopftext), e(antwortzeit))
    )


def catering():
    felder = [
        ("vorname", "First name", "text", True, None),
        ("nachname", "Last name", "text", True, None),
        ("email", "Email", "email", True, None),
        ("telefon", "Phone", "tel", False, None),
        ("datum", "Event date", "date", True, "Dates must be at least 72 hours after you send this form."),
        ("anzahl", "Number to serve", "number", False, None),
        ("abholung", "Delivery or pick up?", "auswahl", False, None),
        ("adresse", "Address", "text", False, "Only needed for delivery."),
        ("menue", "Menu in mind? Need help?", "textarea", False, None),
    ]
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen seitenkopf-raster">'
        '<div><h1>Catering for your next event</h1>'
        '<p class="gross">Business lunches, small or big. Dinners, family get-togethers, bridal showers, birthday '
        'parties and more. We can do just about anything.</p></div>'
        '<figure class="kopf-bild">%s</figure>'
        '</div>'
        '</section>'
        '<section class="abschnitt" aria-labelledby="anfrage-titel">'
        '<div class="innen anfrage-raster">'
        '<div class="anfrage-text">'
        '<h2 id="anfrage-titel">Ask for a quote</h2>'
        '<p>Prices vary depending on several factors. The more you tell us in your first request, the more accurate '
        'the price. If you have a menu in mind, great! If you want ideas, we’ll find the perfect menu for your day.</p>'
        '<p>Please book at least <strong>72 hours</strong> ahead. Expect an answer within 48 hours.</p>'
        '<p>%s</p>'
        '</div>'
        '%s'
        '</div>'
        '</section>'
        % (bild("platte", "Catering tray with sliced cheeses, grapes and strawberries", "(min-width: 900px) 40vw, 100vw",
                vorrang=True),
           todo("Sample catering menus or starting prices per person, if you’d like to show them."),
           formular(felder, "Send catering request", "Answer within 48 hours"))
    )
    return seite("catering", "Catering · Dishes by Dani, Evansville",
                 "Catering by Dishes by Dani for business lunches, dinners, showers and birthdays in the Evansville "
                 "area. Book at least 72 hours ahead.", inhalt)


def events():
    felder = [
        ("vorname", "First name", "text", True, None),
        ("nachname", "Last name", "text", True, None),
        ("email", "Email", "email", True, None),
        ("datum", "Date", "date", True, None),
        ("uhrzeit", "Requested time", "text", False, None),
        ("details", "Estimated guest count, type of event, how long it will last, anything else we should know?",
         "textarea", False, None),
        ("bedingungen", "I agree to the terms &amp; conditions", "check", True, None),
    ]
    anlaesse = ["Graduations", "Rehearsal dinners", "Sports banquets", "Retirement parties",
                "Baby and bridal showers", "Corporate meetings"]
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen">'
        '<h1>A cozy room for smaller events</h1>'
        '<p class="gross">Private business meetings, rehearsal dinners, retirement parties: our venue at 421 Read St '
        'has convenient parking, outdoor patio seating, a Bluetooth speaker and Wi-Fi.</p>'
        '<p>%s</p>'
        '</div>'
        '</section>'
        '<section class="abschnitt" aria-labelledby="anlass-titel">'
        '<div class="innen anlass-raster">'
        '<div>'
        '<h2 id="anlass-titel">Book your next</h2>'
        '<ul class="anlaesse">%s</ul>'
        '</div>'
        '<div class="regeln">'
        '<h2>Good to know</h2>'
        '<ul>'
        '<li>The space is for smaller events. %s</li>'
        '<li>Hours and rates vary. %s</li>'
        '<li>We can cater your event, or you can bring in your own food.</li>'
        '<li>The kitchen is not included or available for rent.</li>'
        '<li>A non-refundable deposit holds your date. A contract must be signed before any event takes place.</li>'
        '</ul>'
        '</div>'
        '</div>'
        '</section>'
        '<section class="abschnitt" aria-labelledby="ev-anfrage">'
        '<div class="innen anfrage-raster">'
        '<div class="anfrage-text"><h2 id="ev-anfrage">Request a date</h2>'
        '<p>Tell us about your event and we’ll get back to you within 48 hours.</p>'
        '<p>%s</p></div>'
        '%s'
        '</div>'
        '</section>'
        % (todo("Photos of the event room and patio: the current page shows a stock photo. Could you send a few of your own?", "span"),
           "".join("<li>%s</li>" % e(a) for a in anlaesse),
           todo("How many guests fit?"),
           todo("Room rates, or “from $…”, if you want them on the page."),
           todo("Your terms &amp; conditions for the space are needed before this form goes live."),
           formular(felder, "Send event request", "Answer within 48 hours"))
    )
    return seite("events", "Event space · Dishes by Dani, Evansville",
                 "Rent the event space at Dishes by Dani, 421 Read St, Evansville: parking, patio seating, Wi-Fi. "
                 "For graduations, showers, meetings and more.", inhalt)


def privat():
    felder = [
        ("vorname", "First name", "text", True, None),
        ("nachname", "Last name", "text", True, None),
        ("email", "Email", "email", True, None),
        ("datum", "Preferred date", "date", True, "At least two days from today."),
        ("uhrzeit", "Preferred time", "text", False, None),
        ("wuensche", "Menu requests, special accommodations, anything else we should know?", "textarea", False, None),
    ]
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen seitenkopf-raster">'
        '<div><h1>A private dinner, cooked just for you</h1>'
        '<p class="gross">Hate waiting to be seated? Dislike loud people next to you? Just need a night out with your '
        'honey or your gal pals? Book a private dinner with a personal full-course menu. You get a private setting '
        'and your own personal chef.</p></div>'
        '<figure class="kopf-bild">%s</figure>'
        '</div>'
        '</section>'
        '<section class="abschnitt" aria-labelledby="pd-zwei">'
        '<div class="innen pd-raster">'
        '<figure>%s<figcaption>Salads for two, custom made by your personal chef for the evening.</figcaption></figure>'
        '<div><h2 id="pd-zwei">Who will you bring?</h2>'
        '<p>Send Dani your menu requests and any special accommodations. The full-course menu is made for your evening.</p>'
        '<p>%s</p></div>'
        '</div>'
        '</section>'
        '<section class="abschnitt" aria-labelledby="pd-anfrage">'
        '<div class="innen anfrage-raster">'
        '<div class="anfrage-text"><h2 id="pd-anfrage">Request a private dinner</h2>'
        '<p>Please ask at least two days ahead. Expect an answer within 48 hours.</p></div>'
        '%s'
        '</div>'
        '</section>'
        % (bild("tisch", "A table set for two with candles and flowers", "(min-width: 900px) 35vw, 100vw", vorrang=True),
           bild("salate-zwei", "Two plated garden salads with cucumber, mushrooms and tomatoes",
                "(min-width: 900px) 40vw, 100vw"),
           todo("Price per couple or per person, and how many courses?"),
           formular(felder, "Send dinner request", "Answer within 48 hours"))
    )
    return seite("private-dinners", "Private dinners · Dishes by Dani",
                 "Book a private dinner with Dishes by Dani in Evansville: a personal full-course menu, "
                 "a private setting and your own chef.", inhalt)


def rechtliches():
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="innen text-spalte">'
        '<h1>Privacy &amp; terms</h1>'
        '<p class="gross">This page is intentionally empty in the draft.</p>'
        '<h2>Privacy policy</h2>'
        '<p>%s</p>'
        '<h2>Terms &amp; conditions</h2>'
        '<p>%s</p>'
        '</div>'
        '</section>'
        % (todo("The privacy policy comes from Dishes by Dani (or its legal advisor). It must cover the order shop, "
                "the contact forms and any newsletter. ORDÉ does not write legal texts.", "span"),
           todo("Terms &amp; conditions for the event space and orders: please send your current text.", "span"))
    )
    return seite("legal", "Privacy & terms · Dishes by Dani",
                 "Privacy policy and terms and conditions of Dishes by Dani, still to be supplied by the business.",
                 inhalt)


def main():
    os.makedirs(os.path.join(ZIEL, "assets"), exist_ok=True)
    for f in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(HIER, "quelle", f), os.path.join(ZIEL, "assets", f))
    seiten = {
        "index.html": startseite(),
        "about.html": ueber(),
        "faq.html": fragen(),
        "gallery.html": galerie(),
        "catering.html": catering(),
        "events.html": events(),
        "private-dinners.html": privat(),
        "legal.html": rechtliches(),
    }
    for datei, text in seiten.items():
        with open(os.path.join(ZIEL, datei), "w", encoding="utf-8") as f:
            f.write(text)
        print("geschrieben:", datei)


if __name__ == "__main__":
    main()
