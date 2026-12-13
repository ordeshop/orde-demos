# Entwurf: Dishes by Dani (Evansville, Indiana)

Gestaltungsvorschlag für die Website von Dishes by Dani, Meal-Prep-Küche von Dani Schiffer, 421 Read St,
Evansville, IN 47710. Stand 13.12.2026. Sichtbare Texte Englisch (USA), Preise in Dollar, Zeiten mit am/pm.

- Seiten: `demos/entwuerfe/dishes-by-dani/`
- Bauen: `python3 entwuerfe/dishes-by-dani/build.py` (Seiten), Bilder einmalig mit `bilder.py` (siehe Kopf der Datei)
- Prüfen: `python3 entwuerfe/pruefen.py dishes-by-dani`

## Seiten

Gleich viele Inhalte wie die bestehende Website (dishesbydanievv.com, Wix), neu geordnet:

| Datei | Inhalt | alte Seite |
|---|---|---|
| `index.html` | Start: Leitsatz, Bestellfrist, Wochenplan, „How it works“ (4 Schritte), Abholen und Liefern, Essen, Kundenstimme, Catering/Event/Private Dinner, Dani kurz | `/` |
| `about.html` | Danis Geschichte in ihren eigenen Worten, Kontakt | `/about-5` |
| `faq.html` | alle Fragen und Antworten in vier Gruppen, aufklappbar | `/faqs` |
| `gallery.html` | 24 Fotos, Kundenstimme, Link zur Google-Bewertung | `/reviews-and-gallery` |
| `catering.html` | Catering-Text, Anfrage-Formular (Attrappe) | `/general-6` |
| `events.html` | Event-Raum, Anlässe, Bedingungen, Anfrage-Formular (Attrappe) | `/general-6-1` |
| `private-dinners.html` | Private Dinner, zwei Fotos, Anfrage-Formular (Attrappe) | `/general-6-2` |
| `legal.html` | Privacy und Terms als Platzhalter mit Begründung | – |
| Order now | kein eigener Inhalt: alle Knöpfe führen auf den bestehenden Bestell-Shop `dishesbydanievv.goprep.com` | |

**Nicht übernommen:**

- Die vier Blöcke „List Title / This is a Paragraph. Click on "Edit Text" …“ auf `/faqs` (Mustertext der Vorlage).
- Newsletter-Feld „Subscribe to Get Our Special Offers“ im Fuß: Ob Anmeldungen ankommen und wohin, ist offen;
  ohne Datenschutzerklärung nicht einbauen.
- Wix-Stockbilder (Kennungen `11062b_`, `nsplsh_` und Dateien ohne Kontokennung, z. B. Außenterrasse mit
  Lichterkette auf `/general-6-1`, Koch in Weiß, Obst-Hintergrund auf `/about-5`).
- Videolink `youtu.be/7w790qtLBZU` auf `/general-6-1`: Inhalt nicht geprüft, deshalb nicht verlinkt.

## Hinweis zur bestehenden Seite

Auf `https://www.dishesbydanievv.com/about-5` steht im Abschnitt „Contact“ sichtbar `dishesbydani@yahoo.com`,
der Link dahinter ist aber `mailto:info@mysite.com` (Musteradresse der Wix-Vorlage; geprüft 13.12.2026 im
Quelltext und in der gerenderten Seite). Im Entwurf zeigen alle Mail-Links auf `dishesbydani@yahoo.com`.

## Werkzeug-Inventur

Gelesen: `Business-Handbuch/CLAUDE.md`, `ORDE-STIL.md`, `werkzeuge/website/BAUKASTEN.md` (mit Register),
`werkzeuge/website/schriften/SCHRIFTEN.md`, `frontend-design`, `impeccable/reference/craft-floor.md`,
`awesome-claude-design/references/picker-and-anti-slop.md`, Baustein `live-oeffnungszeiten`; dazu
`orde-demos/CLAUDE.md`, `entwuerfe/README.md` und die Entwürfe Arazu, Bea Sweet Treats, Jim's Steak House
(nur um Ähnlichkeit auszuschließen).

| genutzt | bewusst nicht, weil … |
|---|---|
| ORDE-STIL Spur „Betriebsseite“: schlicht, ein Bewegungsmoment | Showreel-Regeln 12–24: lokaler Betrieb |
| Regel 2: Name, was, wo, Frist, Bestellen und SMS im ersten Bildschirm | Vollbildfoto mit Namen unten links: im Register verbraucht |
| BAUKASTEN Achse D „Geteilt“ plus Fahrplan-Band als Merkmal | `live-oeffnungszeiten` als „Jetzt geöffnet“: Abholzeiten widersprechen sich (s. u.), eine falsche Anzeige wäre schlimmer als keine. Stattdessen rechnet die Seite die nächste Bestellfrist aus, die ist eindeutig belegt |
| craft-floor: Kontrast, Fokus, Auswahlfarbe, Zustände der Formulare | Kicker über Überschriften, Icon-Karten, Glas, Verläufe |
| Nummern nur bei „How it works“: echte Reihenfolge (schon auf der alten Seite 1–4) | Nummern sonst nirgends |
| `<details>` für die FAQ (ohne Bibliothek) | GSAP, Lenis, three.js: nicht nötig |
| Formular-Attrappen mit `data-demo` | Karte von Google: würde fremde Server laden; stattdessen „Get directions“ |
| `copywriting`/`humanizer`-Grundsätze: Danis eigene Sprache („HECK YES“, „Well heck yeah!“) bleibt | Leerformeln, erfundene Bewertungen, Jahreszahlen |

## Gestaltungsplan

**Die Idee in einem Satz:** Bei Dani dreht sich alles um eine feste Woche: Donnerstag 10 pm bestellen,
Dienstag abholen. Die Seite zeigt diese Woche als Fahrplan, alles andere ordnet sich darunter.

**Das Merkmal:** Das schwarze Wochenband unter dem Kopf: Do bis Mi, heute markiert, eine Linie in der Signalfarbe
läuft von der Bestellfrist bis zum Abholtag, darüber der ausgerechnete Satz „Next order deadline: Thursday,
Dec 17, 10 pm (in 4 days)“. Am Handy steht das Band senkrecht wie ein Fahrplan.

**Drei Dinge vom Betrieb:** schwarze Meal-Prep-Boxen mit runden Ecken, Aluschalen, das schwarz-weiße Rundlogo
mit gekreuzter Gabel und Messer.

**Farben** (aus Logo, Boxen, Aluschalen und dem gerösteten Gemüse auf den Fotos):

| Rolle | Wert | Herkunft |
|---|---|---|
| Tinte (Text, Band, Fuß) | `#151515` | Logo, schwarze Boxen |
| Papier (Grund) | `#FFFFFF` | Logo-Schrift, Teller; bewusst kein Creme |
| Folie (Flächen) | `#ECEEF0` | Aluschale |
| Stahl (zweiter Text) | `#545C64` | Kontrast 6,8:1 auf Weiß, 5,8:1 auf Folie |
| Signal (einzige Akzentfarbe: Frist, Bestellen, Fokus) | `#B83A10` | geröstete Paprika und Süßkartoffel; 5,75:1 auf Weiß |

**Schriften** (lokal unter `assets/fonts/`, OFL 1.1, Lizenz in `OFL-1.1.txt`): Petrona (Überschriften, lebhafte
Antiqua, kursiv für Betonung) und Rubik (Text, leicht gerundet, zugänglich wie Danis Ton). Zusammen 127 KB
(Petrona aufrecht und kursiv, Rubik aufrecht). Beide bisher in keiner ORDÉ-Seite verwendet.

**Layout:** geteilter Kopf (links Text, rechts das Foto der drei Boxen, das auf dem schwarzen Wochenband
„steht“), danach ruhige Abschnitte im Wechsel Weiß und Folie. Ecken 10 px wie die Boxen, Knöpfe als Pille.

```
Start (Desktop)
+--------------------------+-------------+
| Meal prep kitchen · Ort  |  Foto       |
| Fully cooked meals,      |  drei Boxen |
| ready every Tuesday.     |             |
| [Order]  [Text Dani]     |             |
+==========================+=============+
| Your week with Dani    Next deadline … |  schwarz
| Thu ━━━━━━━━━━━━━━━━━━━━━ Tue   Wed     |
+----------------------------------------+
| How it works 1 2 3 4                   |
| Pickup & delivery (Fahrplan, Folie)    |
| Essen (4 Fotos versetzt)               |
| Kundenstimme · Catering/Events/Dinner  |
| Dani kurz · Fuß                        |
+----------------------------------------+
```

**Baukasten:**
`A Petrona + Rubik, Satz „gemischt“ (aufrecht + kursiv im h1) · B Ein Signal: Schwarz/Weiß/Folie, eine Farbe für
Frist und Bestellen · C Liste/Fahrplan (Woche, Abholzeiten, Anlässe) · D Geteilt, Foto auf dem Wochenband ·
E Linie Frist→Abholung wächst einmal (700 ms, transform) · F Pillen-Knöpfe, SMS statt Anruf als zweite Aktion,
Formular-Zustände · G Kopfzeile mit Bestellknopf, unter 1100 px Menü-Knopf, am Handy feste Leiste unten
(Order meals · Text Dani) · H Fotos mit 10-px-Ecken, Galerie als Spalten-Mosaik · I kein Seitenwechsel-Effekt`

**Bewusst nicht:** kein Creme mit Terrakotta, kein Schwarz mit Neon (Schwarz nur für das Band und den Fuß, Grund
ist Weiß), kein Zeitungsraster, keine Einblende-Animationen, keine Icon-Karten, keine Labels über Überschriften,
keine Fotos von fremden Servern, kein „Jetzt geöffnet“.

**Gegenprüfung:** Für einen anderen Meal-Prep-Betrieb käme dieser Plan nicht heraus: Er hängt an Danis fester
Woche (Do 10 pm → Di, Owensboro am Mi, warmes Essen Di/Do), an ihren Fotos und an ihrem SMS-Weg. Register:
Kopf „geteilt“ hat Arazu; dort aber Farbfläche links und Gloock. Hier weißer Grund, Wochenband als Kopf-Abschluss,
Petrona: Kopf plus Schrift stimmen mit keiner Seite überein.

**Bewegung (der eine Moment):** Auslöser: Wochenband kommt ins Bild (IntersectionObserver, einmal). Die Linie von
Donnerstag bis Dienstag wächst in 700 ms (ease-out, nur `transform`). Handy: gleich, senkrecht. „Bewegung
reduzieren“: Linie steht sofort, keine Übergänge. Sonst nur Hover-Farben (160 ms) und das Aufklappen der FAQ.

## Fakten-Freigabeliste

Quellen: **W** = bestehende Website dishesbydanievv.com (abgerufen 13.12.2026; Start, `/about-5`, `/faqs`,
`/reviews-and-gallery`, `/general-6` Catering, `/general-6-1` Event Space, `/general-6-2` Private Dinner);
**E** = Artikel „Dani Schiffer Whips Up Meals With Meaning“, evansvilleliving.com. Das Google-Profil selbst war
nicht direkt abrufbar.

| Angabe | Im Entwurf | Quelle | Stand |
|---|---|---|---|
| Name | Dishes by Dani | W (Logo, Titel) | ok |
| Inhaberin | Dani Schiffer | W `/about-5`, E | ok (zwei Quellen) |
| Adresse | 421 Read St, Evansville, IN 47710 | W (Fuß, Start, Event Space), E | ok |
| Telefon | 812-470-2615, „text preferred“ | W (Fuß, About, FAQ) | ok |
| E-Mail | dishesbydani@yahoo.com | W (sichtbarer Text im Fuß und auf About) | ok; Link auf About zeigt dort auf info@mysite.com |
| Bestellen | dishesbydanievv.goprep.com | W (Knopf „Order now“), antwortet 200 | ok |
| Bestellfrist | Donnerstag 10 pm für den folgenden Dienstag | W (Start, Fuß, FAQ) | ok |
| Abholung Dienstag Read St | Zeiten **gelb** | W Start „11a-6p“, W FAQ „11a-1p & 4p-6p“, W Banner „Summer Hours: Tuesdays & Thursdays 1030a-6p“ | Widerspruch |
| Lieferung Dienstag | 12 pm – 4 pm, Evansville und Umgebung, Gebühr je nach Gebiet, Mindestmenge | W Start, FAQ | ok; Mindestmenge **gelb** |
| Owensboro | Abholung Mi 11 am – 7 pm bei Shiloh's, 1846 Triplett St; Lieferung möglich | W Start, FAQ | ok |
| Warmes Essen | Di und Do, Wochenkarte auf Facebook | W Banner | ok |
| Kühlschrank | „Always items in cooler (ALL days)“ | W Banner | Zeiten **gelb** |
| Preise | $8 – $15 je Gericht | W FAQ | ok |
| Haltbarkeit, Aufwärmen, salzfreie Gewürze, Zahlarten, Steuern, Trinkgeld, Isoliertaschen | wie FAQ | W FAQ | sprachlich geglättet, Inhalt gleich |
| Liefergebiet | Evansville, Newburgh, Owensboro, Henderson | W FAQ („Evansville, Newburgh, IN, & Owensboro, Henderson, KY“) | ok |
| Geschichte | 2017 eigene Mahlzeiten, 2018 erster Kunde (Keto), Juli 2021 eigene Großküche | W `/about-5` | Danis Text, Tippfehler „as me“ → „ask me“ korrigiert |
| Kundenstimme | „Down 11lbs …“, Ashley Brooke | W `/reviews-and-gallery` | wörtlich; Freigabe durch den Betrieb |
| Google-Bewertung | g.page/r/Cds3a7GTXl18EB0/review | W | ok |
| Social | facebook.com/dishebydani, instagram.com/dishes_bydani, Snapchat-Link | W | Facebook-Adresse ohne „s“ wie auf W; prüfen lassen |
| Catering | 72 Stunden Vorlauf, Antwort in 48 Stunden | W `/general-6` | ok |
| Event-Raum | Parkplatz, Terrasse, Bluetooth-Lautsprecher, WLAN; Kaution nicht erstattbar; Vertrag; Küche nicht mietbar; Anlässe | W `/general-6-1` | ok; Größe, Preise, Fotos **gelb** |
| Private Dinner | mindestens zwei Tage Vorlauf, Antwort in 48 Stunden | W `/general-6-2` | ok; Preis **gelb** |
| „November 2026 NEW MENU!!“ / „Working on NEW FALL MENU“ | als Frage | W Banner | **gelb** |

Nicht übernommen, obwohl belegt: „etwa 250 Gerichte pro Woche“ (nur E, Stand unklar).

## Bilder

Nur Fotos aus der Mediathek der bestehenden Website (Uploads des Betriebs, Kennungen `77fa0c_`, `7d578d_`,
`5e7a59_`), keine KI-Bilder, keine Stockbilder. WebP in 800 und 1400 px (bzw. Originalbreite, wenn schmaler),
mit `srcset`, `width`/`height`, Kopfbild mit `fetchpriority="high"`. Zuordnung Name → Kennung in `bilder.py`.
Logo als Rasterbild von der Website (`5e7a59_4b19d553…`); für die echte Seite als Vektordatei erfragen.

## Was der Betrieb noch liefern muss (gelbe Platzhalter)

1. Abholzeiten Dienstag an der Read St: 11 am – 6 pm, 11 am – 1 pm und 4 – 6 pm, oder die „Summer Hours“?
2. Wann kann man zum Kühlschrank („always items in cooler“) vorbeikommen?
3. Mindestbestellung für Lieferung.
4. Neue Karte (Banner „November 2026 NEW MENU!!“): erwähnen?
5. Weitere Google-Bewertungen zum Zeigen (mit Einverständnis), Gerichtnamen zu den Galerie-Fotos.
6. Event-Raum: Fotos von Raum und Terrasse, Gästezahl, Preise, Bedingungen (Terms).
7. Private Dinner: Preis, Anzahl Gänge. Catering: Beispielkarten oder Preise pro Person.
8. Privacy Policy und Terms (schreibt nicht ORDÉ).
9. Logo als Vektordatei; Freigabe der Fotos (ORDÉ-AGB § 7).

Formulare auf `catering.html`, `events.html`, `private-dinners.html` sind Attrappen (`data-demo`, „In this
preview nothing is sent.“).

## Technik

- Statisches HTML, eine CSS- und eine JS-Datei, nichts von fremden Servern, kein Cookie, kein Tracking.
- Adresse, Telefon, Mail, Frist und Links stehen nur in `build.py` (`BETRIEB`, `FRIST`, `WOCHE`).
- Nächste Bestellfrist per JavaScript in der Zeitzone America/Chicago (Evansville); ohne JavaScript steht der
  feste Satz „Order Thursday by 10 pm …“.
- Bei `navigator.webdriver` (Screenshots) steht die Handy-Leiste am Seitenende statt über dem Inhalt.
- Geprüft: `pruefen.py` ohne Fehler; Screenshots aller acht Seiten bei 1440, 390 und 360 px mit „Bewegung
  reduzieren“: kein waagerechtes Scrollen, keine Konsolenfehler, keine fremden Anfragen; Handy-Menü mit
  `aria-expanded`, Escape schließt und gibt den Fokus zurück; Formular-Attrappe meldet fehlende Felder als Text.

## Checkliste

```
- [ ] 1  Anfrage: Markt, Kundenart, Veit-Prüfung, Seitenzahl, passt zu ORDÉ, Slug
- [ ] 2  Entwurf: gebaut, jede Seite von Hand fertig, Fakten-Freigabeliste,
       pruefen.py ohne Fehler, Desktop/Handy, Link geöffnet, Mail-Entwurf an Artur
       (gebaut, Fakten-Liste, pruefen.py, Desktop/Handy erledigt; Link noch nicht online)
- [ ] 3  Angebot raus (mit AGB/Widerruf bzw. US-Agreement)
- [ ] 4  Zusage, Auftragsbestätigung mit Briefing-Link
- [ ] 5  Anzahlung da
- [ ] 6  Briefing vollständig
- [ ] 7  Repo angelegt, gebaut, geprüft
- [ ] 8  Vorschau gezeigt, Korrekturrunde erledigt
- [ ] 9  Fall A/B geklärt, alte Seite gesichert, Weiterleitungen, Secrets, umgeschaltet, getestet
- [ ] 10 Abnahmeprotokoll mit Messwerten, Abnahme, Schlussrechnung bezahlt
- [ ] 11 Live, Vorschau-Ordner gelöscht, Übergabe, Referenz und Kundenstimme erfragt
- [ ] 12 Betreuung bis: TT.MM.JJJJ
```
