# -*- coding: utf-8 -*-
"""Erzeugt die Vorschaubilder der Beispielseiten.

Fuer jede Demo entstehen zwei Bilder:
  vorschau/<name>.webp         Desktop, 1100 x 705
  vorschau/<name>-handy.webp   Handy,   640 x 1313

Liegt neben der index.html eine englische Fassung en.html (US-Markt),
entstehen zusaetzlich:
  vorschau/<name>-en.webp
  vorschau/<name>-en-handy.webp

Diese Bilder zeigt die ORDE-Website auf der Startseite und unter
"Beispiele". Aendert sich eine Demo, muss dieses Skript einmal laufen,
sonst zeigt die Website noch den alten Stand.

Aufruf:
    python3 vorschau-erzeugen.py            alle Demos
    python3 vorschau-erzeugen.py cafe salon nur diese

Voraussetzung: playwright und Pillow.
    pip install playwright pillow --break-system-packages
    playwright install chromium      (entfaellt, wenn Chromium schon da ist)
"""
import os
import sys
import glob

DEMOS = "demos"
ZIEL = "vorschau"

# Desktop: breit, fuer die grossen Vorschaukarten
BREIT = {"breite": 1100, "hoehe": 705, "endung": ".webp", "faktor": 2}
# Handy: hochkant, fuer die Handy-Attrappe auf der Startseite
SCHMAL = {"breite": 640, "hoehe": 1313, "endung": "-handy.webp", "faktor": 2}

GUETE = 72   # WebP-Qualitaet. Hoeher = schoener und groesser.

# Showreels (<html data-showreel>) leben von WebGL und einem Vorspann. Fuer sie
# bleibt die Animation an, der Browser rechnet 3D in Software, und das Bild
# entsteht erst, wenn der Vorspann durch ist.
SHOWREEL_WARTEN = 7000   # Millisekunden
WEBGL_ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]


def ist_showreel(pfad):
    with open(pfad, encoding="utf-8") as f:
        return "data-showreel" in f.read(600)


def demos_finden(auswahl):
    namen = sorted(
        os.path.basename(os.path.dirname(p))
        for p in glob.glob(os.path.join(DEMOS, "*", "index.html"))
    )
    # Entwürfe für echte Betriebe bekommen keine Vorschaubilder
    namen = [n for n in namen if n != "entwuerfe"]
    if not auswahl:
        return namen
    unbekannt = [a for a in auswahl if a not in namen]
    if unbekannt:
        print("Unbekannte Demo(s): %s" % ", ".join(unbekannt))
        print("Vorhanden: %s" % ", ".join(namen))
        sys.exit(1)
    return [a for a in auswahl if a in namen]


def main():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright fehlt. Installieren mit:")
        print("  pip install playwright pillow --break-system-packages")
        sys.exit(1)
    from PIL import Image

    namen = demos_finden(sys.argv[1:])
    if not namen:
        print("Keine Demos unter %s/ gefunden." % DEMOS)
        sys.exit(1)

    os.makedirs(ZIEL, exist_ok=True)
    browser_pfad = os.environ.get("PLAYWRIGHT_CHROMIUM") or None

    # Showreels laufen ueber einen kleinen lokalen Server statt file://: Unter file://
    # gelten die Filme als fremde Herkunft, und WebGL darf sie nicht als Textur zeichnen
    # (die Flaechen blieben schwarz, gefunden bei SOG und MATERIAL, 16.12.2026).
    import threading, functools, http.server
    class _Leise(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_Leise, directory=os.path.abspath(".")))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    basis = "http://127.0.0.1:%d/" % server.server_address[1]

    with sync_playwright() as p:
        start = {"executable_path": browser_pfad} if browser_pfad else {}
        browser = p.chromium.launch(args=WEBGL_ARGS, **start)
        # Je Demo die deutsche Seite, und die englische, wenn es sie gibt
        auftraege = []
        for name in namen:
            auftraege.append((name, "index.html", name))
            if os.path.exists(os.path.join(DEMOS, name, "en.html")):
                auftraege.append((name, "en.html", name + "-en"))
        for ordner, datei, name in auftraege:
            seite_datei = os.path.abspath(
                os.path.join(DEMOS, ordner, datei))
            for form in (BREIT, SCHMAL):
                seite = browser.new_page(
                    viewport={"width": form["breite"], "height": form["hoehe"]},
                    device_scale_factor=form["faktor"],
                )
                if ist_showreel(seite_datei):
                    seite.goto(basis + os.path.relpath(seite_datei, os.path.abspath(".")).replace(os.sep, "/"))
                else:
                    seite.goto("file://" + seite_datei)
                if ist_showreel(seite_datei):
                    # Videos laufen in Schleife, "networkidle" kaeme nie
                    seite.wait_for_load_state("load")
                    seite.wait_for_timeout(SHOWREEL_WARTEN)
                    # Die fps-Anzeige zeigt hier nur die Software-Bildrate
                    # des Fotobrowsers, nicht die eines echten Geraets
                    seite.add_style_tag(content=".hud-fps,.hud-rechts>span[aria-hidden]"
                                                "{visibility:hidden!important}")
                    seite.wait_for_timeout(200)
                else:
                    seite.wait_for_load_state("networkidle")
                    # Animationen abschalten, damit das Bild nicht mitten in
                    # einer Einblendung entsteht
                    seite.add_style_tag(content="*{animation:none!important;"
                                                "transition:none!important;"
                                                "opacity:1!important}")
                    seite.wait_for_timeout(400)
                roh = os.path.join(ZIEL, name + ".png")
                seite.screenshot(path=roh)
                seite.close()

                ziel = os.path.join(ZIEL, name + form["endung"])
                bild = Image.open(roh).convert("RGB")
                bild = bild.resize((form["breite"], form["hoehe"]),
                                   Image.LANCZOS)
                bild.save(ziel, "WEBP", quality=GUETE, method=6)
                os.remove(roh)
                print("  %-28s %6.1f KB"
                      % (ziel, os.path.getsize(ziel) / 1024))
        browser.close()

    print("\nFertig. %d Demo(s), %d Bilder." % (len(namen), len(auftraege) * 2))
    print("Die Website liest sie unter demos/vorschau/ - dort landen sie "
          "beim Hochladen von selbst.")


if __name__ == "__main__":
    main()
