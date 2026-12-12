# -*- coding: utf-8 -*-
"""Baut den Entwurf für Jim's Steak House (Peoria, IL).

Aufruf im Repo-Ordner:  python3 entwuerfe/jims-steakhouse/build.py
Ergebnis: demos/entwuerfe/jims-steakhouse/*.html  (assets/ liegt schon dort)

Alle Angaben, die auf mehreren Seiten vorkommen (Adresse, Telefon, Zeiten,
Preis Date Night), stehen genau einmal hier oben.
"""
import html
import os

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "..", "..", "demos", "entwuerfe", "jims-steakhouse")

# ---------------------------------------------------------------- Stammdaten
NAME = "Jim's Steak House"
TEL = "(309) 673-5300"
TEL_LINK = "tel:+13096735300"
MAIL = "jimssteakhouse@gmail.com"
STRASSE = "110 SW Jefferson Ave"
ORT = "Peoria, IL 61602"
ROUTE = "https://www.google.com/maps/search/?api=1&query=Jim%27s+Steak+House+110+SW+Jefferson+Ave+Peoria+IL+61602"
PARKEN = "Parking at the Niagara Parking Garage"
DATE_NIGHT_PREIS = "$74.95"  # bestätigt von Jim's per Mail am 02.12.2026
DATE_NIGHT_INHALT = [
    "a bottle of house wine",
    "bruschetta",
    "two 5 oz filets mignon",
    "potato and salad",
    "Cherries Jubilee for dessert",
]
# Reservations-Seite: Mo–Sa 4–9 pm, So geschlossen. Kontakt-Seite: „Nightly at
# 4PM, please call for closing time“. Widerspruch -> als Platzhalter markiert.
ZEITEN_TEXT = "Monday to Saturday, 4 to 9 pm · Closed Sunday"
ZEITEN_FRAGE = ("Your Reservations page says 4 to 9 pm, Monday to Saturday. "
                "Your Contact page says nightly from 4 pm, call for closing time. Which is right?")

MUSIK = [
    ("Wednesday", "Bonnie at the piano", "7 to 10 pm"),
    ("Thursday", "Ed & Judy", "7 to 10 pm"),
    ("Friday", "Harpist in the dining room, then Ben & Kate", "6 to 8 pm · from 8 pm"),
    ("Saturday", "Harpist in the dining room, then Ed & Judy", "6 to 8 pm · from 8 pm"),
]

STEAKS = [
    ("Filet Mignon", "with artichoke hearts and béarnaise sauce"),
    ("Beef & Blue", "6 oz filet mignon with blue cheese"),
    ("Rib Eye", "also Cajun-style"),
    ("New York Strip", "the Seward Cut, 24 oz"),
    ("Steak and Shrimp", "over seasoned rice, also Cajun-style"),
    ("Medallions of Steak", "au poivre or Diane"),
]

# ---------------------------------------------------------------- Speisekarte
KARTE = [
    ("Appetizers", [
        ("Shrimp Cocktail", ""), ("Shrimp Dijon", ""), ("Avocado Bruschetta", ""),
        ("Steak Bruschetta", ""), ("Oysters on the Half Shell", ""), ("Oysters Rockefeller", ""),
        ("Calamari", ""), ("Crab Stuffed Mushrooms", ""),
    ]),
    ("Soups & Salads", [
        ("French Onion", ""), ("Soup du Jour", ""), ("Wedge Salad", ""), ("Greek Salad", ""),
        ("Greek Blackened Salmon Salad", ""),
        ("Romaine Salad", "with raspberry vinaigrette, Parmesan, fresh berries and pecans"),
        ("Jim's Steak Salad", ""), ("Beef & Blue Wedge", ""),
    ]),
    ("Aged Steaks", [
        ("Chopped Sirloin", ""),
        ("Hamburger Steak", "bacon-wrapped, with mushrooms and grilled onions"),
        ("Jim's Pot Roast", "with mashed potatoes and gravy"),
        ("Beef Stroganoff", ""),
        ("Filet Mignon", "with artichoke hearts and béarnaise sauce"),
        ("Beef & Blue", "6 oz filet mignon with blue cheese"),
        ("Rib Eye", ""), ("Cajun Rib Eye", ""), ("New York Strip", ""),
        ("Seward Cut", "24 oz New York strip"),
        ("Steak and Shrimp", "over seasoned rice"), ("Cajun Steak and Shrimp", ""),
        ("Medallions of Steak au Poivre", ""), ("Medallions of Steak Diane", ""),
        ("5 oz Filet Mignon", ""),
    ]),
    ("Poultry", [
        ("Chicken Marsala", "pan-fried chicken breast in a mushroom Marsala sauce over mashed potatoes"),
    ]),
    ("Lamb & Pork", [
        ("Spring Lamb Chops", "two 10 oz chops"),
        ("Pork Chops", "18 oz, hand-cut, bone-in, over mashed sweet potatoes"),
    ]),
    ("Pasta", [("Fettuccine Alfredo", ""), ("Pasta Bolognese", "")]),
    ("Seafood", [
        ("Australian Lobster Tail", ""), ("Jumbo Sea Scallops", "3 to 4 scallops"),
        ("Atlantic Salmon", ""), ("Alaska King Crab Legs", ""), ("Fresh Fish of the Day", ""),
        ("Cajun Shrimp & Grits", ""),
    ]),
    ("On the side", [
        ("Au Gratin Potatoes", ""), ("Twice Baked Potato", ""), ("Original Garlic Bread", ""),
        ("Sautéed Mushrooms", ""), ("Mashed Cauliflower", ""),
    ]),
]
BEILAGEN = ("Entrées come with a baked potato, rice oregano or green beans, and a garden salad "
            "or the soup of the day. Dressings: red wine vinaigrette, 1000 Island, ranch, honey "
            "mustard, French, Jim's, Brittany, blue cheese, creamy garlic.")

WEIN_GLAS = [
    ("White", [
        ("Leonard Kreusch Riesling", "Mosel, Germany", "10.00", "30.00"),
        ("Stefano Christiania Pinot Grigio", "Alto Adige, Italy", "12.00", "36.00"),
        ("Michele Chiarlo Gavi", "Italy", "14.00", "48.00"),
        ("Infamous Goose Sauvignon Blanc", "Marlborough, New Zealand", "12.00", "36.00"),
        ("Louis Jadot Steel Chardonnay", "Burgundy, France", "12.00", "36.00"),
        ("Harken Chardonnay", "California", "10.00", "30.00"),
    ]),
    ("Sparkling, rosé & blush", [
        ("Michele Chiarlo Moscato", "Piedmont, Italy", "13.50", "41.00"),
        ("Veuve du Vernay Sparkling Rosé", "France", "9.00", ""),
        ("La Marca Prosecco", "Veneto, Italy", "9.00", ""),
        ("Salmon Creek White Zinfandel", "California", "10.00", ""),
        ("Sonoma-Cutrer Rosé", "Sonoma, California", "13.00", "42.00"),
    ]),
    ("Red", [
        ("Elouan Pinot Noir", "Oregon", "12.00", "36.00"),
        ("Resplendent Pinot Noir", "Oregon", "12.00", "36.00"),
        ("Opolo Red Blend", "Paso Robles, California", "15.00", "45.00"),
        ("Don Miguel Gascón Malbec", "Mendoza, Argentina", "10.00", "30.00"),
        ("St. Francis Merlot", "Sonoma, California", "12.00", "36.00"),
        ("Greenwing Cabernet Sauvignon", "Columbia Valley, Washington", "12.00", "36.00"),
        ("Daou Cabernet Sauvignon", "Paso Robles, California", "15.00", "45.00"),
        ("Quilt Cabernet Sauvignon", "Napa Valley, California", "20.00", "60.00"),
    ]),
]
WEIN_FLASCHE = [
    ("Whites", [
        ("Duckhorn Chardonnay", "Napa Valley", "66"), ("Jacques Dumont Sancerre", "Loire Valley", "69"),
        ("Louis Jadot Pouilly-Fuissé", "France", "44"), ("Davis Bynum Chardonnay", "Sonoma", "45"),
        ("Cakebread Chardonnay", "Napa", "90"),
    ]),
    ("Light-bodied reds", [
        ("Louis Jadot Beaujolais-Villages", "France", "30"), ("Gabbiano Chianti DOCG", "Italy", "30"),
        ("Four Graces Pinot Noir", "Oregon", "51"), ("Goldeneye Anderson Valley Pinot Noir", "California", "75"),
        ("Belle Glos Dairyman Pinot Noir", "California", "60"),
        ("Rodney Strong Russian River Valley Pinot Noir", "Sonoma", "50"),
        ("Louis Jadot Gevrey-Chambertin", "Burgundy", "165"),
        ("Château La Nerthe Châteauneuf-du-Pape", "France", "140"),
    ]),
    ("Medium-bodied reds", [
        ("St. Francis Old Vines Zinfandel", "Sonoma", "38"), ("Stags' Leap Merlot", "Napa", "70"),
        ("Duckhorn Merlot", "Napa Valley", "96"),
        ("Masi Costasera Amarone della Valpolicella Classico", "Italy", "100"),
        ("Trivento Golden Reserve Malbec", "Mendoza", "45"), ("Château de Magnol Bordeaux", "Bordeaux", "45"),
    ]),
    ("Full-bodied reds", [
        ("Penfolds Bin 28 Shiraz", "South Australia", "60"),
        ("Beaulieu Vineyard Cabernet Sauvignon", "Napa", "64"),
        ("Frei Brothers Reserve Cabernet Sauvignon", "Alexander Valley", "42"),
        ("Sterling Cabernet Sauvignon", "Napa", "63"), ("Ghost Pines Cabernet Sauvignon", "North Coast", "44"),
        ("Sequoia Grove Cabernet Sauvignon", "Napa", "100"), ("Louis M. Martini Cabernet Sauvignon", "Napa", "90"),
        ("Rombauer Cabernet Sauvignon", "California", "150"),
        ("Canvasback Cabernet Sauvignon", "Red Mountain, Washington", "57"),
        ("Ferrari-Carano Cabernet Sauvignon", "Sonoma", "45"), ("Perla Terra Barolo", "Italy", "75"),
    ]),
    ("Red blends & Meritage", [
        ("Sella Antica Red Blend", "Tuscany", "32"), ("Opaque Darkness Red Blend", "Paso Robles", "54"),
        ("Orin Swift 8 Years in the Desert", "California", "90"),
        ("Beaulieu Vineyard Tapestry", "Napa", "112"), ("Rodney Strong Symmetry", "Sonoma", "125"),
    ]),
    ("Sparkling", [
        ("Taittinger Brut La Française", "Champagne", "132"), ("Veuve Clicquot Brut", "Champagne", "160"),
        ("Dom Pérignon", "Champagne", "350"), ("Piper Sonoma Brut", "Sonoma", "42"),
        ("Chandon Brut", "California", "60"),
    ]),
    ("Cellar selection", [
        ("Duckhorn Cabernet Sauvignon", "Napa Valley", "142"),
        ("Beaulieu Vineyard Georges de Latour", "Napa Valley", "275"),
        ("Frog's Leap Cabernet Sauvignon", "California", "145"),
        ("Cakebread Cabernet Sauvignon", "Napa Valley", "160"), ("Groth Cabernet Sauvignon", "California", "175"),
        ("Silver Oak Alexander Valley Cabernet Sauvignon", "California", "185"),
        ("Caymus Cabernet Sauvignon", "Napa Valley", "195"), ("Orin Swift Papillon", "California", "175"),
        ("Orin Swift Mercury Head Cabernet Sauvignon", "Napa Valley", "360"),
        ("Cakebread Dancing Bear Cabernet Sauvignon", "Napa Valley", "350"),
        ("Montes Purple Angel Carmenère", "Colchagua, Chile", "225"), ("Stags' Leap Artemis", "Napa Valley", "180"),
    ]),
]
DESSERTWEIN = [
    ("Dry Sack Sherry", "7.00"), ("Harveys Bristol Cream", "7.00"), ("Fonseca Bin 27 Port", "8.00"),
    ("Taylor Fladgate 10 Year Tawny", "8.00"), ("Taylor Fladgate 20 Year Tawny", "16.50"),
]
SPIRITUOSEN = [
    ("Vodka", "Smirnoff (also green apple, raspberry, vanilla), Tito's, Absolut, Pearl Cucumber, Grey Goose, Ketel One (also Citroen, Oranje), Stolichnaya"),
    ("Gin", "Beefeater, Bombay Sapphire, Hendrick's, Tanqueray"),
    ("Bourbon & Tennessee", "Buffalo Trace, Gentleman Jack, Jack Daniel's (also Honey, Single Barrel), Knob Creek, Maker's Mark, Wild Turkey, Woodford Reserve"),
    ("Rye", "Jack Daniel's, Templeton, Town Branch, WhistlePig 10 and 12 Year"),
    ("Cognac & Armagnac", "Rémy V.S.O.P, Larressingle V.S.O.P, Hardy Legend 1863, Hardy V.S. and V.S.O.P, Maison Rouge V.S.O.P"),
    ("Canadian & Irish", "Canadian Club, Crown Royal (also Apple, Bourbon Mash), Seagram's 7, Seagram's VO, Bushmills, Jameson, Tullamore D.E.W."),
    ("Tequila", "Don Julio Blanco and Reposado, Patrón, Cazadores Blanco"),
    ("Single malt", "Balvenie DoubleWood 12, Dalmore 12, Glenfiddich 12, 15 Solera and 18, Glenlivet 12, Oban 14, Talisker Storm, Macallan 12, 15, 18 and Rare Cask"),
    ("Blended Scotch", "Chivas Regal, Johnnie Walker Red, Black and Blue Label"),
    ("Rum", "Bacardi (also Lemon), Captain Morgan Original Spiced, Flor de Caña 4, Mount Gay Eclipse, Myers's Original Dark, Haven Coconut"),
]

HORS = [
    ("Crab Stuffed Mushrooms", "2 pieces", "3.80"), ("Swedish Meatballs", "3 pieces", "3.75"),
    ("Crab Dip with Crackers", "1 serving", "3.25"), ("Calamari", "1 serving, about 2 oz", "3.95"),
    ("Potato Skins", "2 pieces", "3.25"), ("Marinated Chicken Kabobs", "1 piece", "4.25"),
    ("Egg Rolls", "1 piece", "2.50"), ("Water Chestnuts wrapped in Bacon", "2 pieces", "2.50"),
    ("Vegetable & Dill Dip Tray", "1 serving", "3.00"), ("Cheese & Cracker Tray", "1 serving", "3.25"),
    ("Crab Cakes", "2 pieces", "9.00"), ("Tidbits of Filet with roasted red peppers", "1 serving", "6.00"),
    ("Fruit Tray", "1 serving", "3.50"), ("Chocolate Covered Strawberries", "2 pieces", "3.75"),
    ("Chicken Wings, mild", "2 pieces", "4.75"), ("Smoked Salmon", "whole fish", "market price"),
    ("Shrimp Cocktail", "2 pieces", "5.75"), ("Cucumber Rounds with dill cheese", "2 pieces", "2.75"),
    ("Spinach & Artichoke Dip with crackers", "1 serving", "2.95"), ("Silver Dollar Rolls", "1 piece", "4.25"),
]

e = html.escape


def todo(text, frage):
    return '<mark class="todo" title="%s">%s</mark>' % (e(frage), text)


MENUE = [("index.html", "Home"), ("menu.html", "Menu & Wine"), ("banquet-room.html", "Banquet Room")]


def seite(datei, titel, beschreibung, inhalt, koerper_klasse=""):
    nav = "".join(
        '<li><a href="%s"%s>%s</a></li>' % (d, ' aria-current="page"' if d == datei else "", t)
        for d, t in MENUE)
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>%(titel)s</title>
<meta name="description" content="%(beschreibung)s">
<link rel="preload" href="assets/fonts/dm-serif-display-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
</head>
<body class="%(klasse)s">
<a class="skip" href="#inhalt">Skip to content</a>
<p class="entwurf" role="note"><strong>Draft</strong> by ORDÉ for Jim's Steak House. Not the live website. <span class="nur-gross">Yellow marks are details we'd confirm with you.</span></p>
<header class="kopf">
  <a class="marke" href="index.html"><img src="assets/logo-hell.png" width="1201" height="236" alt="Jim's Steak House"></a>
  <button class="menue-knopf" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav aria-label="Main">
    <ul id="menu">%(nav)s</ul>
  </nav>
  <a class="knopf knopf-voll kopf-anruf" href="%(tel_link)s">Call %(tel)s</a>
</header>
<main id="inhalt">
%(inhalt)s
</main>
<footer class="fuss">
  <div class="fuss-raster">
    <div>
      <img class="fuss-logo" src="assets/logo-hell.png" width="1201" height="236" alt="Jim's Steak House">
      <p>%(strasse)s<br>%(ort)s</p>
    </div>
    <div>
      <p><a href="%(tel_link)s">%(tel)s</a><br><a href="mailto:%(mail)s">%(mail)s</a></p>
      <p>%(zeiten)s</p>
    </div>
    <div>
      <p><a href="privacy.html">Privacy Policy</a><br><a href="terms.html">Terms of Use</a></p>
      <p class="klein">Draft by ORDÉ · byorde.com</p>
    </div>
  </div>
</footer>
<nav class="pille" aria-label="Quick actions">
  <a class="knopf knopf-voll" href="%(tel_link)s">Call</a>
  <a class="knopf" href="%(route)s" rel="noopener">Directions</a>
</nav>
<script src="assets/site.js" defer></script>
</body>
</html>
""" % dict(titel=e(titel), beschreibung=e(beschreibung), inhalt=inhalt, nav=nav, klasse=koerper_klasse,
           tel=TEL, tel_link=TEL_LINK, mail=MAIL, strasse=STRASSE, ort=ORT, route=e(ROUTE),
           zeiten=todo(ZEITEN_TEXT, ZEITEN_FRAGE))


def bild(name, alt, groesse="(min-width: 900px) 50vw, 100vw", lazy=True, b=1600, h=1068):
    return ('<img src="assets/img/%s-1600.webp" srcset="assets/img/%s-800.webp 800w, assets/img/%s-1600.webp 1600w" '
            'sizes="%s" width="%d" height="%d" alt="%s"%s>' % (
                name, name, name, groesse, b, h, e(alt), '' if lazy else ' fetchpriority="high"'))


def date_night(klasse=""):
    punkte = "".join("<li>%s</li>" % e(p) for p in DATE_NIGHT_INHALT)
    return """<section class="date-night %s" aria-labelledby="dn">
  <div class="dn-raster">
    <div>
      <p class="dn-tag">Every Friday</p>
      <h2 id="dn">Friday Night Date Night</h2>
      <p class="dn-preis"><span>%s</span> for two</p>
    </div>
    <div>
      <ul class="dn-liste">%s</ul>
      <a class="knopf knopf-voll" href="%s">Call to book a Friday table</a>
    </div>
  </div>
</section>""" % (klasse, DATE_NIGHT_PREIS, punkte, TEL_LINK)


# ---------------------------------------------------------------- Startseite
def startseite():
    steaks = "".join('<li><span class="g">%s</span><span class="b">%s</span></li>' % (e(n), e(b)) for n, b in STEAKS)
    musik = "".join('<li><span class="tag">%s</span><span class="wer">%s</span><span class="zeit">%s</span></li>'
                    % (e(t), e(w), e(z)) for t, w, z in MUSIK)
    return """
<section class="held">
  <div class="held-text">
    <p class="ort">Downtown Peoria · %(strasse)s</p>
    <h1>Dry-aged steaks, a piano at the bar, and a table waiting downtown.</h1>
    <p class="status" data-status>%(zeiten)s</p>
    <div class="knoepfe">
      <a class="knopf knopf-voll" href="%(tel_link)s">Call for a table</a>
      <a class="knopf" href="menu.html">See the menu</a>
    </div>
  </div>
  <figure class="held-bild">%(bild)s</figure>
</section>

%(dn)s

<section class="steaks" aria-labelledby="st">
  <div class="steaks-bild">%(steak)s</div>
  <div class="steaks-text">
    <h2 id="st">The beef is dry-aged, the way it was when Jim's opened.</h2>
    <p>Central Illinois is known for its corn-fed beef. More than half a century ago Jim's built its name on it: dry-aged, a slow and expensive step only a few restaurants take, then cooked with care and plain seasoning.</p>
    <ul class="karte-liste">%(steaks)s</ul>
    <p class="hinweis">Prices change with the beef market, so we give them by phone. Call %(tel)s.</p>
    <a class="pfeil" href="menu.html">The full menu and wine list</a>
  </div>
</section>

<section class="musik" aria-labelledby="mu">
  <div class="musik-text">
    <h2 id="mu">Live music, Wednesday to Saturday</h2>
    <ul class="musik-liste">%(musik)s</ul>
    <p class="hinweis">Players and times can change. Call to hear who's on tonight.</p>
  </div>
  <figure class="musik-bild">%(gitarren)s<figcaption>The guitar wall in the dining room.</figcaption></figure>
</section>

<section class="bankett" aria-labelledby="bk">
  <figure>%(saal)s</figure>
  <div>
    <h2 id="bk">The Renaissance Room, upstairs</h2>
    <p>A private room on the third floor for up to 90 guests, with its own bar and seating arranged the way you need it. Birthdays, rehearsal dinners, company dinners.</p>
    <a class="pfeil" href="banquet-room.html">Room details and hors d'oeuvres</a>
  </div>
</section>

<section class="besuch" aria-labelledby="be">
  <h2 id="be">Find us</h2>
  <div class="besuch-raster">
    <div><h3>Address</h3><p>%(strasse)s<br>%(ort)s<br>%(parken)s</p><a class="pfeil" href="%(route)s" rel="noopener">Open directions</a></div>
    <div><h3>Dinner</h3><p>%(zeiten)s</p></div>
    <div><h3>Reservations</h3><p>By phone: <a href="%(tel_link)s">%(tel)s</a><br>By email, one day ahead: <a href="mailto:%(mail)s">%(mail)s</a></p></div>
  </div>
</section>
""" % dict(strasse=STRASSE, ort=ORT, parken=PARKEN, tel=TEL, tel_link=TEL_LINK, mail=MAIL, route=e(ROUTE),
           zeiten=todo(ZEITEN_TEXT, ZEITEN_FRAGE), dn=date_night(), steaks=steaks, musik=musik,
           bild=bild("speisesaal", "The main dining room at Jim's: wood-panelled walls, brass chandelier, white tablecloths.", lazy=False),
           steak=bild("steak", "A dry-aged steak on a white plate.", "(min-width: 900px) 40vw, 100vw"),
           gitarren=bild("gitarrenwand", "Signed electric guitars and framed photos on the dining room wall.", b=1600, h=1133),
           saal=bild("renaissance-room", "The Renaissance Room with round tables, chandelier and buffet counter."))


# ---------------------------------------------------------------- Speisekarte
def karte():
    teile = []
    for titel, eintraege in KARTE:
        zeilen = "".join('<li><span class="g">%s</span>%s</li>' % (e(n), '<span class="b">%s</span>' % e(b) if b else "")
                         for n, b in eintraege)
        teile.append('<section class="gang"><h2>%s</h2><ul class="karte-liste">%s</ul></section>' % (e(titel), zeilen))
    glas = []
    for titel, weine in WEIN_GLAS:
        z = "".join('<tr><th scope="row">%s<span>%s</span></th><td>%s</td><td>%s</td></tr>' % (e(n), e(h), g, f or "–")
                    for n, h, g, f in weine)
        glas.append('<table class="wein"><caption>%s</caption><thead><tr><th scope="col">Wine</th><th scope="col">Glass</th><th scope="col">Bottle</th></tr></thead><tbody>%s</tbody></table>' % (e(titel), z))
    flasche = []
    for titel, weine in WEIN_FLASCHE:
        z = "".join('<tr><th scope="row">%s<span>%s</span></th><td>%s.00</td></tr>' % (e(n), e(h), p) for n, h, p in weine)
        flasche.append('<table class="wein"><caption>%s</caption><thead><tr><th scope="col">Wine</th><th scope="col">Bottle</th></tr></thead><tbody>%s</tbody></table>' % (e(titel), z))
    dessert = "".join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (e(n), p) for n, p in DESSERTWEIN)
    spirit = "".join("<dt>%s</dt><dd>%s</dd>" % (e(a), e(b)) for a, b in SPIRITUOSEN)
    return """
<section class="karte-kopf">
  <h1>Menu &amp; wine list</h1>
  <p>Prices on the food menu change with the market, so we give them when you call: <a href="%(tel_link)s">%(tel)s</a>.</p>
  <nav class="sprung" aria-label="On this page"><a href="#essen">Dinner</a><a href="#glas">Wine by the glass</a><a href="#flasche">By the bottle</a><a href="#bar">Bar</a></nav>
</section>
<div class="karte" id="essen">%(teile)s
  <p class="beilagen">%(beilagen)s</p>
</div>
%(dn)s
<section class="weinkarte" id="glas" aria-labelledby="wg">
  <h2 id="wg">Wine by the glass</h2>
  <p class="hinweis">Prices in dollars.</p>
  <div class="wein-raster">%(glas)s</div>
</section>
<section class="weinkarte" id="flasche" aria-labelledby="wf">
  <h2 id="wf">By the bottle</h2>
  <div class="wein-raster">%(flasche)s</div>
</section>
<section class="weinkarte" id="bar" aria-labelledby="wb">
  <h2 id="wb">Sherry, port &amp; the bar</h2>
  <div class="wein-raster">
    <table class="wein"><caption>Sherry &amp; port</caption><thead><tr><th scope="col">Glass</th><th scope="col">Price</th></tr></thead><tbody>%(dessert)s</tbody></table>
    <dl class="spirit">%(spirit)s</dl>
  </div>
</section>
""" % dict(tel=TEL, tel_link=TEL_LINK, teile="".join(teile), beilagen=e(BEILAGEN), dn=date_night("dn-hell"),
           glas="".join(glas), flasche="".join(flasche), dessert=dessert, spirit=spirit)


# ---------------------------------------------------------------- Bankett
def bankett():
    z = "".join('<tr><th scope="row">%s<span>%s</span></th><td>%s</td></tr>' % (e(n), e(m), p) for n, m, p in HORS)
    return """
<section class="held held-klein">
  <div class="held-text">
    <p class="ort">Third floor · up to 90 guests</p>
    <h1>The Renaissance Room</h1>
    <p>A private room with its own bar and seating arranged around your evening: birthdays, anniversaries, rehearsal dinners, company dinners and meetings.</p>
    <div class="knoepfe"><a class="knopf knopf-voll" href="%(tel_link)s">Call about a date</a><a class="knopf" href="#anfrage">Send a request</a></div>
  </div>
  <figure class="held-bild">%(bild)s</figure>
</section>
<section class="weinkarte" aria-labelledby="ho">
  <h2 id="ho">Hors d'oeuvres</h2>
  <p class="hinweis">Price per order, in dollars. %(preisfrage)s</p>
  <table class="wein wein-breit"><caption class="sr">Hors d'oeuvres for the Renaissance Room</caption><thead><tr><th scope="col">Dish</th><th scope="col">Price</th></tr></thead><tbody>%(zeilen)s</tbody></table>
</section>
<section class="anfrage" id="anfrage" aria-labelledby="an">
  <h2 id="an">Ask about your date</h2>
  <form data-demo>
    <label>Your name<input name="name" autocomplete="name" required></label>
    <label>Phone or email<input name="kontakt" autocomplete="email" required></label>
    <label>Date<input name="datum" type="date"></label>
    <label>Guests<input name="gaeste" type="number" min="1" max="90" inputmode="numeric"></label>
    <label class="breit">What are you planning?<textarea name="nachricht" rows="4"></textarea></label>
    <button class="knopf knopf-voll" type="submit">Send request</button>
    <p class="demo-hinweis" role="status" aria-live="polite">In this preview nothing is sent.</p>
  </form>
</section>
""" % dict(tel_link=TEL_LINK, zeilen=z,
           preisfrage=todo("These are the prices on your current website. Still correct?",
                           "Your menu page says prices were removed because of inflation; the banquet page still lists these."),
           bild=bild("renaissance-room", "The Renaissance Room with round tables, chandelier and buffet counter.", lazy=False))


def rechtsseite(titel):
    return """
<section class="recht">
  <h1>%s</h1>
  <p>%s</p>
</section>""" % (e(titel), todo("Your own text goes here. We don't write legal texts; we take over the one you use today or the one your lawyer gives you.",
                                 "Please send the current text."))


def main():
    seiten = {
        "index.html": ("Jim's Steak House · Dry-aged steaks in downtown Peoria",
                       "Dry-aged steaks, seafood and live piano music at 110 SW Jefferson Ave, downtown Peoria. Call (309) 673-5300 for a table.",
                       startseite(), "start"),
        "menu.html": ("Menu & Wine List · Jim's Steak House, Peoria",
                      "Aged steaks, seafood, pasta and the full wine list of Jim's Steak House in downtown Peoria.",
                      karte(), "karte-seite"),
        "banquet-room.html": ("Renaissance Room · Private parties at Jim's Steak House",
                              "Private room for up to 90 guests with its own bar, on the third floor of Jim's Steak House in Peoria.",
                              bankett(), ""),
        "privacy.html": ("Privacy Policy · Jim's Steak House", "Privacy policy of Jim's Steak House, Peoria.",
                         rechtsseite("Privacy Policy"), ""),
        "terms.html": ("Terms of Use · Jim's Steak House", "Terms of use of the Jim's Steak House website.",
                       rechtsseite("Terms of Use"), ""),
    }
    for datei, (titel, beschr, inhalt, klasse) in seiten.items():
        with open(os.path.join(ZIEL, datei), "w", encoding="utf-8") as f:
            f.write(seite(datei, titel, beschr, inhalt, klasse))
    print("gebaut:", ", ".join(seiten))


if __name__ == "__main__":
    main()
