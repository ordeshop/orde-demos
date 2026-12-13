# -*- coding: utf-8 -*-
"""Wandelt die Fotos von visitarazu.com in WebP (800 und 1600 px breit).

Die Originale stammen aus der Mediathek der bestehenden Website
(https://static.wixstatic.com/media/<kennung>, Konto e17352 = Uploads des
Betriebs). Sie werden nicht ins Repo gelegt.

Aufruf (im Repo-Ordner, Originale vorher in einen eigenen Ordner laden):
    uv run -q --with pillow python -I entwuerfe/arazu/bilder.py <ordner-mit-originalen>

Ist ein Original schmaler als 1600 px, entsteht statt der 1600er-Datei eine
Datei in Originalbreite (z. B. sultani-960.webp); build.py liest die
vorhandenen Breiten selbst aus.
"""
import os
import sys

from PIL import Image

ZIEL = os.path.join("demos", "entwuerfe", "arazu", "assets", "img")

# Name im Entwurf: (Kennung auf visitarazu.com, Ausschnitt als Anteil links/oben/rechts/unten oder None)
BILDER = {
    "tisch":      ("e17352_24bb3be25ec04a4d9f18f6e95e6a3903~mv2.jpg", None),            # Menü-Seite, Seitenbild
    "bar":        ("e17352_24bb3be25ec04a4d9f18f6e95e6a3903~mv2.jpg", (0.11, 0.0, 0.70, 0.86)),  # Ausschnitt Wein + Cocktail
    "kubideh":    ("e17352_bde27b0e2f8b43488a071a0c629b9fec~mv2.jpg", None),
    "lamm":       ("e17352_3d90e7c09ff345c2a82b7153066dc49e~mv2.jpg", None),
    "hummus":     ("e17352_6ad8531f77e142d0aac0a77b05dc4f0a~mv2.jpg", None),
    "cigars":     ("e17352_773ace28f1c94a6da8a984610d6d4ea4~mv2.jpg", None),
    "gyro-salat": ("e17352_84f8054a783b45cab48e44a21146e8a7~mv2.jpg", None),
    "suppe":      ("e17352_42ff3f4d1d4c4ef2bf9a03533c73cfcb~mv2.jpg", None),
    "burger":     ("e17352_9230a7b02ac74da881bf79d59ec50275~mv2.jpg", None),
    "lachs":      ("e17352_79f008953d6a4624a2d907fc7129fd97~mv2.jpg", None),
    "reis":       ("e17352_3b0fa707b30047d8af6829c6f6fa086e~mv2.jpg", None),
}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    quelle = sys.argv[1]
    os.makedirs(ZIEL, exist_ok=True)
    for name, (kennung, ausschnitt) in BILDER.items():
        bild = Image.open(os.path.join(quelle, kennung)).convert("RGB")
        if ausschnitt:
            w, h = bild.size
            l, o, r, u = ausschnitt
            bild = bild.crop((int(l * w), int(o * h), int(r * w), int(u * h)))
        for breite in (800, 1600):
            if bild.width < breite and breite != 800:
                breite = bild.width
                if breite <= 800:
                    continue
            b = bild if bild.width == breite else bild.resize(
                (breite, round(bild.height * breite / bild.width)), Image.LANCZOS)
            ziel = os.path.join(ZIEL, "%s-%d.webp" % (name, breite))
            b.save(ziel, "WEBP", quality=78, method=6)
            print("%-28s %4d x %4d  %3d KB" % (os.path.basename(ziel), b.width, b.height, os.path.getsize(ziel) // 1024))


if __name__ == "__main__":
    main()
