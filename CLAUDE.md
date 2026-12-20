# ORDÉ Demos

Die sechs Beispielseiten, mit denen ORDÉ zeigt, wie eine Seite aussehen kann.
Keine echten Betriebe. Arbeitssprache Deutsch.

**Wegweiser:** Welche Datei, welcher Skill und welches Beispiel zu welcher Aufgabe gehört, steht in `CLAUDE.md` im Repo `ordeshop/Business-Handbuch` (lokal meist `../Business-Handbuch/CLAUDE.md`). Werkzeuge kommen von dort.

| Ordner | Betrieb | Branche |
|---|---|---|
| `cafe/` | MØRK, mehrseitig | Restaurant, Café |
| `salon/` | Studio Nové | Friseur |
| `fitness/` | FORGE | Studio |
| `komla/` | KOMLA | Fotograf |
| `praxis/` | Praxisseite | Praxis |
| `elektro/` | Elektrobetrieb | Handwerk |

Jede Demo ist eine einzelne HTML-Datei mit eingebettetem CSS plus einem
Bilderordner. Kein Build, kein Framework.

## Showreels

Seiten ohne Branche: `monolith/`, `spektrum/`, `lumen/`, `lichtfeld/`,
`halvo/`, `forma/`, `zwischenbild/`, `sog/`, `horizont/`, `material/`. Auf byorde.com stehen seit 16.12.2026 alle außer `monolith`
(Arturs Wunsch; der Ordner bleibt). `zwischenbild`, `sog`, `horizont`, `material` kommen aus Artifacts vom Nov. 2026
(Export als HTML, Filme mit `base64` herausgelöst nach `media/`, Schriften bleiben eingebettet). `horizont` muss die
Credits für NASA/ESO zeigen (CC BY), die stehen im Abspann. `vorschau-erzeugen.py` öffnet Showreels seit 16.12.2026 über
einen lokalen Server (unter file:// blieben Film-Texturen in WebGL schwarz); mit Google Chrome erzeugen
(`PLAYWRIGHT_CHROMIUM="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`), Chromium kann kein MP4. Sie zeigen, was technisch geht (WebGL, 3D, Simulationen) und erscheinen auf byorde.com
in einem eigenen Abschnitt (`SHOWREELS` in `orde-website/build.py`), nicht in
`BRANCHEN`. Abweichend von den sechs Demos:

- **`halvo`:** echte Fotos, die eine KI-Tiefenschätzung (Depth Anything V2,
  `halvo/quelle/tiefe.py`) räumlich bewegt. Ein Hinweis darauf steht bewusst nicht im
  Balken (Arturs Entscheidung, 16.11.2026).
- **Sonst keine KI-Bilder.** Die Videos sind frei lizenzierte Stockaufnahmen, `spektrum` ist ganz
  berechnet. Deshalb steht im Rückkehr-Balken kein „Bilder mit KI erzeugt“. Kommt je ein
  KI-Bild dazu, muss der Hinweis zurück.
- **Nichts zur Herkunft der Videos schreiben** (Arturs Vorgabe, 03.11.2026): keine Plattform,
  kein „echte Filmaufnahmen“, kein „frei lizenziert“. Die Lizenznachweise stehen nur im privaten
  Handbuch (`Business-Handbuch/werkzeuge/website/VIDEOQUELLEN.md` und `quellen/`), nicht in
  diesem öffentlichen Repo.
- **Nichts von fremden Servern.** Three.js, GSAP, Lenis und die Schriften der Showreels liegen
  in `demos/bibliothek/` (`halvo` nutzt das ES-Modul in `bibliothek/three-0.160/`). Die sechs
  Branchen-Demos laden ihre Schriften dagegen aus `orde-website` (`../../assets/fonts/`). Keine CDN-Links und kein Google Fonts einbauen, sonst
  stimmt die Datenschutzerklärung von byorde.com nicht mehr.
- **Rand unten:** Alles, was unten am Rand sitzt, nutzt `var(--unten)`
  (Balkenhöhe plus sicherer Bereich), damit der Rückkehr-Balken nichts verdeckt.
- **Vorschaubilder:** `<html data-showreel>` sorgt dafür, dass
  `vorschau-erzeugen.py` die Animation laufen lässt, 3D in Software rechnet und
  erst nach dem Vorspann fotografiert. Die fps-Anzeige wird dabei ausgeblendet.
- **Scroll-Videos (seit 20.12.2026, Arturs Wunsch):** In den Showreel-Karten auf byorde.com läuft
  statt des Standbilds ein 16-Sekunden-Video, in dem jemand durch die Seite scrollt und die Maus
  bewegt (`vorschau/<name>.mp4`, `<name>-en.mp4`, 880 px breit, ohne Ton, 0,5 bis 2 MB). Erzeugt mit
  `NODE_PATH="$(npm root -g)" node aufnahme-erzeugen.js <name>` (Google Chrome mit Grafikkarte, ffmpeg).
  Das Skript gibt der Seite eine eigene Uhr, damit trotz langsamer Aufnahme alles in Echtzeit wirkt.
  Ändert sich ein Showreel, Video neu aufnehmen. `monolith` bekommt keins (nicht auf byorde.com).
- **Gewicht:** `monolith` bringt 11,9 MB Full-HD-Video mit (lädt erst beim
  Hinscrollen), `halvo` 12 MB (das Drohnenvideo lädt erst bei Szene 5), die anderen
  0,1 bis 6,3 MB (`forma` 2,1 MB, die Videos laden erst kurz vor der Galerie).
- **`forma`:** rechnet in der Qualität mit, die das Gerät schafft: bis zur doppelten
  Auflösung, wird es zu langsam, fällt zuerst die Glasbrechung weg, dann sinkt die Auflösung,
  nie unter 1,25. Bei `navigator.webdriver` (also in `vorschau-erzeugen.py`) einfache Auflösung
  und ohne Glasbrechung, sonst dauert ein Bild in der Software-Grafik über 30 Sekunden.

Jede hat eine englische Fassung `en.html` (Rückkehr-Balken auf `/en/`,
Monolith mit Fuß und am/pm). Sie stehen in `orde-website/build.py` unter
`SHOWREELS_EN`.

## Entwürfe für echte Betriebe

`demos/entwuerfe/<name>/` sind Gestaltungsvorschläge für **echte** Betriebe,
vor einem Auftrag. Sie gehören nicht zu den sechs Beispielseiten: nicht in
`BRANCHEN` eintragen, keine Vorschaubilder, kein Rückkehr-Balken, `noindex`.
Der Link geht nur an den Betrieb. Quelle und Bauskript liegen außerhalb des
Upload-Ordners unter `entwuerfe/<name>/`. Wird daraus ein Auftrag, zieht das
Projekt in sein eigenes `orde-kunde-<name>`-Repo um und wird hier gelöscht.

`demos/entwuerfe/front/` ist kein Kundenentwurf, sondern ein Showreel-Entwurf
(über Pages erreichbar, nicht auf byorde.com).

**Wie ein Entwurf gebaut, geprüft und gezeigt wird: `entwuerfe/README.md`.**
Vor dem Zeigen muss `python3 entwuerfe/pruefen.py <name>` ohne Fehler
durchlaufen; `pdf-erzeugen.py` sperrt sonst. Jede gezeigte Seite ist von Hand
fertig, nie eine automatisch übernommene Kopie der alten Seite.
Kurz: so viele Seiten, wie der Kunde haben will; Link ist
`https://ordeshop.github.io/orde-demos/<name>/`; dazu das PDF
aus `entwuerfe/pdf-erzeugen.py`; nie eine HTML-Datei an den Kunden.

## Englische Fassungen für den US-Markt

Fünf Demos haben eine englische Fassung neben der deutschen: `en.html`
(beim Café zusätzlich `menu-en.html` und `about-en.html`). Gleiche
Gestaltung, gleiche Bilder, aber eigene Texte: erfundener Standort in den
USA, Preise in Dollar, Uhrzeiten mit am/pm. Die Praxis hat bewusst keine
(Gesundheitsdaten, HIPAA).

Der Rückkehr-Balken führt dort auf die englischen ORDÉ-Seiten unter `/en/`.

Ändert sich an einer Demo Aufbau oder Gestaltung, muss die englische Datei
von Hand nachgezogen werden. `vorschau-erzeugen.py` erzeugt die englischen
Vorschaubilder von selbst mit (`<name>-en.webp`, `<name>-en-handy.webp`).

Für richtige Vorschaubilder müssen die Schriften erreichbar sein: Die Demos
laden sie aus `../../assets/fonts/`, also aus dem Repo `orde-website`. Fehlt
der Ordner, entstehen die Bilder mit Ersatzschriften.

## Nach jeder Änderung an einer Demo

**Vorschaubilder neu erzeugen**, sonst zeigt die ORDÉ-Startseite wochenlang
den alten Stand:

```bash
python3 vorschau-erzeugen.py cafe      # nur diese
python3 vorschau-erzeugen.py           # alle Demos und Showreels
```

Bei einem Showreel zusätzlich das Scroll-Video: `NODE_PATH="$(npm root -g)" node aufnahme-erzeugen.js <name>`.

Braucht `playwright` und `pillow`. Liegt Chromium schon irgendwo, kann der
Pfad über `PLAYWRIGHT_CHROMIUM` gesetzt werden.

Das ist der häufigste Fehler in diesem Repo — eine geänderte Demo ohne neues
Vorschaubild fällt niemandem auf, bis ein Kunde sich wundert.

## Eine neue Demo

1. Ordner unter `demos/` anlegen
2. Den Rückkehr-Balken unten einbauen — so wie in den anderen. Ohne ihn
   kommt der Besucher nicht zurück zu ORDÉ, und der Hinweis „Beispielseite ·
   kein echter Betrieb · Bilder mit KI erzeugt" fehlt. Der KI-Hinweis ist
   Pflicht (EU AI Act Art. 50 Abs. 4) und muss auch am Handy sichtbar sein.
3. `python3 vorschau-erzeugen.py <name>`
4. Im Repo `orde-website` in `build.py` unter `BRANCHEN` eintragen

**Neues Showreel:** Schritte 1 bis 3 gleich, im Balken aber kein KI-Hinweis, wenn
keine KI-Bilder darin sind. Statt `BRANCHEN` in `orde-website/build.py` unter
`SHOWREELS` und `SHOWREELS_EN` eintragen, das aber nur auf Arturs ausdrückliche
Anweisung (erst dann erscheint es auf byorde.com).

## Gestaltung

Diese Demos sind das Schaufenster — sie müssen besser aussehen als die
WordPress-Seiten der Mitbewerber. Für Änderungen und neue Entwürfe gilt
`ordeshop/Business-Handbuch/ORDE-STIL.md`: erst Gestaltungsplan, dann
bauen, dann mit Screenshots prüfen. Dort steht auch, welche Werkzeuge aus
`Business-Handbuch/werkzeuge/website/` gelesen werden.

Die Demos sind zugleich Ausgangspunkt für echte Kundenprojekte: Passt eine
zur Branche des Kunden, wird sie dort als Grundlage genommen und für den
Betrieb umgebaut — nicht kopiert.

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

Auf dem Server unter `/demos/`, also `byorde.com/demos/cafe/`. Eigener
FTP-Upload, getrennt von der Website. Beide schreiben in verschiedene Ordner
und löschen nichts voneinander (`dangerous-clean-slate: false`).

## Bilder

Teils selbst erzeugt, teils gestellt. Mit KI erzeugte Bilder, vor allem
von Menschen, müssen als KI erkennbar sein (EU AI Act Art. 50 Abs. 4, gilt
seit 02.08.2026). Das leistet der Rückkehr-Balken; er darf deshalb in keiner
Demo fehlen. Einzelheiten: `Business-Handbuch/KI-VERORDNUNG.md`.

Für echte Kundenseiten gilt: Bilder stellt der Kunde und sichert die Rechte
daran zu (ORDÉ-AGB § 7).

Neue Bilder vor dem Einbauen nach WebP wandeln und verkleinern. Die Demos
waren einmal 20 MB schwer und die Seite dadurch unbenutzbar.
