# -*- coding: utf-8 -*-
"""Wandelt die Fotos von longevity-fitness.com in WebP.

Verwendet werden nur Uploads des Betriebs (Duda-Konto 8494f6ac, Kameradateien
DSC0…, dazu das Logo). Nicht verwendet: die Stockbilder der Vorlage (Konto
7f15bbd6, Dateien „pexels-photo-…“, „…-unsplash“). Die Originale liegen nicht im Repo.

Herkunft: https://irp.cdn-website.com/8494f6ac/dms3rep/multi/opt/<datei>-1920w.JPG
(Seite /studio), Logo aus dem Kopf der Seite.

Aufruf (im Repo-Ordner, Originale vorher in einen eigenen Ordner laden,
Dateinamen wie in BILDER):
    uv run -q --with pillow python -I entwuerfe/longevity-fitness/bilder.py <ordner-mit-originalen>
"""
import os
import sys

from PIL import Image, ImageOps

ZIEL = os.path.join("demos", "entwuerfe", "longevity-fitness", "assets", "img")

# Name im Entwurf: (Datei, Ausschnitt-Mitte x 0..1 oder None = ganzes Bild, Breiten)
BILDER = {
    "team":      ("DSC02288.JPG", None, (800, 1400)),   # Team, Hände in der Mitte
    "erin":      ("DSC02702.JPG", 0.58, (480, 720)),    # Erin Long
    "elisabeth": ("DSC02667.JPG", 0.42, (480, 720)),    # Elisabeth Anderson
    "rosie":     ("DSC02715.JPG", 0.53, (480, 720)),    # Rosie Schwartz
    "aly":       ("DSC02785.JPG", 0.51, (480, 720)),    # Aly Parr
    "janna":     ("DSC02623.JPG", 0.54, (480, 720)),    # Janna Ross
    "jan":       ("DSC02704.JPG", 0.49, (480, 720)),    # Jan Evrard
    "corey":     ("DSC02793.JPG", 0.53, (480, 720)),    # Corey Jackson
}
LOGO = ("lflogo.png", 600)


def speichern(bild, name, breite):
    if bild.width > breite:
        bild = bild.resize((breite, round(bild.height * breite / bild.width)), Image.LANCZOS)
    pfad = os.path.join(ZIEL, "%s-%d.webp" % (name, bild.width))
    bild.save(pfad, "WEBP", quality=78, method=6)
    print(pfad, bild.size, os.path.getsize(pfad) // 1024, "KB")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    quelle = sys.argv[1]
    os.makedirs(ZIEL, exist_ok=True)
    for name, (datei, mitte, breiten) in BILDER.items():
        bild = ImageOps.exif_transpose(Image.open(os.path.join(quelle, datei))).convert("RGB")
        if mitte is not None:  # Hochformat 4:5 um die Person
            w = round(bild.height * 4 / 5)
            x = min(max(0, round(bild.width * mitte - w / 2)), bild.width - w)
            bild = bild.crop((x, 0, x + w, bild.height))
        for b in breiten:
            speichern(bild, name, b)
    datei, b = LOGO
    logo = Image.open(os.path.join(quelle, datei)).convert("RGBA")
    speichern(logo, "logo", b)


if __name__ == "__main__":
    main()
