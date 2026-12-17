# ORDÉ Demos

Die sechs Beispielseiten, mit denen ORDÉ zeigt, wie eine Seite aussehen kann.

**Das sind keine echten Betriebe.** Jede Seite trägt unten einen Balken mit dem
Hinweis „Beispielseite · kein echter Betrieb" und einem Weg zurück zu ORDÉ.

| Ordner | Was es darstellt | Branche |
|---|---|---|
| `cafe/` | MØRK — Café, mehrseitig mit Karte und Über-uns | Restaurant, Café |
| `salon/` | Studio Nové — Friseursalon | Friseur |
| `fitness/` | FORGE — Fitnessstudio | Studio |
| `komla/` | KOMLA — Fotograf, Portfolio | Fotograf |
| `praxis/` | Praxisseite mit Sprechzeiten | Praxis |
| `elektro/` | Elektrobetrieb mit Leistungen | Handwerk |

Dazu sechs **Showreels** ohne Branche, die zeigen, was im Browser technisch geht:

| Ordner | Was es darstellt |
|---|---|
| `monolith/` | Erfundenes Betonhaus in 3D: Grundriss wird Volumen, Sonnenstudie, Schnitt |
| `spektrum/` | Chladni-Figuren, Prisma, Strömungssimulation, Schwarzes Loch, alles berechnet |
| `lumen/` | Erfundener Duft: Facettenglas, Glaslinse, Tinte, Teilchen, Goldportal |
| `lichtfeld/` | Abstrakt: Raymarching, Chrom und Glas, Teilchen, Video in Schrift |
| `halvo/` | Hütte unter dem Nordlicht, Foto per Tiefenkarte in 3D bewegt, ein Terminal baut die Website dazu |
| `forma/` | Abstrakte Design-Welt: flüssiges Chrom, Glas, Kamerafahrt durch Ringe, Schrift unter der Maus, Video-Shader, Teilchen |
| `zwischenbild/` | Motion Design live: ein Punkt läuft durch Squash & Stretch, Easing, Pfad-Morph, Trim Paths, Repeater, Stagger; keine Bilder, keine Videos (aus dem Artifact vom 20.11.2026, seit 16.12.2026 auf byorde.com) |
| `sog/` | Tunnel aus sieben echten Nachtaufnahmen, Scrollen fliegt hindurch, Tempo verwischt das Bild (three.js, eigener Unschärfe-Shader) |
| `horizont/` | Schwarzes Loch folgt dem Zeiger und biegt fünf echte Weltraumfilme (NASA, ESO; Credits im Abspann, CC BY Pflicht) |
| `material/` | Ein Film wird zu Glas, Stoff, Kacheln und Schrift (three.js: Voronoi-Bruch, Verlet-Tuch, Kacheln, Zeichenatlas) |

Gemeinsame Bibliotheken und Schriften liegen lokal in `demos/bibliothek/`
(Lizenzen in `demos/bibliothek/LIZENZEN.md`).

## Aufbau

```
demos/           sechs Branchen-Demos und sechs Showreels, je ein Ordner mit index.html
demos/entwuerfe/ Kunden-Vorschauen → ordeshop.github.io/orde-demos/<slug>/ (siehe entwuerfe/README.md)
entwuerfe/       Quellen, Bauskripte und PDF-Werkzeug dieser Entwürfe (Anleitung: entwuerfe/README.md), wird nicht hochgeladen
vorschau/        Screenshots, die die ORDÉ-Website anzeigt
vorschau-erzeugen.py
```

Jede Demo ist eine einzelne HTML-Datei mit eingebettetem CSS plus einem
Bilderordner. Kein Build, kein Framework. Zum Ansehen genügt ein Doppelklick
auf die `index.html`.

## Wo das online liegt

**Kunden-Vorschauen:** `demos/entwuerfe/` geht über GitHub Pages unter
**`https://ordeshop.github.io/orde-demos/<slug>/`** online, und nur dieser
Ordner (`.github/workflows/vorschau-veroeffentlichen.yml`). Nach jedem Push
auf `main` dauert es ein bis zwei Minuten. Die Startseite zeigt bewusst keine
Kundenliste. Vor Suchmaschinen schützt allein `<meta name="robots"
content="noindex">` in jeder Seite: Die `robots.txt` liegt unter
`/orde-demos/` und nicht im Wurzelverzeichnis der Domain, Suchmaschinen
lesen sie dort nicht. Öffentlich bleibt es trotzdem: Das Repo ist
öffentlich, jeder Entwurf steht samt README in der Git-Historie. Deshalb
in Entwürfe und READMEs nichts Privates schreiben (wer den Kontakt
vermittelt hat, Arbeitgeber, Preise aus Gesprächen). Eingerichtet in
Settings → Pages: Source „GitHub Actions“. Später möglich: eigene Adresse
`vorschau.byorde.com` (CNAME bei Hostinger, Custom domain in den Pages-
Einstellungen); dann alle Links in Doku und Skill umstellen.

**Die sechs Beispielseiten** auf der eigenen Seite:

Auf dem Server unter **`/demos/`**, also `byorde.com/demos/cafe/` und so
weiter. Die ORDÉ-Website verlinkt dorthin und zeigt die Bilder aus
`vorschau/` unter `demos/vorschau/`.

Hochgeladen wird per FTP durch `.github/workflows/demos-hochladen.yml`.
Kunden-Vorschauen gehen dort nicht mit. Das ist ein **eigener Upload**, getrennt von der Website — beide schreiben in
verschiedene Ordner auf demselben Server und kommen sich nicht ins Gehege.

## Eine Demo ändern

1. Die `index.html` der Demo bearbeiten
2. **Vorschaubilder neu erzeugen** — sonst zeigt die Startseite den alten Stand:

```bash
python3 vorschau-erzeugen.py cafe      # nur diese eine
python3 vorschau-erzeugen.py           # alle Demos und Showreels
```

3. Commit und Push — der Rest läuft von selbst

Voraussetzung für das Skript:

```bash
pip install playwright pillow --break-system-packages
playwright install chromium
```

Liegt Chromium schon irgendwo, kann der Pfad über die Umgebungsvariable
`PLAYWRIGHT_CHROMIUM` gesetzt werden.

## Eine neue Demo hinzufügen

1. Ordner unter `demos/` anlegen, `index.html` hineinlegen
2. Den Rückkehr-Balken unten einbauen — so wie in den anderen Demos, sonst
   kommt der Besucher nicht zurück zur ORDÉ-Seite
3. `python3 vorschau-erzeugen.py <name>` laufen lassen
4. In der ORDÉ-Website in `build.py` unter `BRANCHEN` die Demo eintragen,
   damit sie auf byorde.com unter `referenzen.html#branchen` erscheint

## Woher die Bilder stammen

Die Fotos in den Demos sind teils selbst erzeugt, teils vom Auftraggeber
gestellt. Jede der sechs Branchen-Demos trägt im Rückkehr-Balken den Hinweis „Bilder mit KI
erzeugt“, am Desktop und am Handy (EU AI Act Art. 50 Abs. 4). Die Showreels
tragen ihn bewusst nicht (siehe `CLAUDE.md`). Für echte Kundenseiten gilt: Bilder stellt der Kunde, und er
sichert die Rechte daran zu — so steht es in den AGB, § 7.

## Verwandte Projekte

- **`orde-website`** — die eigene Website von ORDÉ, die hierher verlinkt
- **`orde-vorlage`** — Startgerüst für echte Kundenprojekte
