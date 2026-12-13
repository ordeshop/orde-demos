# -*- coding: utf-8 -*-
"""Wandelt die Fotos von beasweettreats.com in WebP (800 und 1600 px breit).

Die Originale werden nicht ins Repo gelegt. Sie stammen alle von der
bestehenden Website des Betriebs (irp.cdn-website.com/5680399f/…), Liste
siehe README, Abschnitt „Bilder“.

Aufruf (im Repo-Ordner, Pillow nötig):
    python3 -I entwuerfe/bea-sweet-treats/bilder.py <Ordner mit den Originalen>

Ergebnis: demos/entwuerfe/bea-sweet-treats/assets/bilder/<name>-800.webp
und <name>-1600.webp (bei schmaleren Originalen nur bis zur Originalbreite).
"""
import json
import os
import sys

from PIL import Image, ImageOps

ZIEL = os.path.join("demos", "entwuerfe", "bea-sweet-treats", "assets", "bilder")
BREITEN = (800, 1600)

# Zielname: (Datei im Quellordner, Zuschnitt links, oben, rechts, unten in Anteilen oder None)
BILDER = {
    "hochzeit-orangen": ("IMG_6588-1920w.jpeg", None),
    "vitrine-torten": ("A398FCC5-8733-47AC-8939-9A3C31737428-1920w.jpeg", None),
    "vitrine-theke": ("IMG_5816-1920w.jpeg", None),
    "zimtschnecken": ("Ads-1920w.jpg", None),
    "macarons": ("IMG_9821-1920w.jpeg", None),
    "macaron-turm": ("IMG_9783-1920w.jpeg", None),
    "hochzeit-rosen": ("306947780_511222094341541_3518471979996307263_n-1920w.jpeg", None),
    "hochzeit-beeren": ("127860503_402067601226296_930160025736363520_o-1920w.jpg", None),
    "hochzeit-vier-stoecke": ("IMG_9643-1920w.jpeg", None),
    "hochzeit-ziegel": ("jewel_wedding_shoot-1920w.jpg", None),
    "hochzeit-zitronen": ("116795457_306064440826613_4838432071108757263_o-1920w.jpg", None),
    "hochzeit-gold": ("cake-1920w.jpeg", None),
    "torte-weiss": ("IMG_6341-1920w.jpeg", None),
    "torte-schoko": ("IMG_6349-1920w.jpeg", None),
    "torte-konfetti": ("IMG_6342-1920w.jpeg", None),
    "torte-ganache-wirbel": ("IMG_2892-1920w.jpeg", None),
    "torte-rot-drip": ("45F30CA1-587B-412C-93BA-6536259B662A-1920w.jpeg", None),
    "torte-schleife": ("IMG_1632-1920w.jpeg", None),
    "torte-vintage-blau": ("IMG_9445-1920w.jpeg", None),
    "torte-gemalt": ("painted-1920w.jpg", None),
    "torte-blueten": ("IMG_9362-1920w.jpeg", None),
    "torte-rosen-gold": ("IMG_2164-1920w.jpeg", None),
    "treat-box": ("Variety_Box-1920w.jpg", None),
    "cupcakes-tafel": ("IMG_0887-1920w.jpeg", None),
    "cookie-bars": ("IMG_3487--281-29-1920w.jpg", None),
    "brownies": ("IMG_3488--281-29-1920w.jpg", None),
    "hive-raum": ("IMG_2654-2880w.jpeg", None),
    "hive-tafel": ("893435CB-F4CE-4CFA-84A0-E4B106EF28FC-2880w.jpeg", None),
    "laden": ("IMG_5917-2880w.jpeg", None),
    "tea-huete": ("IMG_1852-1920w.jpeg", None),
    "tea-tafel": ("IMG_1829-1920w.jpeg", None),
    # Handy-Screenshot mit schwarzen Balken oben und unten: nur das Foto
    "deko-party": ("IMG_2331-1920w.jpeg", (0.0, 0.2, 1.0, 0.8)),
    "dad-tartes": ("IMG_5815-1920w.jpg", None),
    "dad-desserts": ("IMG_5814-1920w.jpg", None),
    "dad-schichten": ("IMG_5811-1920w.jpg", None),
    "dad-vitrine": ("IMG_5812-1920w.jpg", None),
}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    quelle = sys.argv[1]
    os.makedirs(ZIEL, exist_ok=True)
    masse = {}
    for name, (datei, schnitt) in BILDER.items():
        bild = ImageOps.exif_transpose(Image.open(os.path.join(quelle, datei))).convert("RGB")
        if schnitt:
            w, h = bild.size
            bild = bild.crop((int(schnitt[0] * w), int(schnitt[1] * h), int(schnitt[2] * w), int(schnitt[3] * h)))
        breiten = []
        for b in BREITEN:
            b = min(b, bild.width)
            if b in breiten:
                continue
            h = round(bild.height * b / bild.width)
            bild.resize((b, h), Image.LANCZOS).save(os.path.join(ZIEL, "%s-%d.webp" % (name, b)), "WEBP", quality=78, method=6)
            breiten.append(b)
        masse[name] = {"breiten": breiten, "verhaeltnis": [bild.width, bild.height]}
        print("%-22s %s" % (name, breiten))
    # Logo: dünnen gelben Rahmen des Originals abschneiden
    logo = Image.open(os.path.join(quelle, "logo1croppedstroked.jpg")).convert("RGB")
    logo = logo.crop((6, 6, logo.width - 6, logo.height - 6))
    logo.save(os.path.join(ZIEL, "logo-%d.webp" % logo.width), "WEBP", quality=90, method=6)
    masse["logo"] = {"breiten": [logo.width], "verhaeltnis": [logo.width, logo.height]}
    # Favicon aus dem runden Logo
    rund = Image.open(os.path.join(quelle, "logo1circle2-1920w.png")).convert("RGBA")
    rund.thumbnail((96, 96), Image.LANCZOS)
    rund.save(os.path.join(ZIEL, "..", "favicon.png"))
    with open(os.path.join(ZIEL, "masse.json"), "w", encoding="utf-8") as f:
        json.dump(masse, f, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
