# -*- coding: utf-8 -*-
"""Baut den Entwurf für Ms. Gilmore's Tea Room & Boutique (Springfield, MO).

Aufruf im Repo-Ordner:  python3 entwuerfe/ms-gilmores/build.py
Ergebnis: demos/entwuerfe/ms-gilmores/*.html, dazu assets/site.css und assets/site.js
(Bilder, Schriften und Favicon liegen schon unter assets/).

Angaben, die mehrfach vorkommen (Adresse, Telefon, Mail, Zeiten), stehen nur hier oben.
Quelle aller Inhalte: msgilmores.com (Stand 13.12.2026), Speisekarte aus den Bildern abgeschrieben.
"""
import html
import os
import shutil
import struct

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HIER))
ZIEL = os.path.join(REPO, "demos", "entwuerfe", "ms-gilmores")
BILDER = os.path.join(ZIEL, "assets", "img")

# ---------------------------------------------------------------- Stammdaten (einmal pflegen)
NAME = "Ms. Gilmore's Tea Room & Boutique"
STRASSE = "211 E. Commercial St."
ORT = "Springfield, MO 65803"
TEL_TEXT = "417.866.7000"
TEL_LINK = "tel:+14178667000"
MAIL = "gilmores@msgilmores.com"
ROUTE = "https://www.google.com/maps/search/?api=1&query=211+E+Commercial+St+Springfield+MO+65803"
INSTAGRAM = "https://www.instagram.com/msgilmores/"
FACEBOOK = "https://www.facebook.com/msgilmorestearoom"

# Zeiten wie auf msgilmores.com: Tea Room und Bäckerei/Boutique getrennt
ZEITEN = {
    "tearoom": {"tue": ["11:00", "14:30"], "wed": ["11:00", "14:30"], "thu": ["11:00", "14:30"],
                "fri": ["11:00", "14:30"], "sat": ["10:30", "15:00"]},
    "bakery": {"tue": ["10:00", "16:00"], "wed": ["10:00", "16:00"], "thu": ["10:00", "16:00"],
               "fri": ["10:00", "16:00"], "sat": ["10:00", "16:00"]},
}
ZEILEN = {
    "tearoom": [("tue wed thu fri", "Tuesday – Friday", "11 am – 2:30 pm"),
                ("sat", "Saturday", "10:30 am – 3 pm"),
                ("sun mon", "Sunday & Monday", "Closed")],
    "bakery": [("tue wed thu fri sat", "Tuesday – Saturday", "10 am – 4 pm"),
               ("sun mon", "Sunday & Monday", "Closed")],
}
TITEL_BEREICH = {"tearoom": "Tea Room", "bakery": "Bakery & Boutique"}

e = html.escape


def todo(text, frage=""):
    t = ' title="%s"' % e(frage) if frage else ""
    return '<mark class="todo"%s>%s</mark>' % (t, text)


ZIER = ('<svg class="zier%s" viewBox="0 0 176 14" aria-hidden="true" focusable="false">'
        '<circle cx="4" cy="7" r="3" fill="currentColor"/><path d="M10 7 L20 2 L30 7 L20 12 Z" fill="currentColor"/>'
        '<path d="M30 7 H146" stroke="currentColor" stroke-width="1.6"/>'
        '<path d="M146 7 L156 2 L166 7 L156 12 Z" fill="currentColor"/><circle cx="172" cy="7" r="3" fill="currentColor"/></svg>')


def zier(mitte=False):
    return ZIER % (" zier--mitte" if mitte else "")


# ---------------------------------------------------------------- Bilder
def webp_groesse(pfad):
    with open(pfad, "rb") as f:
        d = f.read(40)
    art = d[12:16]
    if art == b"VP8X":
        b = 1 + int.from_bytes(d[24:27], "little")
        h = 1 + int.from_bytes(d[27:30], "little")
    elif art == b"VP8 ":
        b, h = struct.unpack("<HH", d[26:30])
        b, h = b & 0x3FFF, h & 0x3FFF
    elif art == b"VP8L":
        bits = int.from_bytes(d[21:25], "little")
        b, h = (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    else:
        raise ValueError(pfad)
    return b, h


def bild(name, alt, sizes="(min-width: 900px) 40vw, 100vw", lazy=True, klasse=""):
    klein = "%s-800.webp" % name
    gross = "%s-1600.webp" % name
    b, h = webp_groesse(os.path.join(BILDER, klein))
    srcset = "assets/img/%s %dw" % (klein, b)
    if os.path.exists(os.path.join(BILDER, gross)):
        gb, _ = webp_groesse(os.path.join(BILDER, gross))
        srcset += ", assets/img/%s %dw" % (gross, gb)
    return ('<img src="assets/img/%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s%s>'
            % (klein, srcset, sizes, b, h, e(alt), ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"',
               ' class="%s"' % klasse if klasse else ""))


# ---------------------------------------------------------------- Rahmen
MENUE = [("index.html", "Home"), ("menu.html", "Tea Room Menu"), ("bakery.html", "Bakery"),
         ("events.html", "Private Parties"), ("boutique.html", "Boutique"), ("gift-cards.html", "Gift Cards"),
         ("contact.html", "Contact")]


def zeiten_json():
    import json
    return json.dumps({"zeitzone": "America/Chicago", "bereiche": ZEITEN})


def zeiten_tabelle(bereich):
    zeilen = "".join('<tr data-tag="%s"><th scope="row">%s</th><td>%s</td></tr>' % (t, a, b)
                     for t, a, b in ZEILEN[bereich])
    return '<table class="zeiten"><caption class="sr">%s hours</caption><tbody>%s</tbody></table>' % (
        TITEL_BEREICH[bereich], zeilen)


def seite(datei, titel, beschreibung, inhalt):
    navi = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == datei else "", t)
                   for h, t in MENUE)
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>%(titel)s</title>
<meta name="description" content="%(beschr)s">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="preload" href="assets/fonts/eb-garamond-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/familjen-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script type="application/json" id="zeiten-daten">%(json)s</script>
<script src="assets/site.js" defer></script>
</head>
<body>
<a class="sr sr-fokus" href="#inhalt">Skip to content</a>
<p class="entwurf" role="note"><strong>Draft</strong> by ORDÉ for Ms. Gilmore's. Not the live website. Yellow marks are details we'd confirm with you.</p>
<header class="kopf">
  <div class="huelle kopf-innen">
    <a class="marke" href="index.html"><img src="assets/img/logo-g.webp" width="360" height="370" alt=""><span>Ms. Gilmore's<small>Tea Room &amp; Boutique</small></span></a>
    <nav class="navi" id="navi" aria-label="Main"><ul>%(navi)s</ul></nav>
    <a class="knopf anruf-kopf" href="%(tel)s">Call %(teltext)s</a>
    <button class="knopf menue-knopf" type="button" aria-expanded="false" aria-controls="navi">Menu</button>
  </div>
</header>
<main id="inhalt">
%(inhalt)s
</main>
<footer class="fuss">
  <div class="huelle">
    <div class="fuss-raster">
      <div>
        <div class="marke-fuss"><img src="assets/img/logo-g.webp" width="360" height="370" alt="" loading="lazy"><h2>Gilmore's</h2></div>
        <p>%(strasse)s<br>%(ort)s</p>
        <p><a href="%(tel)s">%(teltext)s</a><br><a href="mailto:%(mail)s">%(mail)s</a></p>
        <p><a href="%(route)s" rel="noopener">Directions</a></p>
      </div>
      <div>
        <h2>Hours</h2>
        <p><strong>Tea Room</strong><br>Tue – Fri 11 am – 2:30 pm<br>Sat 10:30 am – 3 pm</p>
        <p><strong>Bakery &amp; Boutique</strong><br>Tue – Sat 10 am – 4 pm</p>
      </div>
      <div>
        <h2>Follow along</h2>
        <ul>
          <li><a href="%(insta)s" rel="noopener">Instagram @msgilmores</a></li>
          <li><a href="%(fb)s" rel="noopener">Facebook</a></li>
          <li><a href="contact.html#donations">Donation &amp; sponsorship requests</a></li>
          <li><a href="privacy.html">Privacy policy</a></li>
        </ul>
      </div>
    </div>
    <div class="fuss-unten">
      <p>© Gilmore's Tea Room &amp; Boutique</p>
      <p>Draft by ORDÉ · byorde.com</p>
    </div>
  </div>
</footer>
<nav class="leiste" aria-label="Quick actions"><a href="%(tel)s">Call</a><a href="menu.html">Menu</a><a href="%(route)s" rel="noopener">Directions</a></nav>
</body>
</html>
""" % dict(titel=e(titel), beschr=e(beschreibung), json=zeiten_json(), navi=navi, tel=TEL_LINK, teltext=TEL_TEXT,
           inhalt=inhalt, strasse=STRASSE, ort=ORT, mail=MAIL, route=ROUTE, insta=INSTAGRAM, fb=FACEBOOK)


def seitenkopf(h1, text, bildteil=""):
    rechts = '<div class="bogen-bild">%s</div>' % bildteil if bildteil else ""
    return """<section class="seitenkopf"><div class="huelle seitenkopf-raster">
  <div><h1>%s</h1>%s%s</div>%s
</div></section>""" % (h1, zier(), text, rechts)


def formular(felder, knopf, ident):
    return """<form class="formular" data-demo action="#" id="%s" novalidate>
%s
<p class="formular-hinweis">In the preview nothing is sent.</p>
<button class="knopf" type="submit">%s</button>
<p class="meldung" role="status" aria-live="polite"></p>
</form>""" % (ident, felder, knopf)


def feld(ident, label, art="text", ganz=False, extra=""):
    klasse = ' class="ganz"' if ganz else ""
    if art == "textarea":
        f = '<textarea id="%s" name="%s"%s></textarea>' % (ident, ident, extra)
    else:
        f = '<input type="%s" id="%s" name="%s"%s>' % (art, ident, ident, extra)
    return '<div%s><label for="%s">%s</label>%s</div>' % (klasse, ident, label, f)


NEWSLETTER = '<div class="ganz"><label class="haken"><input type="checkbox" name="news"> I want to get Gilmore\'s Good News by email.</label></div>'


# ---------------------------------------------------------------- Startseite
def startseite():
    heute = "".join('<dt>%s</dt><dd><span class="status" data-status="%s" hidden></span>%s</dd>' % (
        TITEL_BEREICH[b], b, "<br>".join("%s %s" % (a.replace("Tuesday – Friday", "Tue – Fri").replace("Tuesday – Saturday", "Tue – Sat").replace("Saturday", "Sat"), c)
                                       for _, a, c in ZEILEN[b] if c != "Closed")) for b in ("tearoom", "bakery"))
    inhalt = """
<section class="buehne dunkel">
  <div class="huelle buehne-raster">
    <div class="buehne-text">
      <h1><span class="zeile">Ms. Gilmore's</span> <span class="zeile">Tea Room</span> <em class="zeile">&amp; Boutique</em></h1>
      <p class="unterzeile">Where it's always tea time.</p>
      <p>Lunch and a pot of tea, cakes and macarons from our own bakery, and a boutique full of finds, all under one roof at %(strasse)s in Springfield, Missouri.</p>
      <div class="knoepfe">
        <a class="knopf knopf--gold" href="menu.html">See the menu</a>
        <a class="knopf" href="%(tel)s">Call %(teltext)s</a>
      </div>
    </div>
    <div class="bogen-bild">%(bild)s</div>
    <aside class="heute" aria-labelledby="heute-titel">
      <h2 id="heute-titel">Today at Gilmore's</h2>
      <dl>%(heute)s</dl>
      <p class="klein">No reservation needed for lunch. Coming with a large group? Call ahead and we'll get your seats ready.</p>
    </aside>
  </div>
</section>

<section class="abschnitt">
  <div class="huelle zweispaltig">
    <div>
      <p class="gross-kursiv">From elegant to eclectic&hellip;</p>
    </div>
    <div>
      <p>Our tea room and boutique will catch your senses the second you walk through the doors. You'll see the wonderment and uniqueness through the eyes of Ms. Gilmore, and you'll want to come back again and again.</p>
      <p class="leise">Chandeliers under a pressed-tin ceiling, Alice in Wonderland on the menu and a white rabbit with a pocket watch among the gifts. No two corners look alike.</p>
    </div>
  </div>
</section>

<section class="abschnitt nebel" aria-labelledby="tueren-titel">
  <div class="huelle">
    <h2 id="tueren-titel">Three doors, one address</h2>
    %(zier)s
    <div class="tueren">
      <a class="tuer" href="menu.html"><div class="bogen-bild">%(b1)s</div><h3><span>The Tea Room</span></h3><p>Soups, sandwiches, crepes, quiche and 15 hot teas by the pot.</p></a>
      <a class="tuer" href="bakery.html"><div class="bogen-bild">%(b2)s</div><h3><span>The Bakery</span></h3><p>Specialty cakes, macarons, lemon bars and holiday desserts. Custom orders welcome.</p></a>
      <a class="tuer" href="boutique.html"><div class="bogen-bild">%(b3)s</div><h3><span>The Boutique</span></h3><p>Clothing, jewelry, handbags, gifts and plush friends, new items all the time.</p></a>
    </div>
  </div>
</section>

<section class="abschnitt dunkel" aria-labelledby="zeiten-titel">
  <div class="huelle">
    <h2 id="zeiten-titel">Two sets of hours</h2>
    <p class="leise">The tea room serves lunch and tea at set times. The bakery and boutique stay open a little longer.</p>
    <div class="tafel-raster abstand-oben">
      <div class="zeitenblock"><h3>Tea Room</h3><span class="status" data-status="tearoom" hidden></span>%(z1)s</div>
      <div class="zeitenblock"><h3>Bakery &amp; Boutique</h3><span class="status" data-status="bakery" hidden></span>%(z2)s</div>
    </div>
    <p class="abstand-oben">No need to search for parking on C-Street: Gilmore's has reserved parking just around the corner. %(park)s</p>
    <p class="leise klein">%(feiertag)s</p>
  </div>
</section>

<section class="abschnitt">
  <div class="huelle band">
    <div class="bogen-bild">%(b4)s</div>
    <div>
      <h2>Your party, our tea room</h2>
      %(zier)s
      <p>Whatever you're celebrating, Gilmore's has two event rooms, one for up to 30 guests and one for up to 40. Rooms are $75 per hour, with tableware and napkins included. Our vintage hats are yours to wear for the afternoon.</p>
      <ul class="fakten">
        <li><strong>Rooms</strong>Up to 30 or 40 guests</li>
        <li><strong>Packages</strong>For parties of 10 or more</li>
        <li><strong>Start times</strong>10:30 am or 1:30 pm</li>
      </ul>
      <div class="knoepfe"><a class="knopf" href="events.html">See party packages</a></div>
    </div>
  </div>
</section>

<section class="abschnitt nebel">
  <div class="huelle zweispaltig">
    <div>
      <h2>Give a little tea time</h2>
      <p>A Gilmore's gift card works for lunch, the bakery and the boutique. Buy a digital card online in any amount and email it to yourself or straight to the lucky person, or pick up a printed card in the shop.</p>
      <div class="knoepfe"><a class="knopf" href="gift-cards.html">About gift cards</a></div>
    </div>
    <div>
      <h2>Gilmore's Good News</h2>
      <p>New boutique arrivals, holiday desserts and events, by email.</p>
      %(news)s
    </div>
  </div>
</section>
""" % dict(strasse=STRASSE, tel=TEL_LINK, teltext=TEL_TEXT, heute=heute, zier=zier(),
           bild=bild("dining-room", "A guest at a set table in Gilmore's dining room, under chandeliers and a black-and-white patterned wall.", "(min-width: 960px) 26vw, (min-width: 560px) 45vw, 86vw", lazy=False),
           b1=bild("lemon-bar-cup", "A lemon dessert with toasted meringue next to a teacup on a gingham tablecloth.", "(min-width: 760px) 36vw, 100vw"),
           b2=bild("cake-trio", "Three layer cakes in the bakery case: blue, chocolate and pink.", "(min-width: 760px) 28vw, 50vw"),
           b3=bild("shop-floor", "The boutique floor with chandeliers, a pressed-tin ceiling and a Christmas tree.", "(min-width: 760px) 28vw, 50vw"),
           b4=bild("tearoom-window", "One of the event rooms: blue chairs, tall windows and exposed brick.", "(min-width: 820px) 40vw, 100vw"),
           z1=zeiten_tabelle("tearoom"), z2=zeiten_tabelle("bakery"),
           park=todo("Where exactly is it? We'd add the street and a small map.", "The parking map on your contact page has no street name."),
           feiertag=todo("Holiday hours and closed days go here.", "Are you closed on any holidays this season?"),
           news=formular('<div class="ganz"><label for="news-mail">Email</label><input type="email" id="news-mail" name="news-mail" autocomplete="email"></div>', "Sign up", "news"))
    return seite("index.html", "Ms. Gilmore's Tea Room & Boutique · Springfield, MO",
                 "Tea room, bakery and boutique at 211 E. Commercial St. in Springfield, Missouri. Lunch, hot tea by the pot, custom cakes and private parties.",
                 inhalt)


# ---------------------------------------------------------------- Speisekarte (aus den Bildern der alten Seite abgeschrieben)
def gericht(name, text, preis):
    return '<div class="gericht"><h3>%s</h3><p>%s<span class="preis">%s</span></p></div>' % (name, text, preis)


def liste(paare):
    return '<ul class="liste-kurz">%s</ul>' % "".join('<li><span>%s</span><span>%s</span></li>' % p for p in paare)


def bogen(ident, titel, rand, inhalt, notiz=""):
    n = '<p class="bogen-notiz">%s</p>' % notiz if notiz else ""
    return ('<section class="bogen" id="%s" aria-labelledby="%s-t">%s'
            '<h2 id="%s-t">%s</h2>%s%s%s</section>') % (ident, ident, '<span class="rand-schrift" aria-hidden="true">%s</span>' % rand if rand else "", ident, titel, zier(True), n, inhalt)


def speisekarte():
    soups = bogen("soups", "Soups", "Soup &amp; Sandwich Menu",
        gericht("White Queen's Mushroom Soup", "Rave reviews are given about our mushroom soup!", "Cup $3.99 · Bowl $7.99")
        + gericht("Ms. Gilmore's Soup of the Day", "Ask your server about our soup of the day!", "Cup $3.99 · Bowl $7.99")
        + gericht("Kentwood Arms Strawberry", "A chilled blend of strawberries and creamy goodness!", "Shooter $1.99 · Cup $3.99"))
    signature = bogen("sandwiches", "Signature Sandwiches", "",
        gericht("Gilmore's Original Chicken Salad", "Our roasted chicken breast mixed with onions, celery, craisins, pineapple, candied pecans, mayo and spices, served with lettuce on your choice of bread", "$13.99")
        + gericht("Pearl White's Egg Salad", "Chopped hard boiled eggs mixed with onions, mayo and spices, served on your choice of bread", "$12.99")
        + gericht("Frisco Grilled Cheese", "Your choice of buttered bread covered in a blend of provolone, Swiss and cheddar cheese, melted to oozy deliciousness", "$11.99")
        + gericht("Footbridge Grilled Ham &amp; Cheese", "Sliced ham and Swiss cheese with mayo, grilled to perfection on your choice of bread", "$12.99"))
    specialty = bogen("specialty", "Specialty Sandwiches", "",
        gericht("The King's BLT", "Six strips of mouthwatering bacon, fresh tomato slices, crisp lettuce and mayo, served on your choice of bread", "$13.99")
        + gericht("Mad Hatter's Club", "Turkey, bacon, ham, lettuce, tomato, cheese and mayo on three slices of your choice of toasted marble, sourdough or multigrain bread", "$15.99")
        + gericht("White Rabbit's Pesto Chicken", "Sliced warm chicken breast, provolone cheese, tomato, lettuce, mayo, pesto and seasonings on your choice of toasted bread", "$13.99")
        + gericht("Nellie Dunn's Turkey Sandwich", "Sliced turkey, fresh spinach and tomato slices with a layer of our orange and cranberry cream cheese on your choice of bread", "$13.99"))
    supreme = bogen("supreme", "Supreme Sandwiches", "",
        gericht("Cheshire's Monte Cristo", "The Queen of Sandwiches! Turkey, ham and Swiss cheese on sourdough bread, dipped in egg custard, fried to perfection and dusted with powdered sugar. Served with raspberry dipping sauce", "$15.99")
        + gericht("The Humbolt Hot Brown", "This is sure to satisfy a hungry appetite! Sliced turkey on sourdough bread, smothered in warm Mornay sauce and cheese, topped with a tomato slice and bacon", "$14.99")
        + gericht("March Hare's Reuben", "Melt-in-your-mouth corned beef, Swiss cheese, sauerkraut and Thousand Island dressing on marble bread", "$16.99"))
    beilagen = bogen("sides", "Bread &amp; Sides", "",
        '<h3 class="gericht">Bread options</h3><p>Sourdough, marble, everything seasoning, multigrain, croissant, or gluten free (+$1.50)</p><h3 class="gericht" style="margin-top:1.2rem">Sides</h3>'
        '<p>Sandwiches, crepes and quiche come with one side: potato salad, cucumber salad, pasta salad, garden salad, apple sauce or kettle potato chips.</p>'
        + liste([("Swap your side for a cup of soup", "$2.49"), ("Add a cup of soup", "$3.49"), ("Additional sides, à la carte", "$3.49 or $4.99")]))
    salads = bogen("salads", "Salads", "Salad Menu",
        gericht("Gillioz Garden Salad", "A spring lettuce mix with tomatoes, cucumbers, onions and cheddar cheese, topped with our house croutons", "$10.99")
        + gericht("Caterpillar's Green Salad", "A delicious warm bacon vinaigrette on a lettuce blend with sliced mushrooms, onions, Italian cheese and crumbled bacon", "$12.99")
        + gericht("Railroad Cornbread Salad", "A spring lettuce mix, crumbled bacon, tomatoes, onions and shredded cheddar cheese, topped with cornbread croutons", "$13.99")
        + gericht("Red Queen's Strawberry Salad", "This seasonal spinach salad is topped with fresh strawberries, onions, Italian cheese and candied pecans", "$13.99")
        + gericht("Humpty Dumpty Salad", "Our classic chef salad, topped with hard boiled eggs, ham, turkey, bacon, tomatoes, cucumbers, cheddar and Swiss cheeses and finished with our house croutons", "$15.99")
        + '<h3 class="gericht">Add-ons</h3>'
        + liste([("Ham or bacon", "$3.99"), ("Sliced chicken breast", "$4.99"), ("Scoop of chicken salad or egg salad", "$5.99"), ("Scoop of chicken or egg salad, à la carte", "$7.99")])
        + '<p>Ranch, bacon vinaigrette, Italian and creamy raspberry dressings are all made in house.</p>')
    teaparty = bogen("tea-party", "Mad Hatter's Tea Party", "Tea Party",
        gericht("Wonderland's Tea for Two", "You won't mind sharing this tiered tray! Each guest enjoys one of Gilmore's original chicken salad mini croissants, a turkey &amp; cream cheese finger sandwich, fresh fruit, a scone with lemon curd and a mini dessert. Served with your own pot of hot tea!", "$31.99 for two · $15.99 per additional guest")
        + gericht("Young Royal's High Tea", "A heart-shaped peanut butter &amp; jelly or peanut butter &amp; marshmallow fluff sandwich with candy sprinkles, a ham and cheese finger sandwich, chips, fresh fruit, a mini dessert and your choice of a pot of fruit tea or lemonade", "$14.99 (ages 12 and under)")
        + '<p class="kursiv">Remember to book a room for your next event!</p>')
    entree = bogen("entrees", "Combos, Crepes &amp; Quiche", "Entr&eacute;e Menu",
        gericht("Tweedle Dee &amp; Tweedle Dum", "Enjoy two of the following: side item, ½ signature sandwich, cup of soup, slice of quiche", "$14.99")
        + gericht("The Three Sisters", "Enjoy three of the following: side item, ½ signature sandwich, cup of soup, slice of quiche", "$17.99")
        + gericht("Alice's Vegetable Crepe", "A variety of grilled vegetables, Swiss and mozzarella cheese, topped with our mushroom sauce, served with your choice of side dish", "$14.99")
        + gericht("The Looking Glass Crepe", "A classic crepe filled with roasted chicken, caramelized onions, Swiss and mozzarella cheese, topped with our mushroom sauce, served with your choice of side dish", "$15.99")
        + gericht("Freda's Chicken Florentine Crepe", "Roasted chicken, spinach, mushrooms, onions and cheese, wrapped in our delicious crepe and topped with creamy mushroom-cheese sauce, served with your choice of side dish", "$15.99")
        + gericht("Ed V's Quiche", "A generous slice of our freshly baked quiche, served with your choice of side dish", "$15.99"))
    kids = bogen("kids", "Kid's Menu", "Kid's Menu",
        liste([("½ Peanut butter &amp; jelly", "$7.49"), ("½ Grilled cheese", "$7.49"), ("½ Ham &amp; cheese", "$8.49"),
               ("½ Turkey &amp; cheese", "$8.49"), ("½ Chicken salad", "$8.49")])
        + '<p>All sandwiches come with apple sauce and potato chips, on wholegrain or white bread. Mayo or mustard on request. Add a mini strawberry soup for $1.99.</p>')
    desserts = bogen("desserts", "Desserts", "Desserts",
        liste([("Cake slice", "$7.99"), ("Chocolate chip cookies", "$3.99"), ("Sugar cookies", "$3.99"), ("Brownies", "$6.99"),
               ("Ooey gooey bars", "$4.99"), ("Lemon bars", "$7.99"), ("Cheesecake", "$6.99"), ("Macarons", "$3.25"),
               ("Candies", "$3.25"), ("Truffles", "$3.25")])
        + '<p class="kursiv">Ask your server for today\'s flavors!</p>')
    tees = [("Orange Spice", "Ceylon tea with oranges &amp; cinnamon natural oils"),
            ("Herbal Spa / On the Waterfront", "Spearmint &amp; chamomile, caffeine free / mint, ginger &amp; rose"),
            ("Lady Londonderry", "A sweet strawberry, lemon and rose tea"),
            ("Cucumber Melon", "Green tea with a combination of cucumber &amp; ripe honeydew melon"),
            ("Blue Suede Shoes", "A sweet &amp; mild green tea with blue pea flowers &amp; blue cornflower"),
            ("Mango Bay", "An organic black tea blended with delicious mango flavor"),
            ("China Black", "A classic, fresh and smooth"),
            ("Buckingham Palace Garden Party", "Black and green tea with jasmine and cornflower petals"),
            ("Raspberry", "This organic black tea mingles with delicious raspberry"),
            ("Jasmine Orchard", "A green tea married with sweet cherry and jasmine blossoms"),
            ("Night of the Iguana Chocolate Chai", "A warm robust chai with a Belgian chocolate finish"),
            ("Berry Berry", "Berry delicious black tea with blueberry, strawberry and raspberry"),
            ("Mercedes Apple Spice", "Apple flavor with sweet &amp; exotic spices. Caffeine free"),
            ("Royal Pomegranate", "Sweet pomegranate in a green tea base"),
            ("Gilmore's Garden Soiree", "Black tea, orange, apple, rose hips, cherry, bergamot &amp; lemon")]
    tee = bogen("tea", "Hot Teas", "Tea by the Pot",
        "".join('<div class="gericht"><h3>%s</h3><p>%s</p></div>' % t for t in tees), "$3.99 per teapot")
    kalt = bogen("drinks", "Cold Drinks &amp; Coffee", "Beverages",
        gericht("Iced Tea", "Sweet, unsweet, peach or raspberry", "$2.99")
        + gericht("Sodas &amp; Lemonade", "Coke, Diet Coke, Sprite, Dr Pepper, Fanta Orange, lemonade", "$2.99")
        + gericht("Coffee", "Regular blend", "$2.99"))

    sprung = "".join('<li><a href="#%s">%s</a></li>' % p for p in [
        ("soups", "Soups"), ("sandwiches", "Sandwiches"), ("salads", "Salads"), ("tea-party", "Tea Party"),
        ("entrees", "Crepes &amp; Quiche"), ("kids", "Kids"), ("desserts", "Desserts"), ("tea", "Hot Teas"), ("drinks", "Drinks")])
    inhalt = seitenkopf("Tea Room Menu",
        '<p>We know it\'s hard to decide which treat to try first. Either way, you\'ll leave Ms. Gilmore\'s Tea Room with happy taste buds and a full belly.</p>'
        '<p class="klein">%s</p><ul class="sprung">%s</ul>' % (
            todo("Prices as printed on the menu pictures on your current website. Still current?",
                 "The menu on msgilmores.com is a set of photos; we typed it out from those."), sprung),
        bild("lemon-bar", "A lemon dessert with toasted meringue on a floral plate.", "(min-width: 760px) 19rem, 15rem", lazy=False))
    inhalt += """
<div class="tafel">
  <div class="huelle">
    <div class="karte-raster">%s%s%s%s%s%s</div>
  </div>
</div>
<div class="tafel">
  <div class="huelle">
    <div class="tafel-titel"><h2>Tea time, the way it's meant to be</h2>%s<p>Tiered trays for sharing, and 15 hot teas, each served in its own pot.</p></div>
    <div class="karte-raster">%s%s%s%s%s%s</div>
    <p class="karte-hinweis">Want Gilmore's food or sweets for a special occasion? <a href="bakery.html#order">Send a bakery request</a> or <a href="events.html">book a party room</a>.</p>
  </div>
</div>""" % (soups, signature, specialty, supreme, salads, beilagen, zier(True), teaparty, entree, tee, kids, desserts, kalt)
    return seite("menu.html", "Tea Room Menu · Ms. Gilmore's, Springfield MO",
                 "The full tea room menu at Ms. Gilmore's: soups, signature sandwiches, salads, crepes, quiche, the Mad Hatter's Tea Party, desserts and 15 hot teas.",
                 inhalt)


# ---------------------------------------------------------------- Bäckerei
KUCHEN = ["Vanilla", "Chocolate", "Strawberry", "Lemon Raspberry", "Lemon Blueberry", "Chocolate Peanut Butter",
          "Chocolate Raspberry", "Chocolate Salted Caramel", "Almond Joy", "Orange Cream", "Coconut"]


def baeckerei():
    galerie = "".join('<figure>%s<figcaption>%s</figcaption></figure>' % (bild(n, a, "(min-width: 900px) 30vw, (min-width: 560px) 45vw, 100vw"), c) for n, a, c in [
        ("pink-cake", "A pink layer cake with piped rosettes on a cake stand.", "Specialty cakes"),
        ("macarons", "Three macarons, pink, yellow and white with sprinkles, on a ruffled plate.", "Macarons"),
        ("chocolate-cake", "A chocolate cake with a chocolate drip on a silver stand.", "Chocolate cake"),
        ("lemon-meringue", "A lemon dessert topped with toasted meringue, with lemons in the background.", "Lemon desserts"),
        ("cake-slice", "A slice of layer cake with raspberry filling on a white plate.", "Lemon raspberry cake")])
    sorten = ", ".join(KUCHEN)
    felder = (feld("b-vor", "First name", ganz=False, extra=' autocomplete="given-name"') + feld("b-nach", "Last name", extra=' autocomplete="family-name"')
              + feld("b-mail", "Email", "email", extra=' autocomplete="email"') + feld("b-tel", "Phone", "tel", extra=' autocomplete="tel"')
              + feld("b-was", "What would you like to order, and what's the occasion?", "textarea", ganz=True)
              + feld("b-datum", "Pickup date", "date", extra=' aria-describedby="b-hilfe"')
              + '<p class="hilfe ganz" id="b-hilfe">Custom orders need at least 5 business days\' notice.</p>' + NEWSLETTER)
    inhalt = seitenkopf("Gilmore's Bakery",
        '<p>Exceptional treats. From cookies and one-of-a-kind cakes to handmade truffles, our baked goods pair perfectly with a cup of tea. Planning a special occasion or a holiday party? Request a cake or one of Gilmore\'s one-of-a-kind desserts.</p>'
        '<div class="knoepfe"><a class="knopf" href="#order">Request a special order</a></div>',
        bild("cake-trio", "Three layer cakes in the bakery case: blue, chocolate and pink.", "(min-width: 760px) 19rem, 15rem", lazy=False))
    inhalt += """
<section class="abschnitt nebel" aria-labelledby="back-titel">
  <div class="huelle">
    <h2 id="back-titel">Baked here</h2>
    <p class="leise">Specialty cakes, macarons, holiday desserts and lemon bars, plus cookies, brownies and truffles in the case every day the bakery is open.</p>
    <div class="galerie abstand-oben">%(galerie)s</div>
  </div>
</section>
<section class="abschnitt" aria-labelledby="torte-titel">
  <div class="huelle zweispaltig">
    <div>
      <h2 id="torte-titel">10-inch triple-layer cakes</h2>
      %(zier)s
      <p><span class="preis" style="font-size:1.4rem">$85</span></p>
      <p>%(sorten)s.</p>
      <p class="leise">Extra fillings of raspberry, strawberry, blueberry or custard are $10 more. Custom orders need at least 5 business days. Prices are subject to change.</p>
      <p class="klein">%(frage)s</p>
    </div>
    <div class="bogen-bild" style="aspect-ratio:3/3.6">%(bild)s</div>
  </div>
</section>
<section class="abschnitt nebel" id="order" aria-labelledby="order-titel">
  <div class="huelle">
    <h2 id="order-titel">Order request</h2>
    <p>Tell us what you'd like and when you'll pick it up. We'll get back to you to confirm.</p>
    %(form)s
  </div>
</section>""" % dict(galerie=galerie, zier=zier(), sorten=sorten,
                     frage=todo("Your website lists these cakes on the party page. Can guests order them for pickup too?", "Cake options appear only on the event page."),
                     bild=bild("cakes-donuts", "Layer cakes in the bakery case, one topped with frosted donuts.", "(min-width: 820px) 45vw, 100vw"),
                     form=formular(felder, "Send order request", "bakery-form"))
    return seite("bakery.html", "Gilmore's Bakery · Custom Cakes in Springfield, MO",
                 "Specialty cakes, macarons, lemon bars and holiday desserts from Gilmore's Bakery on Commercial Street. Request a custom order with 5 business days' notice.",
                 inhalt)


# ---------------------------------------------------------------- Feiern
PAKETE = [
    ("Premier Package", "$20.99 per guest*", "Parties of 20 or more",
     ["10\" triple-layer cake", "Half sandwiches: chicken salad, turkey wraps or ham wraps (2 per person)", "Garden salad", "Potato chips", "Muffins", "Strawberry shooters (our cold strawberry soup)", "Coffee, iced tea and water"]),
    ("Deluxe Package", "$17.99 per guest*", "",
     ["Half sandwiches: chicken salad, turkey wraps or ham wraps (2 per person)", "Garden salad", "Potato chips", "Muffins", "Strawberry shooters", "Coffee, iced tea and water"]),
    ("Standard Package", "$15.99 per guest*", "",
     ["Half sandwiches: chicken salad, turkey wraps or ham wraps (1 per guest)", "Garden salad", "Potato chips", "Muffins", "Strawberry shooters", "Coffee, iced tea and water"]),
    ("Quiche Package", "$15.99 per guest*", "",
     ["Quiche: ham and cheese, broccoli and cheese, or vegetable", "Garden salad", "Muffins", "Coffee, iced tea and water", "Strawberry shooters can be added for $1.50 per guest"]),
    ("High Tea Package", "$15.99 per guest*", "",
     ["Finger sandwiches: chicken salad, and ham with cranberry spread (2 per guest)", "Muffins", "Mini dessert (1 per guest)", "Hot tea", "Strawberry shooters can be added for $1.50 per guest"]),
    ("Children's Package", "$10.99 per guest*", "",
     ["Half sandwiches: chicken salad, or peanut butter and jelly (1 per guest)", "Potato chips", "Muffins", "Lemonade, iced tea and water"]),
]


def feiern():
    pakete = "".join('<div class="paket"><div><h3>%s</h3><span class="preis">%s</span>%s</div><ul>%s</ul></div>' % (
        n, p, '<p class="leise klein">%s</p>' % z if z else "", "".join("<li>%s</li>" % e(x) for x in l)) for n, p, z, l in PAKETE)
    felder = (feld("e-vor", "First name", extra=' autocomplete="given-name"') + feld("e-nach", "Last name", extra=' autocomplete="family-name"')
              + feld("e-mail", "Email", "email", extra=' autocomplete="email"') + feld("e-tel", "Phone", "tel", extra=' autocomplete="tel"')
              + feld("e-datum", "Requested event date", "date")
              + '<fieldset><legend>Start time</legend><div class="wahl"><label><input type="radio" name="zeit" value="10:30"> 10:30 am</label><label><input type="radio" name="zeit" value="13:30"> 1:30 pm</label></div></fieldset>'
              + feld("e-paket", "Which package are you interested in, and how many guests are you expecting?", "textarea", ganz=True)
              + '<p class="hilfe ganz">If your time is already booked, we\'ll reach out as soon as possible.</p>' + NEWSLETTER)
    inhalt = seitenkopf("Private Parties &amp; Events",
        '<p>It\'s always tea time at Gilmore\'s. Thank you for considering our tea room for your special occasion. Our event coordinator will help you plan a memorable, fun event for you and your guests.</p>'
        '<div class="knoepfe"><a class="knopf" href="#request">Request your date</a><a class="knopf" href="%s">Call %s</a></div>' % (TEL_LINK, TEL_TEXT),
        bild("tearoom-window", "One of the event rooms: blue chairs, tall windows and exposed brick.", "(min-width: 760px) 19rem, 15rem", lazy=False))
    inhalt += """
<section class="abschnitt dunkel" aria-labelledby="raum-titel">
  <div class="huelle zweispaltig">
    <div>
      <h2 id="raum-titel">Two rooms, $75 per hour</h2>
      %(zier)s
      <ul class="fakten"><li><strong>Room one</strong>Seats up to 30</li><li><strong>Room two</strong>Up to 40 guests</li><li><strong>Included</strong>Tableware &amp; napkins</li></ul>
      <p>Both rooms are uniquely decorated, and you're welcome to bring your own decorations to make your event extra special. Your guests are welcome to wear our vintage hats during the party.</p>
    </div>
    <div>
      <h3>Good to know</h3>
      <ul class="punkte">
        <li>Food and dessert packages are for parties of 10 or more. Smaller groups order from the menu at regular prices.</li>
        <li>The minimum charge is based on the number of guests on your guaranteed reservation.</li>
        <li>Changes to your reservation must be made 24 hours before the event.</li>
        <li>An assigned server takes care of your party. An 18%% gratuity is added.</li>
        <li>A deposit is due when you book, the balance on the day of the event.</li>
        <li>Events start at 10:30 am or 1:30 pm.</li>
        <li>Call us Tuesday to Friday, 10 am to 4 pm, to schedule or ask questions.</li>
      </ul>
    </div>
  </div>
</section>
<section class="abschnitt" aria-labelledby="pakete-titel">
  <div class="huelle">
    <h2 id="pakete-titel">Event packages</h2>
    <p class="leise">* Plus tax and 18%% gratuity. Prices are subject to change.</p>
    <div class="pakete abstand-oben">%(pakete)s</div>
    <div class="paket"><div><h3>Add a cake</h3><span class="preis">10" cake $85*</span></div><div><p>%(sorten)s.</p><p class="leise">Additional fillings of raspberry, strawberry, blueberry or custard are $10 more. Custom orders need at least 5 business days.</p></div></div>
  </div>
</section>
<section class="abschnitt nebel" id="request" aria-labelledby="req-titel">
  <div class="huelle">
    <h2 id="req-titel">Request your date</h2>
    <p>Our event coordinator will be in touch within 2 business days to confirm your date and the details of your event.</p>
    %(form)s
  </div>
</section>""" % dict(zier=zier(), pakete=pakete, sorten=", ".join(KUCHEN), form=formular(felder, "Request this date", "event-form"))
    return seite("events.html", "Private Parties & Events · Ms. Gilmore's Tea Room",
                 "Book a private party at Ms. Gilmore's in Springfield, MO: two event rooms for up to 30 or 40 guests, packages from $10.99 per guest, vintage hats included.",
                 inhalt)


# ---------------------------------------------------------------- Boutique
SHOP = [
    ("shop-01", "Graphic T-shirts on a table with a mannequin and a sun hat.", "Graphic tees"),
    ("shop-02", "Rows of crystals and stones in small black gift boxes.", "Crystals"),
    ("shop-03", "A white rabbit figurine holding a pocket watch, among white tulips.", "Home decor"),
    ("shop-04", "Stacks of wrapped soaps in a wooden tray.", "Soaps"),
    ("shop-05", "Quilted handbags with round gold handles in tan, green and silver.", "Handbags"),
    ("shop-06", "Trays of rings and jewelry next to a sign that reads \"Paris is always a good idea\".", "Jewelry"),
    ("shop-07", "Colorful plush animals on a wooden dresser.", "Plush friends"),
    ("shop-08", "A tiered stand full of plush toys under a red heart sign.", "Plush friends"),
    ("shop-09", "A gold tray with floral dishes, a wreath and a tulip tea towel.", "Gifts for the table"),
    ("shop-10", "A \"Be Kind\" T-shirt over a pastel tulle skirt.", "Clothing"),
    ("shop-11", "Pastel handbags and a white bear figurine on a round table.", "Handbags"),
    ("shop-12", "Children's purses, nail polish sets and glitter tumblers on a counter.", "For kids"),
    ("shop-13", "A green cardigan with red mushroom patches and a red crochet hat.", "Clothing"),
    ("shop-14", "Tall black wind chimes on a stand in the shop.", "Wind chimes"),
    ("shop-15", "A white bust beside rows of silver necklaces in a display case.", "Jewelry"),
    ("shop-16", "A coral shirt jacket over a graphic tee and a pink tulle skirt.", "Clothing"),
]


def boutique():
    galerie = "".join('<figure>%s<figcaption>%s</figcaption></figure>' % (bild(n, a, "(min-width: 900px) 30vw, (min-width: 560px) 45vw, 100vw"), c) for n, a, c in SHOP)
    inhalt = seitenkopf("Window Shopping",
        '<p>Take a peek at the new items in Gilmore\'s Boutique: clothing, jewelry, handbags, home decor, gifts and plush friends. And of course, enjoy one of your favorite tea room treats while you\'re here.</p>'
        '<p class="klein">Bakery &amp; Boutique: Tuesday&nbsp;–&nbsp;Saturday, 10&nbsp;am&nbsp;–&nbsp;4&nbsp;pm</p>',
        bild("shop-floor", "The boutique floor with chandeliers, a pressed-tin ceiling and a Christmas tree.", "(min-width: 760px) 19rem, 15rem", lazy=False))
    inhalt += """
<section class="abschnitt nebel" aria-labelledby="neu-titel">
  <div class="huelle">
    <h2 id="neu-titel">On the shelves now</h2>
    <p class="leise">%s</p>
    <div class="galerie abstand-oben">%s</div>
  </div>
</section>""" % (todo("Photos from your website. Send us new ones each season and we'll swap them in.", "Are these items still in the shop?"), galerie)
    return seite("boutique.html", "The Boutique · Ms. Gilmore's, Springfield MO",
                 "A look inside Gilmore's Boutique on Commercial Street: clothing, jewelry, handbags, home decor, gifts and plush toys. Open Tuesday to Saturday, 10 am to 4 pm.",
                 inhalt)


# ---------------------------------------------------------------- Gutscheine
def gutscheine():
    inhalt = seitenkopf("Gift Cards",
        '<p>Give the gift that everyone wants: a gift card to dine or shop at Gilmore\'s.</p>',
        bild("lemon-bar-cup", "A lemon dessert with toasted meringue next to a teacup.", "(min-width: 760px) 19rem, 15rem", lazy=False))
    inhalt += """
<section class="abschnitt nebel">
  <div class="huelle zweispaltig">
    <div>
      <h2>Digital gift card</h2>
      %s
      <p>Buy a digital gift card in any amount and email it to yourself or straight to the recipient. That way they always have it with them, and no more lost gift cards.</p>
      <p><strong>Please bring the copy with the QR code.</strong> We can't accept a receipt.</p>
      <p class="abstand-oben"><span class="knopf todo">Buy a digital gift card</span></p>
      <p class="klein">%s</p>
    </div>
    <div>
      <h2>Printed gift card</h2>
      %s
      <p>Prefer a traditional card you can hold? No problem. Call us and one of our associates will happily complete your purchase over the phone, or visit us in person.</p>
      <div class="knoepfe"><a class="knopf" href="%s">Call %s</a><a class="knopf" href="contact.html">Visit us</a></div>
    </div>
  </div>
</section>""" % (zier(), todo("This button will link to your gift card shop (today: Clover). We didn't rebuild the checkout.",
                              "Keep the Clover gift card page?"), zier(), TEL_LINK, TEL_TEXT)
    return seite("gift-cards.html", "Gift Cards · Ms. Gilmore's Tea Room & Boutique",
                 "Buy a Gilmore's gift card for the tea room, bakery and boutique: digital in any amount by email, or a printed card by phone or in person.",
                 inhalt)


# ---------------------------------------------------------------- Kontakt
def kontakt():
    k_felder = (feld("k-vor", "First name", extra=' autocomplete="given-name"') + feld("k-nach", "Last name", extra=' autocomplete="family-name"')
                + feld("k-mail", "Email", "email", ganz=True, extra=' autocomplete="email"')
                + feld("k-text", "Message", "textarea", ganz=True) + NEWSLETTER)
    d_felder = (feld("d-vor", "First name", extra=' autocomplete="given-name"') + feld("d-nach", "Last name", extra=' autocomplete="family-name"')
                + feld("d-org", "Organization", ganz=True, extra=' autocomplete="organization"')
                + feld("d-mail", "Email", "email", extra=' autocomplete="email"') + feld("d-tel", "Phone", "tel", extra=' autocomplete="tel"')
                + feld("d-was", "What are you requesting?", ganz=True)
                + feld("d-text", "Tell us about your organization, event and request", "textarea", ganz=True))
    inhalt = seitenkopf("Contact &amp; Visit",
        '<p>We would love to answer your questions or hear about your visit to Gilmore\'s.</p>',
        bild("clock", "A large vintage wall clock in the shop, with chandeliers behind it.", "(min-width: 760px) 19rem, 15rem", lazy=False))
    inhalt += """
<section class="abschnitt nebel hell">
  <div class="huelle kontakt-raster">
    <div>
      <address class="adresse">%(strasse)s<br>%(ort)s</address>
      <ul class="kontaktliste">
        <li><strong>Phone</strong> <a href="%(tel)s">%(teltext)s</a></li>
        <li><strong>Email</strong> <a href="mailto:%(mail)s">%(mail)s</a></li>
        <li><strong>Parking</strong> Reserved parking just around the corner, no need to search on C-Street. %(park)s</li>
      </ul>
      <div class="knoepfe"><a class="knopf" href="%(route)s" rel="noopener">Directions</a><a class="knopf" href="%(tel)s">Call</a></div>
      <p class="abstand-oben leise">Reservations are only needed for events. Coming with a large party? Call ahead so we can prepare seating.</p>
    </div>
    <div>
      <h2>Tea Room</h2><span class="status" data-status="tearoom" hidden></span>%(z1)s
      <h2 class="abstand-oben">Bakery &amp; Boutique</h2><span class="status" data-status="bakery" hidden></span>%(z2)s
    </div>
  </div>
</section>
<section class="abschnitt" aria-labelledby="schreib-titel">
  <div class="huelle">
    <h2 id="schreib-titel">Send us a message</h2>
    %(kform)s
  </div>
</section>
<section class="abschnitt nebel" id="donations" aria-labelledby="spende-titel">
  <div class="huelle">
    <h2 id="spende-titel">Donation &amp; sponsorship requests</h2>
    %(zier)s
    <p>We love our community. Ms. Gilmore's actively supports organizations in the Springfield area, with a special focus on the revitalization of downtown and Commercial Street. Please use the form and give as much detail as possible. We are unable to take requests in person.</p>
    %(dform)s
  </div>
</section>""" % dict(strasse=STRASSE, ort=ORT, tel=TEL_LINK, teltext=TEL_TEXT, mail=MAIL, route=ROUTE, zier=zier(),
                     park=todo("Exact location to be added.", "Which lot or street is your reserved parking on?"),
                     z1=zeiten_tabelle("tearoom"), z2=zeiten_tabelle("bakery"),
                     kform=formular(k_felder, "Send message", "kontakt-form"), dform=formular(d_felder, "Send request", "spenden-form"))
    return seite("contact.html", "Contact & Directions · Ms. Gilmore's, Springfield MO",
                 "Ms. Gilmore's Tea Room & Boutique, 211 E. Commercial St., Springfield, MO 65803. Phone 417.866.7000, email gilmores@msgilmores.com, hours and parking.",
                 inhalt)


def datenschutz():
    inhalt = seitenkopf("Privacy Policy",
        '<p>%s</p>' % todo("Your privacy policy goes here. We don't write legal texts: we'll use the one you have today or the one your lawyer provides.",
                           "Please send your current privacy text."))
    return seite("privacy.html", "Privacy Policy · Ms. Gilmore's Tea Room & Boutique",
                 "Privacy policy of Ms. Gilmore's Tea Room & Boutique in Springfield, Missouri. Placeholder in this draft.",
                 inhalt)


def main():
    os.makedirs(ZIEL, exist_ok=True)
    for f in ("site.css", "site.js"):
        shutil.copy(os.path.join(HIER, f), os.path.join(ZIEL, "assets", f))
    seiten = {"index.html": startseite(), "menu.html": speisekarte(), "bakery.html": baeckerei(),
              "events.html": feiern(), "boutique.html": boutique(), "gift-cards.html": gutscheine(),
              "contact.html": kontakt(), "privacy.html": datenschutz()}
    for name, inhalt in seiten.items():
        with open(os.path.join(ZIEL, name), "w", encoding="utf-8") as f:
            f.write(inhalt)
    print("%d Seiten nach %s" % (len(seiten), os.path.relpath(ZIEL, REPO)))


if __name__ == "__main__":
    main()
