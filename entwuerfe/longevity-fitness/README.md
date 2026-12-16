# Entwurf: LONGevity Fitness (Fort Wayne, Indiana)

Gestaltungsvorschlag für die Website von LONGevity Fitness, Trainingsstudio von Erin Long,
7127 West Jefferson Blvd, Fort Wayne, IN 46804. Stand 16.12.2026. Sichtbare Texte Englisch (USA),
Preise in Dollar, Zeiten mit am/pm.

- Seiten: `demos/entwuerfe/longevity-fitness/`
- Bauen: `python3 entwuerfe/longevity-fitness/build.py`, Bilder einmalig mit `bilder.py` (siehe Kopf der Datei)
- Prüfen: `python3 entwuerfe/pruefen.py longevity-fitness`

## Seiten

| Datei | Inhalt | alte Seite |
|---|---|---|
| `index.html` | Start: „Your first class is always free“, Buchen und Anrufen, live „Open now“, drei Trainingswege mit Preisen, Trainer-Wand, Angebot, Anfahrt und Zeiten | `/` |
| `training.html` | One-on-one, Semi-private, Small group mit Eckdaten, sechs Kurse, Online/Nutrition „coming soon“ | `/classes`, `/online/nutrition` |
| `coaches.html` | sieben Trainer mit Foto und Qualifikationen, Studio-Text | `/studio` |
| `schedule.html` | Buchung (Link auf das bestehende Buchungssystem), Zeiten | `/schedule` |
| `contact.html` | Telefon, Erins Nummer, Mail, Adresse, Zeiten, Formular (Attrappe) | `/contact` |
| `legal.html` | Privacy und Terms als Platzhalter mit Begründung | – |

**Nicht übernommen:** „News / Bites & Insights“ (nur „Coming Soon!“), Vorher/Nachher-Bilder (Stockbilder der
Vorlage), alle Stockfotos (Konto 7f15bbd6, „pexels-photo-…“, „…-unsplash“), Musterangaben `555-555-5555` und
`mymail@mailservice.com`, Platzhalter „New Paragraph“ und „Button“, der fünfmal gleiche Vorlagentext
„Our instructors know their stuff …“, leere Links auf facebook.com/linkedin.com/pinterest.com ohne Profil.

## Hinweis zur bestehenden Seite

Im Menü von `https://www.longevity-fitness.com/` stehen am Handy unter „BOOK NOW AND GET 10%“ die Musterangaben
der Vorlage `555-555-5555` und `mymail@mailservice.com` (geprüft 16.12.2026 im Quelltext aller Unterseiten und
gerendert als iPhone 13 mit geöffnetem Menü).

## Werkzeug-Inventur

Gelesen: `Business-Handbuch/CLAUDE.md`, `ORDE-STIL.md`, `werkzeuge/website/BAUKASTEN.md` (Register),
`werkzeuge/website/schriften/SCHRIFTEN.md`, `orde-demos/CLAUDE.md`, `entwuerfe/README.md`; Gerüst und Prüfweg
vom Entwurf Dishes by Dani (nur Aufbau von `build.py`, Gestaltung neu).

| genutzt | bewusst nicht, weil … |
|---|---|
| ORDE-STIL Spur „Betriebsseite“: schlicht, ein Merkmal | Showreel-Regeln 12–24: lokaler Betrieb |
| Regel 2: Name, Angebot, Ort, „Open now“, Buchen und Anrufen im ersten Bildschirm | Vollbildfoto mit Namen unten links: im Register verbraucht |
| Baustein „live-oeffnungszeiten“ (Zeitzone Fort Wayne) | GSAP, Lenis, three.js: nicht nötig |
| Zeilen statt Karten für die drei Programme | Icon-Karten, Kicker über Überschriften, Einblend-Animationen |
| Formular-Attrappe mit `data-demo` | eingebetteter Buchungs-Kalender (`iframe`, fremder Server) im Entwurf |

## Gestaltungsplan

**Die Idee in einem Satz:** Ein kleines Studio, in dem jede Trainerin und jeder Trainer ein Gesicht hat, und
die erste Stunde kostet nichts.

**Das Merkmal:** die Trainer-Wand. Sieben Porträts vor derselben Ziegelwand des Studios stehen lückenlos
nebeneinander, darunter läuft ein durchgehendes Band im Logo-Blau mit den Namen. Am Handy wischt man durch.

**Farben** (aus Logo und Studio):

| Rolle | Wert | Herkunft |
|---|---|---|
| Tinte | `#201F1F` | Logo-Schrift, schwarze Studio-Shirts |
| Papier | `#FFFFFF` | Logo-Grund |
| Himmel (einzige Akzentfarbe, nur als Fläche) | `#82C1E2` | Logo-Blau; Text darauf in Tinte, 8,9:1 |
| Beton (Flächen) | `#F1F4F6` | |
| Stahl (zweiter Text) | `#4D5862` | 7,4:1 auf Weiß |

**Schriften:** Darker Grotesque (Überschriften, 800–850, schmal und kräftig wie „LONG“ im Logo) und
Red Hat Display (Text). Beide lokal, zusammen 54 KB.

**Baukasten:** A Darker Grotesque + Red Hat Display · B Weiß mit Logo-Blau als Band · C Abschnitte mit Linien,
Programme als Zeilen · D geteilt: Satz links, Teamfoto rechts, Überschrift mit blauem Band · E keine Bewegung,
nur Knopf-Rückmeldung (verschobener Schatten).

**Was die Seite nicht macht:** keine Stockfotos, keine Effekte, keine erfundenen Bewertungen oder Zahlen.

## Fakten-Freigabeliste (Quelle jeweils longevity-fitness.com, abgerufen 16.12.2026)

| Angabe | Quelle |
|---|---|
| Adresse 7127 West Jefferson Blvd, Fort Wayne, IN 46804 | Fuß jeder Seite, `/contact` |
| Telefon 260-739-7270, Erin 260-243-0739 (call/text), info@longevity-fitness.com | `/contact` |
| Zeiten Mo–Do 6–20, Fr 6–18, Sa 6–13, So nach Termin | Fuß jeder Seite |
| erste Stunde immer frei, 15 Plätze je Kurs | `/`, `/schedule` |
| One-on-one $40–75 je Einheit, 25–55 Minuten, Free Success Session | `/classes` |
| $30–40 je Stunde, „Unlimited Memberships Starting at $159 Per Month“ | `/classes`, Zuordnung zum Programm unklar → gelb |
| „First month only $100“, „Book now and get 10%“ | `/`, Bedingungen unklar → gelb |
| Kurse Strength, Barre, Stations, Mobility, Cardio, Yoga mit Kurzzeilen | `/classes` |
| Trainer, Rollen, Qualifikationen | `/studio` (wörtlich) |
| Zuordnung Foto ↔ Trainer | Reihenfolge der Bilder und Namen im Quelltext von `/studio` |
| Buchung `app.arketa.co/iframe/longevityfitness1/schedule` | eingebettet auf `/schedule` |
| Facebook `LONGevityfit`, Instagram `longevityfitness` | Fuß |
| Leitsatz „When you take care of your body, you set your soul free.“ | Fuß jeder Seite |

## Was der Betrieb liefern muss (gelbe Platzhalter)

- Preise je Programm bestätigen (Semi-private, Small group), Bedingungen zu „$100 erster Monat“ und „10%“
- Fotos vom Trainingsraum und der Geräte
- Privacy Policy und Terms für die fertige Seite

## Checkliste

- [x] `pruefen.py` ohne Fehler
- [x] Screenshots 1440, 390, 360 px angesehen
- [x] nur echte Fotos des Betriebs
- [ ] Rückmeldung des Betriebs
