# -*- coding: utf-8 -*-
"""Wandelt die Fotos von dishesbydanievv.com in WebP (800 und 1400 px breit).

Die Originale stammen aus der Mediathek der bestehenden Website
(https://static.wixstatic.com/media/<kennung>). Verwendet werden nur Uploads
des Betriebs (Kennungen 77fa0c_, 7d578d_, 5e7a59_), keine Wix-Stockbilder
(11062b_, nsplsh_, Dateien ohne Kontokennung). Die Originale liegen nicht im Repo.

Aufruf (im Repo-Ordner, Originale vorher in einen eigenen Ordner laden):
    uv run -q --with pillow python -I entwuerfe/dishes-by-dani/bilder.py <ordner-mit-originalen>

Ist ein Original schmaler als 1400 px, entsteht statt der 1400er-Datei eine
Datei in Originalbreite; build.py liest die vorhandenen Breiten selbst aus.
"""
import os
import sys

from PIL import Image, ImageOps

ZIEL = os.path.join("demos", "entwuerfe", "dishes-by-dani", "assets", "img")
BREITEN = (800, 1400)

# Name im Entwurf: Kennung auf dishesbydanievv.com (Seite, auf der das Bild steht)
BILDER = {
    "drei-boxen":     "77fa0c_365b44a329314352a50f3f0a36137dd9~mv2.jpg",   # Reviews and Gallery
    "box-gemuese":    "77fa0c_1e486ff991fe4ba38df3c4b23023687c~mv2.jpg",   # Reviews and Gallery
    "gemuese":        "77fa0c_9a98d8216c0d429fa4dc5c61635b7271~mv2.jpg",   # Reviews and Gallery
    "meatballs":      "77fa0c_048084571d8d43849c96bdcee16d6cc6~mv2.jpg",   # Reviews and Gallery
    "mac-bacon":      "77fa0c_9b498a0afcdf4775abc17ce38d07d3a1~mv2.jpg",   # Reviews and Gallery
    "auflauf":        "77fa0c_d04e22ebc8754f13aa3f026bb1b785f0~mv2.jpg",   # Reviews and Gallery
    "shrimp-pasta":   "77fa0c_b5406aea9c2c4fbc82379d483f02ae27~mv2.jpg",   # Reviews and Gallery
    "kartoffel":      "77fa0c_020a0881d36d491fa46cdb8206a3d40f~mv2.jpg",   # Reviews and Gallery
    "dip":            "77fa0c_55142648088244f9924270d8a5937385~mv2.jpg",   # Reviews and Gallery
    "nudelsalat":     "77fa0c_d11b74c4ceb84e1a8ae726da86a26b3a~mv2.jpeg",  # Reviews and Gallery
    "auflauf-2":      "77fa0c_f8c7ea62c1804d73b3514d304d9eba5a~mv2.jpg",   # Reviews and Gallery
    "paprika":        "7d578d_1d38b8ca99da4d3086f15b086a892004~mv2.jpeg",  # Reviews and Gallery
    "blumenkohl":     "7d578d_37c07b3149114e6bb7cc552e601cad19~mv2.jpeg",  # Reviews and Gallery
    "chefsalat":      "7d578d_52645e6332ee46918515775bf54f2875~mv2.jpeg",  # Reviews and Gallery
    "erdbeersalat":   "7d578d_693c47837c0d4f85a73e732f8e341acc~mv2.jpeg",  # Reviews and Gallery
    "muffins":        "7d578d_69edd71d9a8141cdbc4d866e526b68b0~mv2.jpeg",  # Reviews and Gallery
    "platte":         "7d578d_7695f3a6b0a84f9fb98580711f09c533~mv2.jpeg",  # Reviews and Gallery
    "cobb":           "7d578d_80b5e7118bf14315b42e62606ee79790~mv2.jpeg",  # Reviews and Gallery
    "cobbler":        "7d578d_863f380854d841b3a73400e546f7cff8~mv2.jpeg",  # Reviews and Gallery
    "lasagne":        "7d578d_925b507f12774a77b9ca404fc9b9d989~mv2.jpeg",  # Reviews and Gallery
    "antipasti":      "7d578d_9429e10d702f4b40b4c5ff1e2198ac28~mv2.jpeg",  # Reviews and Gallery
    "beerensalat":    "7d578d_a7392b2062324111842db1b7025d7121~mv2.jpeg",  # Reviews and Gallery
    "shrimp-blech":   "7d578d_af5b713f9d5b46acaf91f6c95a8f4a7c~mv2.jpeg",  # Reviews and Gallery
    "shrimp":         "7d578d_ec4df07cb46941919a32d8ce5149e17d~mv2.jpeg",  # Reviews and Gallery
    "boxen-reihe":    "7d578d_f9be18d49c4745df996f48a972e2e341~mv2.jpeg",  # Reviews and Gallery
    "salate-zwei":    "7d578d_2f0e8f4b0ff645ec91ebdadee06cbe0c~mv2.jpeg",  # Private Dinner („Salads for two“)
    "tisch":          "77fa0c_559cd2e9b9064bd6a83df24ae9cbc1d7~mv2.jpg",   # Private Dinner
    "dani":           "5e7a59_28fca6cfc9b8459b9f5477e1eeec1711~mv2.png",   # About
    "logo":           "5e7a59_4b19d553f1dc4df1ba53db2aca14ba9f~mv2.png",   # Kopf aller Seiten
}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    quelle = sys.argv[1]
    os.makedirs(ZIEL, exist_ok=True)
    for name, kennung in BILDER.items():
        bild = ImageOps.exif_transpose(Image.open(os.path.join(quelle, kennung)))
        transparent = name in ("dani", "logo")
        bild = bild.convert("RGBA" if transparent else "RGB")
        breiten = (400,) if name == "logo" else BREITEN
        for b in breiten:
            if bild.width < b and b != breiten[0]:
                b = bild.width
            if bild.width <= b:
                klein = bild
                b = bild.width
            else:
                klein = bild.resize((b, round(bild.height * b / bild.width)), Image.LANCZOS)
            pfad = os.path.join(ZIEL, "%s-%d.webp" % (name, b))
            klein.save(pfad, "WEBP", quality=78, method=6)
            print(pfad, klein.size, os.path.getsize(pfad) // 1024, "KB")
            if b == bild.width:
                break


if __name__ == "__main__":
    main()
