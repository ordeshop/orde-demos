# -*- coding: utf-8 -*-
"""Baut den Entwurf für Cafe Arazu / Barazu (Newburgh, Indiana).

Aufruf (im Repo-Ordner):
    python3 entwuerfe/arazu/build.py

Schreibt die Seiten nach demos/entwuerfe/arazu/ und kopiert site.css und
site.js aus entwuerfe/arazu/quelle/ dorthin. Bilder: bilder.py (einmalig).

Alles, was auf mehreren Seiten vorkommt (Adresse, Telefon, Mail, Zeiten,
Links), steht nur hier oben in BETRIEB.
"""
import html
import json
import os
import re
import shutil

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HIER, "..", ".."))
ZIEL = os.path.join(REPO, "demos", "entwuerfe", "arazu")
BILDORDNER = os.path.join(ZIEL, "assets", "img")

# ---------------------------------------------------------------------------
# Stammdaten: nur hier pflegen. Quellen: README.md, Fakten-Freigabeliste.
# ---------------------------------------------------------------------------
BETRIEB = {
    "name": "Cafe Arazu",
    "bar": "Barazu",
    "strasse": "17 West Jennings Street",
    "ort": "Newburgh, IN 47630",
    "ort_lang": "Newburgh, Indiana",
    "telefon": "(812) 842-2200",
    "telefon_link": "tel:+18128422200",
    "mail": "info@visitarazu.com",
    "bestellen": "https://orders.cake.net/11269067",
    "route": "https://www.google.com/maps/search/?api=1&query=Cafe+Arazu%2C+17+West+Jennings+Street%2C+Newburgh%2C+IN+47630",
    "instagram": "https://www.instagram.com/cafe_arazu/",
    "facebook": "https://www.facebook.com/CafeArazu",
    "leitsatz": "Bringing people together through good food",
}

# Öffnungszeiten. Tag 0 = Sonntag (wie JavaScript getDay()).
TAGE = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
ZEITEN = {
    0: "10:00 am – 3:00 pm",
    1: "11:00 am – 9:00 pm",
    2: "11:00 am – 9:00 pm",
    3: "11:00 am – 9:00 pm",
    4: "11:00 am – 9:00 pm",
    5: "11:00 am – 9:00 pm",
    6: "11:00 am – 9:00 pm",
}
ZEITEN_KURZ = [("Monday – Saturday", ZEITEN[1]), ("Sunday", ZEITEN[0])]
# Widerspruch zwischen Quellen (siehe README): gelber Platzhalter an diesen Tagen.
ZEITEN_FRAGE = {
    6: "One directory lists Friday and Saturday until 10:00 pm. Which closing time is right?",
}

SEITEN = [  # Datei, Menütext
    ("index", "Home"),
    ("menu", "Menu"),
    ("barazu", "Barazu"),
    ("visit", "Location & hours"),
]

e = html.escape


# ---------------------------------------------------------------------------
# Speisekarte, abgeschrieben von visitarazu.com/cafe-arazu-1 (Text, kein Bild)
# Lunch: ?location=West+Jennings+Street   Dinner: &menu=dinner
# Eintrag: (Name, Untertitel, Beschreibung, Preis)
# ---------------------------------------------------------------------------
SUPPE_PREIS = "Cup $5.95 · Bowl $6.95"

LUNCH = [
    ("Appetizers", None, "cigars", "Cuban Cigars, hand-crafted egg rolls", [
        ("Arazu Shrimp", None, "Panko encrusted butterflied shrimp served with our version of Yum Yum sauce.", "$12.95"),
        ("Cuban Cigars", None, "Hand-crafted eggrolls filled with authentic Cuban style fried beef. Served with a zesty sour cream and a mustard drizzle.", "$10.95"),
        ("Hummus Platter", None, "Enjoy a trendy spin on this authentic staple. Savory pesto hummus, chipotle hummus and our signature original hummus served with a feta topping, fresh vegetables, and grilled pita.", "$10.95"),
        ("Falafel Platter", None, "Authentic old country chickpea recipe served with pita points, tzatziki, and Mediterranean tomato, cucumber salad.", "$11.95"),
        ("Bruschetta", None, "Grilled crostinis spread with pesto, fresh tomatoes and herbs. Topped with feta cheese.", "$9.95"),
        ("Spinach Artichoke Dip", None, "Served with grilled pita points.", "$10.95"),
    ]),
    ("Soup and Salad", None, "suppe", "A bowl of the soup of the day", [
        ("Tuscan Grilled Beef Salad", None, "Tender pieces of grilled beef tips, onions, peppers, tomatoes, and red skinned potatoes tossed in Parmesan and served on mixed greens finished with smoked provolone cheese and Caesar dressing.", "$14.95"),
        ("This Old Icehouse Salad", None, "Fresh greens tossed with crunchy apples, nuts, raisins and sharp cheddar, all dressed with our handmade honey mustard dressing. Add bacon for $1.50.", "$10.95"),
        ("Greek Gyro Salad", None, "Roasted gyro meat, mixed greens, tomatoes, Kalamata olives, sweet red onions, cucumbers, banana and bell peppers, feta cheese and sundried tomato vinaigrette.", "$14.95"),
        ("Riverside Bacon Bleu Salad", None, "Mixed greens tossed with our peppercorn Caesar dressing and topped with croutons, sweet red onions, tomatoes, crumbled bleu cheese, and smoked bacon.", "$12.95"),
        ("Grilled Salmon Salad", None, "Grilled salmon on mixed greens with tomato, red onion, hard boiled egg, feta, and cucumber; served with a tomato basil vinaigrette.", "$17.95"),
        ("Soup of the Day", None, "Made fresh daily.", SUPPE_PREIS),
        ("Moroccan Red Lentil", None, "A wonderful marriage of lentils, chickpeas, herbs, and Middle Eastern spices.", SUPPE_PREIS),
        ("Soup and Salad", None, "Your choice of a bowl of soup and a small Ice House, Greek or Caesar salad.", "$8.95"),
    ]),
    ("Sandwiches and Wraps", None, "burger", "“J Street” Newburgher with lattice fries", [
        ("Arazu Grilled Chicken Sandwich", None, "Sundried tomato marinated grilled chicken, topped with melted mozzarella; on a pesto coated bun dressed with garlic aioli, lettuce, bruschetta, and finished with a balsamic drizzle.", "$12.95"),
        ("Curry Chicken Salad", None, "Golden curry, toasted almonds and sweet raisins give new life to this traditional favorite. Served with a flaky croissant, lettuce, tomato, red onion and apples.", "$11.95"),
        ("Chicken Schwarma", None, "Tender morsels of marinated chicken breast, tomato, lettuce, pickle, red onion, fried potato and garlic aioli.", "$11.95"),
        ("Gyros", None, "Authentic blend of beef and lamb served on grilled pita bread with lettuce, tomato, onions and tzatziki sauce.", "$11.95"),
        ("Falafel Pita", None, "This vegetarian/vegan delight is dressed with lettuce, tomato, onion, feta cheese and tziki sauce.", "$11.95"),
        ("Chicken Spinach Artichoke Wrap", None, "Grilled chicken, tomatoes, spinach, artichokes, feta and spinach-artichoke spread wrapped in lavash and grilled.", "$12.95"),
        ("Spinach & Artichoke Wrap", None, "Tomatoes, spinach, artichokes, and feta; all tossed with a creamy cheese sauce and wrapped in toasted lavosh.", "$11.95"),
        ("“J Street” Newburgher", None, "Fully dressed with lettuce, tomato, red pickled onion and creamy chipotle sauce on a Kaiser roll. Add cheddar cheese: $.50.", "$12.95"),
        ("Caprese Burger", None, "Our Angus burger dressed with spinach, tomato, basil, garlic aioli, pesto, feta, and a balsamic reduction.", "$12.95"),
    ]),
    ("Sides", None, None, None, [
        ("Lattice Fries", None, None, "$3.50"),
        ("Greek Potatoes", None, "Served with creamy chipotle sauce.", "$3.50"),
        ("Yucca Fries", None, "A South American and Caribbean staple made from the cassava root.", "$4.50"),
        ("Asian Napa Slaw", None, "Thinly-sliced ribbons of Napa and red cabbage tossed in our special sauce, scallions and toasted almonds.", "$3.75"),
    ]),
]

SALAT_HINWEIS = (
    "<p class=\"hinweis\"><strong>Handmade dressings:</strong> Ranch, Honey Mustard, Parmesan Peppercorn, "
    "Sun-dried Tomato Vinaigrette, Asian Vinaigrette.</p>"
    "<p class=\"hinweis\"><strong>Top your salad with:</strong> grilled or fried chicken $2.99 · "
    "grilled or fried shrimp $3.99 · falafels $2.99 · smoked salmon $2.99 · grilled salmon $3.99</p>"
)

DINNER = [
    ("Appetizers", None, "hummus", "Hummus Platter with three kinds of hummus", [
        ("Arazu Shrimp", None, "Panko encrusted butterflied shrimp served with our version of Yum Yum sauce.", "$12.95"),
        ("Cuban Cigars", None, "Hand-crafted eggrolls stuffed with authentic Cuban-style fried beef. Served with a zesty sour cream and a mustard drizzle.", "$10.95"),
        ("Hummus Platter", None, "Enjoy a trendy spin on this authentic staple. Savory pesto hummus, chipotle hummus and our signature original hummus served with a feta topping, fresh vegetables, and grilled pita.", "$10.95"),
        ("Falafel Platter", None, "Authentic old country chickpea recipe served with tzatziki, chipotle sauce, and toasted pita.", "$11.95"),
        ("Spinach Artichoke Dip", None, "Served with grilled pita points.", "$10.95"),
        ("Bruschetta", None, "Grilled crostinis spread with pesto, fresh tomatoes and herbs. Topped with feta cheese and a balsamic drizzle.", "$9.95"),
    ]),
    ("Salads", SALAT_HINWEIS, "gyro-salat", "Greek Gyro Salad", [
        ("Tuscan Grilled Beef Salad", None, "Tender pieces of grilled beef tips, onions, peppers, tomatoes, and red skinned potatoes tossed in Parmesan and served on mixed greens finished with smoked provolone cheese and Caesar dressing.", "$14.95"),
        ("Riverside Bacon Bleu Salad", None, "Mixed greens tossed with our peppercorn Caesar dressing and topped with croutons, sweet red onions, tomatoes, crumbled bleu cheese, and smoked bacon.", "$12.95"),
        ("Greek Gyro Salad", None, "Roasted gyro meat, mixed greens, tomatoes, Kalamata olives, sweet red onions, cucumbers, banana and bell peppers, feta cheese and sundried tomato vinaigrette.", "$14.95"),
        ("Grilled Salmon Salad", None, "Grilled salmon on mixed greens with tomato, red onion, hard boiled egg, feta, and cucumber; served with a tomato basil vinaigrette.", "$17.95"),
        ("This Old Icehouse Salad", None, "Fresh greens tossed with crunchy apples, nuts, raisins and sharp cheddar, all dressed with our handmade honey mustard dressing. Add bacon for $1.50.", "$10.95"),
        ("Greek Salad", None, "Mixed greens, tomatoes, sweet red onions, cucumbers, banana peppers, kalamata olives, feta cheese, and bell peppers with a sundried tomato vinaigrette.", "$12.95"),
    ]),
    ("Soups", None, None, None, [
        ("Moroccan Red Lentil", None, "A wonderful marriage of lentils, chickpeas, herbs, and Middle Eastern spices.", SUPPE_PREIS),
        ("Soup of the Day", None, "Made fresh daily.", SUPPE_PREIS),
    ]),
    ("Dinner Sandwiches or Wraps", None, None, None, [
        ("Gyros Platter", None, "Authentic blend of beef and lamb wrapped in grilled pita bread, lettuce, tomato, onions and tzatziki sauce.", "$15.95"),
        ("Shawarma", None, "Middle Eastern spiced grilled chicken, pickles, onion, tomato, lettuce and garlic aioli wrapped in a pita.", "$15.95"),
        ("“J Street” Newburgher Platter", None, "Fully dressed with lettuce, tomato, red pickled onion and creamy chipotle sauce on a Kaiser roll. Add cheddar cheese: $.50.", "$15.95"),
        ("Caprese Burger Platter", None, "Our Angus burger dressed with spinach, tomato, basil, garlic aioli, pesto, feta, and a balsamic reduction.",
         "$15.45", "Listed online as $15.45, the other platters are $15.95. Is $15.45 correct?"),
        ("Falafel Pita Platter", None, "This vegetarian/vegan delight is dressed with lettuce, tomato, onion, feta cheese and tziki sauce.", "$15.95"),
    ]),
    ("Persian Grill", None, "lamm", "Lamb (Sheesh-leek), grilled French lamb chops", [
        ("Sultani", "fit for a sultan", "A combination featuring our handmade Kubideh and tender pieces of marinated beef.", "$19.95"),
        ("Kubideh", None, "Two skewers of flame broiled minced beef and lamb mixed with Middle Eastern seasonings and grated onions.", "$17.95"),
        ("Lamb", "Sheesh-leek", "Persian-style marinated, grilled French lamb chops.", "$21.95"),
        ("Beef Kebabs", "Chelow-kebob", "Beef tenderloin marinated in a Middle Eastern spice mix and flame-broiled.", "$17.95"),
        ("Chicken Kebob", "Joojeh-kebob", "Tender boneless chicken marinated in Middle Eastern spices and flame broiled to perfection.", "$15.95"),
    ]),
    ("Dinner Entrees", None, "lachs", "Old World Mustard Crusted Salmon", [
        ("Korean Kalbe Ribeye", None, "Ribeye chargrilled and basted with a traditional sweet and savory Korean barbeque sauce, served with caramelized onions, sticky rice, and garlic sauteed green beans with pickled daikon radish.", "$27.95"),
        ("Bistro Steak Medallions", None, "Perfectly grilled, hand-cut medallions of beef, finished with a lovely Dijon, parmesan cream sauce, accented by crumbled bleu cheese and crispy tobacco onions; served over garlic, parmesan mashed potatoes and a beautiful sauteed vegetable medley.", "$18.95"),
        ("Tandoori Butter Chicken", None, "Succulent pieces of chicken in creamy, vibrant yellow curry served with rice and Shirazy Salsa.", "$15.95"),
        ("Polynesian Chicken", None, "Grilled chicken broiled with sweet brown mustard, melted mozzarella cheese, grilled pineapple and topped with pineapple rum glazed bacon. Served with rice and vegetables.", "$16.95"),
        ("Old World Mustard Crusted Salmon", None, "Our whole grain white wine mustard topping brings out the natural goodness of fresh broiled salmon. Served over rice with grilled vegetables.", "$18.95"),
        ("Thai Style Salmon", None, "Basted and grilled in a sweet, spicy red pepper sauce and served over rice with a fresh Thai ribbon salad. Comes with grilled vegetables.", "$17.95"),
    ]),
    ("Sides", None, "reis", "Rice of the day", [
        ("Basmati Rice", None, None, "$3.75"),
        ("Rice of the Day", None, "Gourmet blends of various rice, grains, vegetables, and berries prepared fresh daily.", "$3.75"),
        ("Sauteed Vegetables", None, None, "$3.00"),
        ("Lattice Fries", None, None, "$3.50"),
        ("Greek Potatoes", None, "Served with creamy chipotle sauce.", "$3.50"),
        ("Yucca Fries", None, "A South American and Caribbean staple made from the cassava root.", "$4.50"),
        ("Grilled Tomato Wedges", None, None, "$3.50"),
        ("Asian Napa Slaw", None, "Thinly-sliced ribbons of Napa and red cabbage tossed in our special sauce, scallions and toasted almonds.", "$3.75"),
    ]),
]


# ---------------------------------------------------------------------------
# Bausteine
# ---------------------------------------------------------------------------
def breiten(name):
    """Vorhandene Breiten eines Bildes aus assets/img lesen."""
    w = []
    for f in os.listdir(BILDORDNER):
        m = re.fullmatch(r"%s-(\d+)\.webp" % re.escape(name), f)
        if m:
            w.append(int(m.group(1)))
    if not w:
        raise SystemExit("Bild fehlt: %s (erst bilder.py laufen lassen)" % name)
    return sorted(w)


def bildmasse(name, breite):
    pfad = os.path.join(BILDORDNER, "%s-%d.webp" % (name, breite))
    with open(pfad, "rb") as f:
        kopf = f.read(40)
    # WebP VP8/VP8L/VP8X: Maße aus dem Kopf lesen, ohne Pillow
    art = kopf[12:16]
    if art == b"VP8X":
        b = 1 + int.from_bytes(kopf[24:27], "little")
        h = 1 + int.from_bytes(kopf[27:30], "little")
    elif art == b"VP8 ":
        b = int.from_bytes(kopf[26:28], "little") & 0x3FFF
        h = int.from_bytes(kopf[28:30], "little") & 0x3FFF
    elif art == b"VP8L":
        bits = int.from_bytes(kopf[21:25], "little")
        b = (bits & 0x3FFF) + 1
        h = ((bits >> 14) & 0x3FFF) + 1
    else:
        raise SystemExit("Unbekanntes WebP: %s" % pfad)
    return b, h


def bild(name, alt, sizes, klasse="", vorne=False):
    w = breiten(name)
    srcset = ", ".join("assets/img/%s-%d.webp %dw" % (name, x, x) for x in w)
    b, h = bildmasse(name, w[0])
    extra = ' fetchpriority="high"' if vorne else ""
    k = ' class="%s"' % klasse if klasse else ""
    return ('<img%s src="assets/img/%s-%d.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s>'
            % (k, name, w[0], srcset, sizes, b, h, e(alt), extra))


def zeiten_json():
    return e(json.dumps({str(k): v for k, v in ZEITEN.items()}), quote=True)


def heute_zeile():
    kurz = " · ".join("%s %s" % (t.replace("Monday – Saturday", "Mon – Sat").replace("Sunday", "Sun"), z)
                      for t, z in ZEITEN_KURZ)
    return '<p class="heute" data-heute data-zeiten="%s">%s</p>' % (zeiten_json(), e(kurz))


def zeiten_tabelle():
    zeilen = []
    for tag in [1, 2, 3, 4, 5, 6, 0]:
        frage = ""
        if tag in ZEITEN_FRAGE:
            frage = '<tr class="frage"><td colspan="2"><span class="todo">%s</span></td></tr>' % e(ZEITEN_FRAGE[tag])
        zeilen.append('<tr data-tag="%d"><th scope="row">%s</th><td>%s</td></tr>%s'
                      % (tag, TAGE[tag], e(ZEITEN[tag]), frage))
    return ('<table class="zeiten" data-zeitentabelle><caption class="sr">Opening hours</caption>'
            '<tbody>%s</tbody></table>' % "".join(zeilen))


def knoepfe(hell=False):
    """Die drei Hauptaktionen. hell=True: auf weinroter Fläche."""
    k = "knopf knopf-hell" if hell else "knopf"
    k2 = "knopf knopf-rand-hell" if hell else "knopf knopf-rand"
    return (
        '<div class="knoepfe">'
        '<a class="%s" href="%s">Order carry-out &amp; delivery</a>'
        '<a class="%s" href="%s">Call %s</a>'
        '<a class="%s" href="%s">Get directions</a>'
        '</div>' % (k, e(BETRIEB["bestellen"]), k2, BETRIEB["telefon_link"], e(BETRIEB["telefon"]),
                    k2, e(BETRIEB["route"]))
    )


def adresse_html():
    return '<address>%s<br>%s</address>' % (e(BETRIEB["strasse"]), e(BETRIEB["ort"]))


def kopf(aktiv):
    punkte = []
    for datei, text in SEITEN:
        cur = ' aria-current="page"' if datei == aktiv else ""
        punkte.append('<li><a href="%s.html"%s>%s</a></li>' % (datei, cur, e(text)))
    punkte.append('<li class="nur-handy"><a href="%s">Order online</a></li>' % e(BETRIEB["bestellen"]))
    return (
        '<header class="kopf">'
        '<div class="kopf-innen">'
        '<a class="marke" href="index.html" aria-label="Arazu, home"><span>Arazu</span></a>'
        '<button class="menue-knopf" type="button" aria-expanded="false" aria-controls="menu">'
        '<span class="sr">Open navigation</span>'
        '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><path class="strich-a" d="M3 7h18"/><path class="strich-b" d="M3 12h18"/><path class="strich-c" d="M3 17h18"/></svg>'
        '</button>'
        '<nav class="navigation" aria-label="Main">'
        '<ul id="menu">%s</ul>'
        '</nav>'
        '<div class="kopf-aktionen">'
        '<a class="kopf-tel" href="%s">%s</a>'
        '<a class="knopf knopf-klein" href="%s">Order online</a>'
        '</div>'
        '</div>'
        '</header>' % ("".join(punkte), BETRIEB["telefon_link"], e(BETRIEB["telefon"]), e(BETRIEB["bestellen"]))
    )


def fuss():
    return (
        '<footer class="fuss">'
        '<div class="rahmen fuss-raster">'
        '<div><p class="fuss-marke">Arazu</p><p class="fuss-satz">%s.</p></div>'
        '<div><h2 class="fuss-titel">Visit</h2>%s<p><a href="%s">Get directions</a></p></div>'
        '<div><h2 class="fuss-titel">Hours</h2><p>%s</p></div>'
        '<div><h2 class="fuss-titel">Contact</h2><p><a href="%s">%s</a><br><a href="mailto:%s">%s</a></p>'
        '<p><a href="%s">Instagram</a> · <a href="%s">Facebook</a></p></div>'
        '</div>'
        '<div class="rahmen fuss-unten"><p>© Cafe Arazu, Newburgh, Indiana</p>'
        '<p><a href="legal.html#privacy">Privacy</a> · <a href="legal.html#terms">Terms</a></p></div>'
        '</footer>' % (
            e(BETRIEB["leitsatz"]), adresse_html(), e(BETRIEB["route"]),
            "<br>".join("%s<br>%s" % (e(t), e(z)) for t, z in ZEITEN_KURZ),
            BETRIEB["telefon_link"], e(BETRIEB["telefon"]), BETRIEB["mail"], e(BETRIEB["mail"]),
            e(BETRIEB["instagram"]), e(BETRIEB["facebook"]))
    )


def schnellleiste():
    return (
        '<nav class="schnell" aria-label="Quick actions">'
        '<a href="%s">Call</a><a href="%s">Order</a><a href="%s">Directions</a>'
        '</nav>' % (BETRIEB["telefon_link"], e(BETRIEB["bestellen"]), e(BETRIEB["route"]))
    )


def seite(datei, titel, beschreibung, inhalt, koerper_klasse=""):
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>%s</title>\n'
        '<meta name="description" content="%s">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<meta name="theme-color" content="#7C2A40">\n'
        '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
        '<link rel="stylesheet" href="assets/site.css">\n'
        '<script src="assets/site.js" defer></script>\n'
        '</head>\n<body class="%s">\n'
        '<a class="sprung" href="#inhalt">Skip to content</a>\n'
        '<div class="entwurf" role="note"><p><strong>Design draft</strong> for Cafe Arazu by ORDÉ, '
        'not the live website. <span class="gelb-muster">Yellow notes</span> mark details we still need to confirm.</p></div>\n'
        '%s\n<main id="inhalt">\n%s\n</main>\n%s\n%s\n</body>\n</html>\n'
        % (e(titel), e(beschreibung), ("seite-%s %s" % (datei, koerper_klasse)).strip(),
           kopf(datei), inhalt, fuss(), schnellleiste())
    )


# ---------------------------------------------------------------------------
# Seiten
# ---------------------------------------------------------------------------
def startseite():
    grill = [g for g in DINNER if g[0] == "Persian Grill"][0][4]
    grill_liste = "".join(gericht(*g) for g in grill)
    inhalt = (
        # Kopf: geteilt, links Weinrot, rechts der Tisch
        '<section class="auftakt" aria-labelledby="titel">'
        '<div class="auftakt-text">'
        '<h1 id="titel">%s</h1>'
        '<p class="lage">Cafe Arazu and Barazu<br>%s, %s</p>'
        '%s%s'
        '</div>'
        '<div class="auftakt-bild">%s</div>'
        '</section>'
        # Gespräch
        '<section class="abschnitt gespraech">'
        '<div class="rahmen gespraech-raster">'
        '<div class="gespraech-text">'
        '<h2>Sit back, enjoy a glass of wine, and indulge in the lost art of conversation.</h2>'
        '<p>Through food, we discover that we are more alike than we are different. A good meal holds the unique '
        'power to unify different cultures, faiths, and ethnicities. After all, sharing food is one of the '
        'world’s oldest traditions.</p>'
        '<p><a class="pfeil" href="menu.html">See the lunch and dinner menu</a></p>'
        '</div>'
        '<figure class="bogen">%s<figcaption>Hummus Platter: pesto, chipotle and the original.</figcaption></figure>'
        '</div>'
        '</section>'
        # Barazu
        '<section class="abschnitt barazu-band" aria-labelledby="bar-titel">'
        '<div class="rahmen bar-raster">'
        '<figure class="bogen">%s</figure>'
        '<div>'
        '<h2 id="bar-titel">Barazu</h2>'
        '<p class="gross">The bar at Cafe Arazu. A glass of wine, a cocktail, and time to talk.</p>'
        '<p><a class="knopf knopf-rand-hell" href="barazu.html">About Barazu</a></p>'
        '</div>'
        '</div>'
        '</section>'
        # Persischer Grill
        '<section class="abschnitt grill" aria-labelledby="grill-titel">'
        '<div class="rahmen grill-raster">'
        '<div class="grill-kopf">'
        '<h2 id="grill-titel">From the Persian grill</h2>'
        '<p>On the dinner menu: skewers and chops, marinated in Middle Eastern spices and flame-broiled.</p>'
        '<p><a class="knopf knopf-rand" href="menu.html#dinner">Full dinner menu</a></p>'
        '%s'
        '</div>'
        '<ul class="karte">%s</ul>'
        '</div>'
        '</section>'
    ) % (
        e(BETRIEB["leitsatz"]), e(BETRIEB["strasse"]), e(BETRIEB["ort_lang"]),
        heute_zeile(), knoepfe(hell=True),
        bild("tisch", "A table at Cafe Arazu: red wine, a cocktail, Cuban Cigars, shrimp and a kebab plate on a patterned tablecloth",
             "(min-width: 900px) 50vw, 100vw", vorne=True),
        bild("hummus", "Hummus Platter: pesto, chipotle and original hummus with feta, fresh vegetables and grilled pita",
             "(min-width: 900px) 34vw, 90vw"),
        bild("bar", "A glass of red wine and a pale violet cocktail on the table at Arazu",
             "(min-width: 900px) 30vw, 90vw"),
        bild("kubideh", "Two skewers of Kubideh on rice", "(min-width: 900px) 36vw, 100vw", klasse="grill-bild"),
        grill_liste,
    )
    return seite("index", "Cafe Arazu & Barazu | Newburgh, Indiana",
                 "Cafe Arazu and the bar Barazu at 17 West Jennings Street in Newburgh, Indiana. Lunch, dinner, "
                 "Persian grill, carry-out and delivery. Open Monday to Saturday 11 am to 9 pm, Sunday 10 am to 3 pm.",
                 inhalt)


def gericht(name, unter, text, preis, frage=None):
    return (
        '<li class="gericht">'
        '<div class="zeile"><h4>%s</h4><span class="punkte" aria-hidden="true"></span><span class="preis">%s</span></div>'
        '%s%s%s'
        '</li>' % (
            e(name), "<br>".join(e(x) for x in preis.split(" · ")),
            '<p class="unter">%s</p>' % e(unter) if unter else "",
            '<p class="text">%s</p>' % e(text) if text else "",
            '<p class="todo frage-preis">%s</p>' % e(frage) if frage else "",
        )
    )


def gang(gid, titel, hinweis, bildname, bildtext, gerichte):
    b = ""
    if bildname:
        b = '<figure class="gang-bild">%s<figcaption>%s</figcaption></figure>' % (
            bild(bildname, bildtext, "(min-width: 900px) 30vw, 100vw"), e(bildtext))
    return (
        '<section class="gang" aria-labelledby="%s">'
        '<div class="gang-seite"><h3 id="%s">%s</h3>%s</div>'
        '<div class="gang-liste">%s<ul class="karte">%s</ul></div>'
        '</section>' % (gid, gid, e(titel), b, hinweis or "", "".join(gericht(*g) for g in gerichte))
    )


def menueseite():
    def teil(kennung, titel, gaenge, zusatz):
        g = "".join(gang("%s-%d" % (kennung, i), *x) for i, x in enumerate(gaenge, 1))
        return ('<section class="mahlzeit" id="%s" aria-labelledby="%s-titel">'
                '<div class="rahmen"><h2 id="%s-titel" class="mahlzeit-titel">%s</h2>%s%s</div></section>'
                % (kennung, kennung, kennung, titel, zusatz, g))

    inhalt = (
        '<section class="seitenkopf">'
        '<div class="rahmen seitenkopf-raster">'
        '<div><h1>Menu</h1>'
        '<p class="gross">Lunch and dinner at Cafe Arazu, from hummus and Cuban Cigars to the Persian grill.</p></div>'
        '<div class="seitenkopf-aktion">'
        '<p><a class="knopf" href="%s">Order carry-out &amp; delivery</a></p>'
        '<p class="todo">When does the lunch menu end and dinner begin?</p>'
        '<p class="todo">Sunday 10:00 am – 3:00 pm: is there a brunch menu? Please send it and we add it here.</p>'
        '</div>'
        '</div>'
        '</section>'
        '<nav class="reiter" aria-label="Menu sections">'
        '<div class="rahmen"><a href="#lunch" class="aktiv">Lunch</a><a href="#dinner">Dinner</a></div>'
        '</nav>'
        '%s%s'
    ) % (
        e(BETRIEB["bestellen"]),
        teil("lunch", "Lunch", LUNCH, ""),
        teil("dinner", "Dinner", DINNER, ""),
    )
    return seite("menu", "Menu: lunch & dinner | Cafe Arazu, Newburgh",
                 "The full lunch and dinner menu of Cafe Arazu in Newburgh, Indiana: appetizers, salads, soups, "
                 "sandwiches, Persian grill and dinner entrees, with prices.",
                 inhalt)


def barseite():
    inhalt = (
        '<section class="bar-kopf">'
        '<div class="rahmen bar-kopf-raster">'
        '<div>'
        '<h1>Barazu</h1>'
        '<p class="gross">The bar at Cafe Arazu, %s. A glass of wine, a cocktail, and the lost art of conversation.</p>'
        '<p class="knoepfe"><a class="knopf knopf-hell" href="menu.html">See the food menu</a>'
        '<a class="knopf knopf-rand-hell" href="%s">Call %s</a></p>'
        '</div>'
        '<figure class="bogen">%s</figure>'
        '</div>'
        '</section>'
        '<section class="abschnitt bar-fragen" aria-labelledby="fragen-titel">'
        '<div class="rahmen schmal">'
        '<h2 id="fragen-titel">What this page still needs</h2>'
        '<p>This page is ready for Barazu’s own details. We need a few things from you:</p>'
        '<ul class="fragen">'
        '<li><span class="todo">Where is Barazu: a room inside Cafe Arazu, or its own space with its own entrance?</span></li>'
        '<li><span class="todo">Bar hours, if they differ from the kitchen hours.</span></li>'
        '<li><span class="todo">Drink list with prices: wines by the glass and bottle, cocktails, beer.</span></li>'
        '<li><span class="todo">Happy hour, live music or events? A local article mentions live music on the lower patio in summer. Still current?</span></li>'
        '<li><span class="todo">Two or three photos of the bar and the drinks.</span></li>'
        '</ul>'
        '</div>'
        '</section>'
    ) % (
        e(BETRIEB["strasse"]), BETRIEB["telefon_link"], e(BETRIEB["telefon"]),
        bild("bar", "A glass of red wine and a pale violet cocktail on the table at Arazu",
             "(min-width: 900px) 42vw, 90vw", vorne=True),
    )
    return seite("barazu", "Barazu, the bar at Cafe Arazu | Newburgh, Indiana",
                 "Barazu is the bar at Cafe Arazu, 17 West Jennings Street in Newburgh, Indiana: wine, cocktails "
                 "and conversation.",
                 inhalt, "flaeche-tief")


def besuchsseite():
    inhalt = (
        '<section class="seitenkopf">'
        '<div class="rahmen seitenkopf-raster">'
        '<div><h1>Location &amp; hours</h1>'
        '<p class="gross">%s, %s.</p></div>'
        '<div class="seitenkopf-aktion">%s</div>'
        '</div>'
        '</section>'
        '<section class="abschnitt besuch-seite">'
        '<div class="rahmen besuch-seite-raster">'
        '<div>'
        '<h2>Hours</h2>%s'
        '</div>'
        '<div>'
        '<h2>Find us</h2>%s'
        '<p><a href="%s">Open in Google Maps</a></p>'
        '<p class="todo">Parking: where should guests park?</p>'
        '<p class="todo">Patio seating: a local article mentions two patios, the larger one pet-friendly. Still correct?</p>'
        '<h2>Contact</h2>'
        '<p><a href="%s">%s</a><br><a href="mailto:%s">%s</a></p>'
        '<p class="todo">Do you take reservations or call-ahead seating for larger groups?</p>'
        '<p><a href="%s">Instagram</a> · <a href="%s">Facebook</a></p>'
        '</div>'
        '</div>'
        '</section>'
        '<section class="abschnitt nachricht" aria-labelledby="nachricht-titel">'
        '<div class="rahmen schmal">'
        '<h2 id="nachricht-titel">Send us a message</h2>'
        '<p>Questions about the menu, a larger group or anything else. If you need an answer today, please call.</p>'
        '<form class="formular" data-demo novalidate>'
        '<p><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required></p>'
        '<p><label for="f-mail">Email</label><input id="f-mail" name="email" type="email" autocomplete="email" required></p>'
        '<p><label for="f-text">Message</label><textarea id="f-text" name="message" rows="5" required></textarea></p>'
        '<p><button class="knopf" type="submit">Send message</button></p>'
        '<p class="klein">In this preview nothing is sent.</p>'
        '<p class="status" role="status" aria-live="polite"></p>'
        '</form>'
        '</div>'
        '</section>'
    ) % (
        e(BETRIEB["strasse"]), e(BETRIEB["ort_lang"]), knoepfe(),
        zeiten_tabelle(),
        adresse_html(), e(BETRIEB["route"]),
        BETRIEB["telefon_link"], e(BETRIEB["telefon"]), BETRIEB["mail"], e(BETRIEB["mail"]),
        e(BETRIEB["instagram"]), e(BETRIEB["facebook"]),
    )
    return seite("visit", "Location & hours | Cafe Arazu, Newburgh, Indiana",
                 "Find Cafe Arazu and Barazu at 17 West Jennings Street, Newburgh, IN 47630. Opening hours, "
                 "phone (812) 842-2200, email and directions.",
                 inhalt)


def rechtsseite():
    inhalt = (
        '<section class="seitenkopf"><div class="rahmen schmal">'
        '<h1>Privacy &amp; terms</h1>'
        '<p class="gross">These texts are written together with Cafe Arazu before the site goes live.</p>'
        '</div></section>'
        '<section class="abschnitt"><div class="rahmen schmal">'
        '<h2 id="privacy">Privacy policy</h2>'
        '<p class="todo">Placeholder. The privacy policy depends on what the final site uses (online ordering, '
        'contact form, statistics). A web designer does not write legal texts, so this one comes from the '
        'restaurant or its advisor before launch.</p>'
        '<p>This preview itself loads nothing from other servers: no tracking, no external fonts, no cookies.</p>'
        '<h2 id="terms">Terms of use</h2>'
        '<p class="todo">Placeholder, for the same reason. Online orders run through the ordering service’s own '
        'terms.</p>'
        '</div></section>'
    )
    return seite("legal", "Privacy & terms | Cafe Arazu",
                 "Privacy policy and terms of use for the Cafe Arazu website: placeholders in this design draft.",
                 inhalt)


def main():
    os.makedirs(os.path.join(ZIEL, "assets"), exist_ok=True)
    for f in ("site.css", "site.js", "favicon.svg"):
        shutil.copy(os.path.join(HIER, "quelle", f), os.path.join(ZIEL, "assets", f))
    seiten = {
        "index.html": startseite(),
        "menu.html": menueseite(),
        "barazu.html": barseite(),
        "visit.html": besuchsseite(),
        "legal.html": rechtsseite(),
    }
    for name, text in seiten.items():
        with open(os.path.join(ZIEL, name), "w", encoding="utf-8") as f:
            f.write(text)
        print("geschrieben: %s (%d KB)" % (name, len(text.encode("utf-8")) // 1024))


if __name__ == "__main__":
    main()
