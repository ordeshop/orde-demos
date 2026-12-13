# -*- coding: utf-8 -*-
"""Baut den Entwurf für Bea Sweet Treats (Newburgh, IN).

Kopf, Menü, Handy-Leiste, Fuß und alle wiederkehrenden Angaben (Adresse,
Telefon, Mail, Öffnungszeiten) stehen nur hier. Die Inhalte der Seiten
liegen in seiten/*.html, mit Platzhaltern in doppelten geschweiften Klammern.

Aufruf (im Repo-Ordner):
    python3 entwuerfe/bea-sweet-treats/build.py

Ergebnis: demos/entwuerfe/bea-sweet-treats/*.html
Bilder vorher mit bilder.py erzeugen (legt assets/bilder/masse.json an).
"""
import html
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HIER))
ZIEL = os.path.join(REPO, "demos", "entwuerfe", "bea-sweet-treats")

# ---------------------------------------------------------------------------
# Angaben des Betriebs: nur hier pflegen (Quellen in der README)
# ---------------------------------------------------------------------------
NAME = "Bea Sweet Treats"
TEL = "(812) 454-7728"
TEL_LINK = "tel:+18124547728"
MAIL = "beasweettreats.orders@gmail.com"
STRASSE = "4111 Merchant Dr."
ORT = "Newburgh, IN 47630"
ROUTE = "https://www.google.com/maps/search/?api=1&query=Bea+Sweet+Treats+4111+Merchant+Dr+Newburgh+IN+47630"
FACEBOOK = "https://facebook.com/beasweettreats812"
INSTAGRAM = "https://instagram.com/beasweettreats/"
ZAHLUNG = "Visa, Mastercard, Discover, American Express, cash and checks"

# Öffnungszeiten, Wochentag 0 = Sonntag; Minuten ab Mitternacht (Ortszeit Newburgh, Central Time)
ZEITEN = {
    0: None,
    1: None,
    2: (9 * 60, 17 * 60),
    3: (9 * 60, 17 * 60),
    4: (7 * 60, 17 * 60),
    5: (7 * 60, 18 * 60),
    6: (8 * 60, 14 * 60),
}
# Anzeige in Zeilen wie auf der bestehenden Seite (Tage zusammengefasst)
ZEITEN_ZEILEN = [
    ("Monday", "Closed", "1"),
    ("Tuesday – Wednesday", "9:00 am – 5:00 pm", "2,3"),
    ("Thursday", "7:00 am – 5:00 pm", "4"),
    ("Friday", "7:00 am – 6:00 pm", "5"),
    ("Saturday", "8:00 am – 2:00 pm", "6"),
    ("Sunday", "Closed", "0"),
]

# Hauptmenü: Reihenfolge auch für das PDF (pdf-erzeugen.py liest id="menu")
MENUE = [
    ("index", "Home"),
    ("cakes", "Cakes"),
    ("weddings", "Weddings"),
    ("order", "Order"),
    ("catering", "Catering"),
    ("events", "Events"),
    ("about", "About & Contact"),
]
SEITEN = ["index", "cakes", "weddings", "order", "catering", "events", "about", "privacy", "terms"]

# ---------------------------------------------------------------------------

ICON = {
    "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h3.5l1.8 4.6-2.3 1.5a11 11 0 0 0 6 6l1.5-2.3L20 14.5V18a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "auftrag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 21V11h14v10M3 11h18M8 11V8a4 4 0 0 1 8 0v3M12 15v2"/></svg>',
    "route": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "menue": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
}


def masse_laden():
    pfad = os.path.join(ZIEL, "assets", "bilder", "masse.json")
    if not os.path.exists(pfad):
        print("Erst bilder.py laufen lassen (masse.json fehlt).")
        sys.exit(1)
    return json.load(open(pfad, encoding="utf-8"))


MASSE = masse_laden()


def bild(name, alt, sizes="(min-width: 900px) 50vw, 100vw", zusatz=""):
    m = MASSE[name]
    breiten = m["breiten"]
    w, h = m["verhaeltnis"]
    klein = breiten[0]
    srcset = ", ".join("assets/bilder/%s-%d.webp %dw" % (name, b, b) for b in breiten)
    return ('<img src="assets/bilder/%s-%d.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s"%s>'
            % (name, klein, srcset, sizes, klein, round(h * klein / w), html.escape(alt, quote=True), zusatz))


def zeiten_tabelle(klasse="tabelle"):
    zeilen = "".join('<tr data-tag="%s"><th scope="row">%s</th><td class="zahl">%s</td></tr>' % (t, d, z)
                     for d, z, t in ZEITEN_ZEILEN)
    return '<table class="%s"><caption class="sr">Store hours</caption><tbody>%s</tbody></table>' % (klasse, zeilen)


def status():
    return ('<p class="status" data-status data-offen=""><span class="punkt" aria-hidden="true"></span>'
            '<span class="status-text">Open Tuesday – Saturday</span></p>')


ERSETZEN = {
    "tel": TEL,
    "tel_link": TEL_LINK,
    "mail": MAIL,
    "strasse": STRASSE,
    "ort": ORT,
    "route": ROUTE,
    "facebook": FACEBOOK,
    "instagram": INSTAGRAM,
    "zahlung": ZAHLUNG,
    "zeiten": zeiten_tabelle(),
    "status": status(),
    "icon_tel": ICON["tel"],
    "icon_auftrag": ICON["auftrag"],
    "icon_route": ICON["route"],
    "demo_satz": '<p class="vorschau-satz">In this preview nothing is sent.</p>',
}


def fuellen(text):
    def bild_ersetzen(m):
        name, alt, sizes, prio = m.group(2), m.group(3), m.group(4), m.group(1) == "!"
        zusatz = ' fetchpriority="high"' if prio else ""
        return bild(name, alt, sizes or "(min-width: 900px) 50vw, 100vw", zusatz)
    text = re.sub(r'\{\{bild(!?) ([\w-]+) "([^"]*)"(?: "([^"]*)")?\}\}', bild_ersetzen, text)

    def wert(m):
        k = m.group(1)
        if k not in ERSETZEN:
            raise KeyError("Unbekannter Platzhalter {{%s}}" % k)
        return ERSETZEN[k]
    return re.sub(r"\{\{(\w+)\}\}", wert, text)


def kopf(seite, titel, beschreibung):
    links = "".join('<li><a href="%s.html"%s>%s</a></li>'
                    % (s, ' aria-current="page"' if s == seite else "", t) for s, t in MENUE)
    zeiten_json = json.dumps({str(k): (list(v) if v else None) for k, v in ZEITEN.items()})
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(titel)s</title>
<meta name="description" content="%(beschreibung)s">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#4a6b72">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="stylesheet" href="assets/fonts/schriften.css">
<link rel="stylesheet" href="assets/site.css">
<script type="application/json" id="zeiten-daten">%(zeiten)s</script>
<script src="assets/site.js" defer></script>
</head>
<body>
<a class="sr sr-fokus" href="#inhalt">Skip to content</a>
<div class="entwurf" role="note"><strong>Design draft</strong> by ORDÉ for %(name)s · not the live website · <span class="gelb-muster">yellow notes</span> mark details to confirm</div>
<header class="kopf">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="%(name)s, home">%(logo)s</a>
    <nav class="nav" aria-label="Main"><ul id="menu">%(links)s</ul></nav>
    <a class="knopf haupt anruf" href="%(tel_link)s">%(icon_tel)s Call %(tel)s</a>
    <button class="menue-knopf" type="button" aria-expanded="false" aria-controls="drawer">%(icon_menue)s Menu</button>
  </div>
</header>
<div class="drawer" id="drawer" aria-hidden="true" inert>
  <div class="drawer-kopf"><span>%(name)s</span><button class="zu-knopf" type="button">Close</button></div>
  <nav aria-label="Main (mobile)"><ul>%(links)s</ul></nav>
  <div class="drawer-kontakt">
    <a class="knopf haupt" href="%(tel_link)s">%(icon_tel)s Call %(tel)s</a>
    <a href="mailto:%(mail)s">%(mail)s</a>
    <span>%(strasse)s, %(ort)s</span>
  </div>
</div>
<main id="inhalt">
""" % {
        "titel": html.escape(titel), "beschreibung": html.escape(beschreibung, quote=True), "zeiten": zeiten_json,
        "name": NAME, "links": links, "tel": TEL, "tel_link": TEL_LINK, "mail": MAIL, "strasse": STRASSE,
        "ort": ORT, "icon_tel": ICON["tel"], "icon_menue": ICON["menue"],
        "logo": bild("logo", "Bea Sweet Treats", "8rem"),
    }


def fuss():
    links = " ".join('<a href="%s.html">%s</a>' % (s, t) for s, t in MENUE[1:])
    return """</main>
<footer class="fuss">
  <div class="wrap">
    <h2>Come by the bakery</h2>
    <div class="fuss-raster">
      <div>
        <h3>Store hours</h3>
        %(zeiten)s
      </div>
      <div>
        <h3>Address</h3>
        <p>%(strasse)s<br>%(ort)s</p>
        <p><a href="%(route)s" rel="noopener">Get directions</a></p>
        <h3 style="margin-top:1.5rem">We accept</h3>
        <p>%(zahlung)s</p>
      </div>
      <div>
        <h3>Call or email to order</h3>
        <p><a href="%(tel_link)s">%(tel)s</a><br><span class="klein">Please call. Text messages aren't read.</span></p>
        <p><a href="mailto:%(mail)s">%(mail)s</a></p>
        <h3 style="margin-top:1.5rem">Follow along</h3>
        <p><a href="%(facebook)s" rel="noopener">Facebook</a> · <a href="%(instagram)s" rel="noopener">Instagram</a></p>
      </div>
    </div>
    <div class="fuss-unten">
      <span>© %(name)s</span>
      <nav aria-label="All pages">%(links)s</nav>
      <a href="privacy.html">Privacy Policy</a>
      <a href="terms.html">Terms &amp; Conditions</a>
      <span>Design draft: ORDÉ, byorde.com</span>
    </div>
  </div>
</footer>
<nav class="leiste" aria-label="Quick actions">
  <a class="haupt" href="%(tel_link)s">%(icon_tel)s Call</a>
  <a href="order.html">%(icon_auftrag)s Order</a>
  <a href="%(route)s" rel="noopener">%(icon_route)s Directions</a>
</nav>
</body>
</html>
""" % {
        "zeiten": zeiten_tabelle("tabelle"), "strasse": STRASSE, "ort": ORT, "route": html.escape(ROUTE),
        "zahlung": ZAHLUNG, "tel": TEL, "tel_link": TEL_LINK, "mail": MAIL, "facebook": FACEBOOK,
        "instagram": INSTAGRAM, "name": NAME, "links": links, "icon_tel": ICON["tel"],
        "icon_auftrag": ICON["auftrag"], "icon_route": ICON["route"],
    }


SCHRIFTEN = [
    ("Darker Grotesque", "300 900", "darker-grotesque-latin-wght-normal.woff2"),
    ("Schibsted Grotesk", "400 900", "schibsted-grotesk-latin-wght-normal.woff2"),
]


def schriften_css():
    """Schriften als data:-Adresse einbetten.

    Grund: Das PDF (pdf-erzeugen.py) öffnet die Seiten über file://. Dort blockt
    Chromium Schriftdateien als fremde Herkunft, das PDF zeigte sonst Ersatzschriften.
    Die .woff2 bleiben in assets/fonts/ als Quelle (mit OFL-1.1.txt).
    """
    import base64
    teile = ["/* Generated by build.py from the .woff2 files in this folder (SIL OFL 1.1, see LIZENZ.md). */"]
    for familie, gewicht, datei in SCHRIFTEN:
        daten = base64.b64encode(open(os.path.join(ZIEL, "assets", "fonts", datei), "rb").read()).decode("ascii")
        teile.append('@font-face{font-family:"%s";font-style:normal;font-weight:%s;font-display:swap;'
                     'src:url(data:font/woff2;base64,%s) format("woff2")}' % (familie, gewicht, daten))
    with open(os.path.join(ZIEL, "assets", "fonts", "schriften.css"), "w", encoding="utf-8") as f:
        f.write("\n".join(teile) + "\n")


def main():
    schriften_css()
    for seite in SEITEN:
        roh = open(os.path.join(HIER, "seiten", seite + ".html"), encoding="utf-8").read()
        titel = re.search(r"<!--\s*title:\s*(.*?)\s*-->", roh).group(1)
        beschreibung = re.search(r"<!--\s*description:\s*(.*?)\s*-->", roh).group(1)
        inhalt = re.sub(r"<!--.*?-->\s*", "", roh, flags=re.S)
        seite_html = kopf(seite, titel, beschreibung) + fuellen(inhalt) + fuss()
        if "{{" in seite_html:
            raise ValueError("Platzhalter übrig in %s" % seite)
        with open(os.path.join(ZIEL, seite + ".html"), "w", encoding="utf-8") as f:
            f.write(seite_html)
        print("  %s.html" % seite)


if __name__ == "__main__":
    main()
