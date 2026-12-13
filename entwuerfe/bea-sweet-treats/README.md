# Entwurf: Bea Sweet Treats (Newburgh, IN)

Gestaltungsvorschlag von ORDÉ für die Bäckerei Bea Sweet Treats, 4111 Merchant Dr., Newburgh, IN 47630.
Bestehende Seite: https://www.beasweettreats.com/ (Duda). Stand: 13.12.2026.

- Vorschau (nach dem Push): `https://ordeshop.github.io/orde-demos/bea-sweet-treats/`
- PDF: `entwuerfe/bea-sweet-treats/Entwurf-bea-sweet-treats.pdf` (Desktop und Handy, alle Seiten)
- Sichtbare Texte Englisch (USA), Preise in Dollar, Zeiten mit am/pm.

## Dateien

| Datei | Inhalt |
|---|---|
| `build.py` | Kopf, Menü, Handy-Leiste, Fuß. **Adresse, Telefon, Mail, Öffnungszeiten, Zahlungsarten nur hier.** Bettet die Schriften ein (siehe unten). |
| `seiten/*.html` | Inhalt je Seite, Platzhalter in doppelten geschweiften Klammern (Bilder, Telefon …) |
| `bilder.py` | wandelt die Fotos der bestehenden Website in WebP, 800 und 1600 px breit (schmalere Originale nur bis zur Originalbreite) |
| `../../demos/entwuerfe/bea-sweet-treats/` | fertige Seiten mit `assets/` (CSS, JS, Schriften, Bilder) |

Bauen (im Repo-Ordner):

```bash
python3 -I entwuerfe/bea-sweet-treats/bilder.py <Ordner mit den Originalfotos>   # nur wenn Bilder sich ändern
python3 entwuerfe/bea-sweet-treats/build.py
python3 entwuerfe/pruefen.py bea-sweet-treats
PLAYWRIGHT_CHROMIUM=<chromium> python3 entwuerfe/pdf-erzeugen.py bea-sweet-treats
```

Technische Hinweise:

- **Schriften** liegen als `.woff2` mit `OFL-1.1.txt` und `LIZENZ.md` in `assets/fonts/`. `build.py` schreibt daraus
  `assets/fonts/schriften.css` mit eingebetteten `data:`-Schriften. Grund: `pdf-erzeugen.py` öffnet die Seiten über
  `file://`, dort blockt Chromium Schriftdateien (CORS), und das PDF zeigte Ersatzschriften.
- **Handy-Leiste** (Anrufen, Bestellen, Route) klebt unten (`position: sticky`). In automatischen Aufnahmen
  (`navigator.webdriver`, also PDF und Screenshots) steht sie einmal am Seitenende statt mitten im Bild.
- Bilder ohne `loading="lazy"` und ohne `decoding="async"`, sonst fehlen sie im PDF. Kopfbild mit `fetchpriority="high"`.
- Keine Dateien von fremden Servern. Externe Links nur als normale Links (Route in Google Maps, Facebook, Instagram).

## Seiten

Gebaut, jede von Hand fertig:

| Datei | Inhalt | ersetzt auf der alten Seite |
|---|---|---|
| `index.html` | Start: was, wo, wann, Anruf; Saison (Weihnachten, Silvester); Sortiment als Karte; Hochzeit; Geschichte; The Hive | Home |
| `cakes.html` | Bea Bea's Signature Cakes, Custom Cakes (Sorten, Größen), Cupcakes, Cookie Cakes, Bestellregeln | Bea Bea's Signature Cakes, Cakes |
| `weddings.html` | Verkostung, Sorten, Füllungen, Fotos, Anfrage-Formular (Attrappe) | Wedding |
| `order.html` | Custom Order Inquiry mit Anzahlungsregeln, Formular (Attrappe) | Custom Inquiry |
| `catering.html` | Frühstück, Bars und Cookies, Variety Boxes, Cupcakes | Catering |
| `events.html` | The Hive, Tea Parties, Birthday Decorating Parties, Dessert After Dark, Anfrage (Attrappe) | The Hive, Rentals, Tea Parties, Birthday Parties, Dessert After Dark |
| `about.html` | Geschichte, Kontakt, Zeiten, Frageformular (Attrappe) | About, Contact |
| `privacy.html`, `terms.html` | Platzhalter mit Begründung (Rechtstexte schreibt ORDÉ nicht) | Privacy Policy, Terms & Conditions |

Bewusst weggelassen:

- **Gallery** (rund 115 Fotos) als eigene Seite. Eine Auswahl steht in Bildstreifen auf Cakes und Weddings. Eine
  Galerie lohnt sich erst mit einer kuratierten Auswahl des Betriebs.
- **Christmas Pre-Order / Shop** (`/shop`, Online-Bestellung mit Kundenkonto). Der Entwurf nennt nur Abholtag und
  Bestellschluss; wie künftig vorbestellt wird, ist eine offene Frage.
- **Thanksgiving Pre-Order Menu** (`/thanksgiving-pre-order-menu`): derzeit nicht erreichbar, saisonal.
- Hinweis „unavailable … until July 21st“ auf der Hive-Seite: bezieht sich auf einen vergangenen Zeitraum, nicht übernommen.

Formulare sind Attrappen (`data-demo`) mit dem Satz „In this preview nothing is sent.“

**Zeitgebunden:** Der Abschnitt „This season“ (Weihnachtsabholung 24.12., Dessert After Dark an Silvester) auf der
Startseite und der Silvester-Hinweis auf `events.html` sind nach dem 31.12.2026 veraltet und dann zu ändern.

## Gestaltungsplan

Spur: **Betriebsseite**, schlicht und ruhig (ORDE-STIL Regeln 1–11, ein gestalteter Moment).

**Die Idee in einem Satz:** Eine Bäckerei, deren Seite sich liest wie ihre Preistafel: alles, was man bestellen kann,
mit Preis, Größe und Vorlauf, und dazu der Anruf immer in Reichweite.

**Das eine Merkmal:** die gestrichelte Flugbahn der Biene aus dem Logo. Sie ist die Füllpunktlinie zwischen Name und
Preis in jeder Liste, Aufzählungszeichen und Trennlinie, und auf der Startseite einmal als gezeichnete Flugbahn mit
Biene (der eine Bewegungsmoment).

| Rolle | Farbe | Herkunft |
|---|---|---|
| Schiefer (Flächen, Saison-Band, dunkle Abschnitte) | `#4A6B72` | Ring des runden Logos |
| Schiefer tief (Überschriften, Fuß) | `#21353A` | abgedunkelter Logo-Ring |
| Butter (einzige Signalfarbe: Anrufen, Bestellen) | `#EAD272` | Torte im Logo |
| Nebel (helle Wechselfläche) | `#F1F5F4` | Schiefer, stark aufgehellt |
| Tinte (Text) | `#1D2527` | Schriftzug im Logo |
| Papier | `#FFFFFF` | Logo-Hintergrund |

Bewusst kein Creme-Hintergrund und keine Serifenschrift (KI-Standardlook „Creme mit Serife“), kein Dunkel-mit-Neon,
kein Zeitungsraster.

**Schriften:** Überschriften **Darker Grotesque** (800, hoch und schmal wie gestapelte Tortenstöcke), Text
**Schibsted Grotesk** (400–600). Beide lokal, OFL 1.1, zusammen rund 70 KB. Keine davon steht in „Schon verwendet“
(`Business-Handbuch/werkzeuge/website/schriften/SCHRIFTEN.md`).

**Layout:** geteilter Kopf (links Satz, Öffnungsstatus, Anruf; rechts hohes Tortenfoto), darunter Inhalte als lange
typografische Karte mit Preisen. Ein Raster (max. 75rem), Ecken 4 px, keine Schatten, Fotos rechteckig.

```
[Entwurfs-Hinweis]
[Logo]                       [Menü ………………] [Call]
| Cakes & treats for      |  [ hohes Foto    ]
| every celebration       |  [ Hochzeitstorte]
| ● Open now until 5 pm   |  [               ]
| [Call] [Custom order]   |  [               ]
[ Saison-Band: Weihnachten · Silvester         ]
| What we bake  ~~~~(B)  | Name ------- Preis |
| [Foto Vitrine]          | Name ------- Preis |
…
[Handy: Leiste unten  Call | Order | Directions]
```

**Baukasten** (`werkzeuge/website/BAUKASTEN.md`):
`A Darker Grotesque + Schibsted Grotesk · B Logo-Paar: Weiß und Schiefer, Butter als einziges Signal · C Speisekarte / Liste · D Geteilt (Text links, hohes Foto rechts) · E Bienen-Flugbahn zeichnet sich (SVG, einmal) · F Live-Öffnungsstatus, Füllpunktlinien als Bienenspur · G Kopfzeile + Vollbild-Menü am Tablet/Handy, Aktionsleiste unten am Handy · H echte Fotos, rechteckig, Bildstreifen · I kein Seitenwechsel-Effekt`

**Bewegung (Steckbrief):** gestrichelte Linie zeichnet sich von links nach rechts, die Biene erscheint am Ende.
Auslöser: Linie zu 60 % sichtbar, einmal. Dauer 1,1 s ease-out, Biene 0,3 s danach. Handy: gleich. Bei „Bewegung
reduzieren“ und ohne JavaScript steht die Linie fertig da. Sonst nur Rückmeldungen (Knopf 120 ms, Menü 240 ms).

**Was die Seite bewusst nicht macht:** kein Vollbildfoto mit Namen unten links, keine Labels über Überschriften,
keine Karten-Raster aus Icon, Titel und Text, keine Einblende-Animationen auf jeder Sektion, kein Karussell, keine
Schreibschrift außer im Logo, keine erfundenen Bewertungen oder Jahreszahlen.

**Regeln 1–11, kurz:** (2) Startseite oben: Name im Logo, was, wo, heutiger Status, Anruf; (6) Butter nur für
Hauptaktionen; (7) nur Fotos des Betriebs; (9) Kopfbild ohne Verzögerung, `width`/`height` an allen Bildern;
(10) Handy zuerst, Aktionsleiste unten; (11) Zeiten, Telefon, Adresse, Preise offen, Bewertungen als Platzhalter.

## Bilder

Alle Fotos stammen von der bestehenden Website des Betriebs (`irp.cdn-website.com/5680399f/…`, Seiten Home,
Cakes, Bea Bea's Signature Cakes, Catering, Wedding, Gallery, The Hive, Birthday Parties, Tea Parties, Dessert After
Dark). Keine KI-Bilder. Zuordnung Datei → Zielname in `bilder.py`. Fotos, auf denen Namen von Privatpersonen
(z. B. Kindernamen auf Torten) zu lesen sind, wurden nicht genommen. Das Logo ist `logo1croppedstroked.jpg` der alten
Seite. Bildrechte: stellt der Betrieb (ORDÉ-AGB § 7), vor einem Auftrag bestätigen lassen.

## Fakten-Freigabeliste

Quelle A = beasweettreats.com (abgerufen 13.12.2026), Unterseite in Klammern.
Quelle B = Evansville Living, „Sweet as Can Bea“, 29.03.2022 (evansvilleliving.com/sweet-as-can-bea/).

| Angabe auf der Seite | Quelle | Zweite Quelle / Status |
|---|---|---|
| Name Bea Sweet Treats, 4111 Merchant Dr., Newburgh, IN 47630 | A (Fuß aller Seiten, Contact) | B (Adresse) ✓ |
| Telefon (812) 454-7728, „bitte nicht texten“ | A (Contact, Fuß) | Handy-Menü der alten Seite ✓ |
| Mail beasweettreats.orders@gmail.com | A (Contact, Tea Parties) | Handy-Menü der alten Seite ✓ |
| Öffnungszeiten Mo zu, Di–Mi 9–5, Do 7–5, Fr 7–6, Sa 8–2, So zu | A (Home, Contact, gleichlautend) | keine zweite Quelle gefunden, bitte bestätigen |
| Mutter und Tochter, Stephanie und Ashley | A (Home, About) | B ✓ |
| Benannt nach Grandma Bea (Urgroßmutter von Ashley) | A (About) | B ✓ |
| Ashley: Sullivan University, Associate Degree Baking and Pastry, Personal Private Chef Certification | A (About) | B (Sullivan University, Private-Chef-Zertifikat) ✓ |
| Ashley: Silbermedaille für ein Schokoladen-Schaustück, Erfahrung in Restaurants, Hotels, Bäckereien | A (About) | nur A |
| Laden an der Merchant Drive seit Dezember 2021 | B | nur B → gelber Platzhalter |
| Zahlungsarten Visa, Mastercard, Discover, Amex, bar, Scheck | A (Symbole im Fuß) | nur A |
| Facebook `beasweettreats812`, Instagram `beasweettreats` | A (Home) | – |
| Signature Cakes: Regeln (keine Änderungen, 24–48 h bei Bestellung Di–Do, nur 6"/8", Vorkasse, wenige GF) | A (Bea Bea's Signature Cakes) | – |
| Signature Cakes: Classic White $52.50/$62.50, The Fudgey $55/$65, Birthday Bash $52.50/$62.50, Christmas Tree Cake Cake $55/$65, Hot Chocolate $55/$65, Red Velvet $55/$65, Orange Cranberry $60/$70, Beschreibungen | A (Bea Bea's Signature Cakes) | – |
| Custom Cakes ab $35, 21 Sorten, Größen und Portionen | A (Cakes) | – |
| Cupcakes ab $30 je Dutzend, alle Sorten außer Marble | A (Cakes) | Widerspruch zu Catering (12er $32.50) → Platzhalter |
| Cookie Cakes ab $12, 8" für 4–6, 12" für 10–16 | A (Cakes) | Preis 12" fehlt → Platzhalter |
| Custom Orders 3–4 Wochen vorher, Anzahlung im Laden/telefonisch, nicht erstattbar, 30 Tage anrechenbar; Anfragen Do–Mo evtl. unbeantwortet | A (Custom Inquiry) | – |
| Hochzeit: Verkostung $15 (Di–Do, Ladenzeit), $18 (nach Ladenschluss), $7.50 (to go mit Telefontermin), Zahlung bei Buchung; 18 Sorten, 10 Füllungen, je bis 4, mehr kostet extra | A (Wedding) | – |
| Catering: 48 h Vorlauf, Preise Frühstück/Bars/Cookies/Variety Boxes/Cupcakes, Mindestmenge ein Dutzend | A (Catering) | Abholzeiten widersprüchlich → Platzhalter |
| Zimtschnecken $6 je Stück, $68 je Dutzend | A (Catering) | – |
| The Hive: $125 / 3 h, 30–35 Gäste; $250 / 3 h 45 min, 40–45 Gäste; Aufbaustunde frei, 10 % Rabatt, keine fremden Backwaren, halbe Anzahlung | A (The Hive) | B (Event-Raum The Hive) ✓ |
| Tea Parties 6–20 Gäste, Tier 1 $145/$215/$300/$365, Tier 2 $215/$310/$415/$515, Leistungen, Menü | A (Tea Parties) | – |
| Birthday Decorating Parties ab 3. Klasse, 6"-Torte je Gast, 8"-Torte, 2 h, ab 8 Personen ab $250 | A (Birthday Parties, `/copy-of-the-hive`) | – |
| Lactation Treats (Hafer, Bierhefe, Leinsamen, wöchentlich wechselnd) | A (Home) | – |
| Weihnachten: Abholung Do 24.12., 8–12 Uhr, Bestellschluss Sa 19.12. | A (`/shop`) | – |
| Dessert After Dark Silvester, Do 31.12., Foodtrucks Hoosier Burger und The Drink Station | A (Home) | Uhrzeit fehlt → Platzhalter |
| Früherer Abend: Chocolate Theme mit Lashbrookes BBQ, 18:30–21 Uhr | A (Dessert After Dark) | – |

Ortszeit für den Öffnungsstatus: Central Time (Warrick County, `America/Chicago`).

## Offene Platzhalter (was der Betrieb liefern oder bestätigen muss)

1. Weihnachts-Vorbestellung: online oder telefonisch? (Startseite)
2. Dessert After Dark an Silvester: Beginn, Ende, Eintritt oder einfach vorbeikommen? (Startseite, Events)
3. Preis für Macarons (Startseite)
4. Seit Dezember 2021 an der Merchant Drive? (Startseite)
5. Zwei bis drei echte Bewertungen zum Zitieren und der Link zur Google-Bewertungsseite (Startseite, About)
6. Preise je Tortengröße, oder bei „ab $35“ bleiben? (Cakes)
7. Cupcakes: $30 oder $32.50 je Dutzend? (Cakes)
8. Preis Cookie Cake 12" (Cakes)
9. Richtpreis je Portion für Hochzeitstorten (Weddings)
10. Catering-Abholzeiten (Catering)
11. Parkplatz am Laden (About)
12. Datenschutzerklärung und AGB: vor dem Start mit dem Betrieb (Privacy, Terms)
13. Bestätigung der Öffnungszeiten (nur eine Quelle) und der Bildrechte

## Prüfung

- `python3 entwuerfe/pruefen.py bea-sweet-treats`: keine Fehler, keine Warnungen; Hinweise: 4 Formular-Attrappen,
  gelbe Platzhalter auf 8 Seiten.
- Ganzseitige Screenshots bei 1440, 390 und 360 px mit „Bewegung reduzieren“: keine waagerechte Scrollbreite, keine
  Konsolenfehler, keine fehlgeschlagenen oder externen Anfragen, alle Bilder geladen.
- Menü am Tablet/Handy: `aria-expanded`, Escape schließt und gibt den Fokus an den Menüknopf zurück, Tab bleibt im
  offenen Menü. Fokus sichtbar (3 px Schiefer, im Dunkeln Butter). Formulare zeigen nach dem Absenden den Hinweis,
  dass nichts verschickt wurde.
- Bewegung: Bienen-Linie zeichnet sich nur ohne „Bewegung reduzieren“.
- Gewicht Startseite (Desktop und Handy mit zweifacher Pixeldichte): rund 0,6 MB.

## Checkliste

```
- [x] 1  Anfrage: Markt (USA, Indiana), Kundenart (lokale Bäckerei), Veit-Prüfung (klein, passt), Seitenzahl (7 + 2 Rechtsseiten), passt zu ORDÉ, Slug bea-sweet-treats
- [ ] 2  Entwurf: gebaut, jede Seite von Hand fertig, Fakten-Freigabeliste,
       pruefen.py ohne Fehler, Desktop/Handy, Link geöffnet, PDF, Mail-Entwurf an Artur
       (erledigt: gebaut, Freigabeliste, pruefen.py, Desktop/Handy, PDF; offen: Push, Link öffnen, Mail-Entwurf)
- [ ] 3  Angebot raus (mit AGB/Widerruf bzw. US-Agreement)
- [ ] 4  Zusage, Auftragsbestätigung mit Briefing-Link
- [ ] 5  Anzahlung da
- [ ] 6  Briefing vollständig
- [ ] 7  Repo angelegt, gebaut, geprüft
- [ ] 8  Vorschau gezeigt, Korrekturrunde erledigt
- [ ] 9  Fall A/B geklärt, alte Seite gesichert, Weiterleitungen, Secrets, umgeschaltet, getestet
- [ ] 10 Abnahmeprotokoll mit Messwerten, Abnahme, Schlussrechnung bezahlt
- [ ] 11 Live, Vorschau-Ordner gelöscht, Übergabe, Referenz und Kundenstimme erfragt
       (mit Pflege-Seite: Anleitung in der Übergabe-Mail, formular_absender gesetzt)
- [ ] 12 Betreuung bis: TT.MM.JJJJ
```
