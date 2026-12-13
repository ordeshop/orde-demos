# Entwurf: Cafe Arazu & Barazu (Newburgh, Indiana)

Gestaltungsvorschlag für die Website von Cafe Arazu mit der Bar Barazu, 17 West Jennings Street,
Newburgh, IN 47630. Stand 13.12.2026. Sichtbare Texte Englisch (USA), Preise in Dollar, Zeiten mit am/pm.

- Seiten: `demos/entwuerfe/arazu/` → später `https://ordeshop.github.io/orde-demos/arazu/`
- PDF: `entwuerfe/arazu/Entwurf-arazu.pdf` (Desktop und Handy, alle Seiten)
- Bauen: `python3 entwuerfe/arazu/build.py` (Seiten), Bilder einmalig mit `bilder.py` (siehe Kopf der Datei)
- Prüfen: `python3 entwuerfe/pruefen.py arazu`

## Seiten

| Datei | Inhalt |
|---|---|
| `index.html` | Start: Leitsatz, Adresse, heutige Zeit, Bestellen/Anrufen/Route, Text des Hauses, Barazu, Persian Grill |
| `menu.html` | Speisekarte vollständig: Lunch (4 Gänge, 27 Gerichte) und Dinner (7 Gänge, 38 Gerichte) mit Preisen |
| `barazu.html` | Barazu: Einstieg, Bild, Liste der fehlenden Angaben (gelb) |
| `visit.html` | Location & hours: Zeiten je Tag, Adresse, Route, Kontakt, Formular-Attrappe |
| `legal.html` | Privacy und Terms als Platzhalter mit Begründung |
| Order Online | kein eigener Inhalt: alle Knöpfe führen auf den bestehenden Bestelldienst `orders.cake.net/11269067` |

**Weggelassen** (Seiten der bestehenden Website, die nicht in den Entwurf kommen):

- `/arazu-on-main`: Seite ohne Inhalt („There are no items to show here yet“), steht nicht im Menü.
- `/maps`: enthält nur Mustertext des Baukastens (Adresse in San Francisco), steht nicht im Menü.
- „Location and Hours“ ist auf der bestehenden Seite ein Sprung auf der Startseite; im Entwurf eine eigene Seite.
- Die beiden Bannerfotos mit Paisley-Tischdecke auf der Startseite (Mediathek-Kennung `2412f0_…`) stammen nicht
  aus dem Upload-Konto des Betriebs (`e17352_…`); ob es eigene Fotos sind, ist offen. Deshalb nicht verwendet.
- Das Logo (Rasterbild, `e17352_f0e7d09a…png`) ist nicht eingebaut; die Wortmarke „Arazu“ ist in der
  Überschriftenschrift gesetzt. Für die echte Seite das Logo als Vektordatei (SVG/PDF) erfragen.

## Gestaltungsplan

**Die Idee in einem Satz:** Ein Tisch bei Arazu – Wein, geteilte Teller, Gespräch – und daneben alles, was man
für den Besuch braucht, sofort greifbar.

**Das Merkmal:** Der geteilte Kopf: links eine weinrote Fläche in der Farbe des Logos mit dem Leitsatz des Hauses,
rechts der gedeckte Tisch. Dazu Fotos in Bogenform (Startseite, Barazu) und die Speisekarte wie gedruckt, mit
Punktlinie zum Preis.

**Farben** (aus Logo, Olivenzweig im Logo und dem weißen Geschirr auf den Fotos):

| Rolle | Wert | Herkunft |
|---|---|---|
| Weinrot (Flächen, Überschriften) | `#7C2A40` | Fläche des Logos (gemessen: 124/42/64) |
| Weinrot tief (Barazu, Handy-Leiste) | `#4A1426` | dunklere Stufe für den Abend |
| Porzellan (Grund) | `#FBF9F8` | Teller; bewusst kein Creme |
| Tinte (Text) | `#24161C` | |
| Olive (einziger Akzent: heutiger Tag, Fokus) | `#56632A` | Olivenzweig im Logo |
| Rosé (Text auf Weinrot) | `#F3DEE4` | |

**Schriften** (lokal unter `assets/fonts/`, OFL 1.1, Lizenz in `OFL-1.1.txt`):
Gloock (Überschriften, kontrastreiche Antiqua, nahe an den klassischen Versalien des Logos) und
Schibsted Grotesk (Text, sachliche Grotesk). Zusammen 73 KB. Beide noch nicht verwendet; nach Freigabe in
`Business-Handbuch/werkzeuge/website/schriften/SCHRIFTEN.md` und im Register von `BAUKASTEN.md` eintragen.

**Layout:** geteilter Kopf, danach ruhige Abschnitte mit wechselnden Flächen (Porzellan – Weinrot tief – Rosé-Grau –
Weinrot im Fuß). Speisekarte zweispaltig: links Gang und Foto (am Desktop stehen bleibend), rechts die Gerichte.

```
Start (Desktop)                      Menu (Desktop)
+-----------------+----------------+ +------------------------------+
| Weinrot         | Foto Tisch     | | Menu            [Order] gelb |
| Leitsatz (h1)   |                | +--Lunch | Dinner (Reiter)-----+
| Adresse, heute  |                | | Gang  | Gericht ...... $  |
| [Order][Call]   |                | | Foto  | Gericht ...... $  |
+-----------------+----------------+ +------------------------------+
| Text des Hauses        (Bogen)   |
| Barazu (Bogen) auf Weinrot tief  |
| Persian Grill: Liste mit Preisen |
+----------------------------------+
```

**Baukasten:**
`A Gloock + Schibsted Grotesk, Satz „klein und ruhig“ im Text, groß nur im Kopf · B Volltonfläche aus dem Logo
(Weinrot/Weinrot tief) im Wechsel mit Porzellan, Foto bringt die übrige Farbe · C Speisekarte/Liste ·
D Geteilt (links Fläche mit Text, rechts Foto) · E Reiter Lunch/Dinner: Strich wächst unter dem aktiven Reiter ·
F Knöpfe eckig 2 px, Linienknöpfe auf Weinrot, heutige Öffnungszeit · G Kopfzeile oben, am Handy Menü-Knopf plus
feste Leiste unten (Call · Order · Directions) · H Bogenform für zwei Fotos, sonst Rechteck · I kein Seitenwechsel-Effekt`

**Bewusst nicht:** kein Vollbildfoto mit Namen unten links, kein Creme-Hintergrund mit Terrakotta (einer der
drei KI-Standardlooks aus ORDE-STIL), keine Einblende-Animationen, keine Karten mit Icons, keine Labels
über Überschriften, keine Nummern, keine Karte von Google (würde fremde Server laden; stattdessen Link
„Get directions“), keine erfundenen Bewertungen oder Jahreszahlen.

**Gegenprüfung:** Für ein anderes Restaurant käme dieser Plan nicht heraus: Farbe aus dem Logo von Arazu, Text und
Leitsatz des Hauses, Persian Grill mit den persischen Namen als Untertitel. Kopf „geteilt“ und Gloock stehen noch
in keiner Zeile des Registers.

**Stilfamilie und Referenzen:** keine DESIGN.md aus `awesome-design-md` übernommen; Richtung aus ORDE-STIL
(Spur Betriebsseite), `frontend-design`, `impeccable/craft-floor.md` und der Kurzreferenz von `ui-ux-pro-max`.

**Bewegung (der eine Moment):** Speisekarte, Reiter „Lunch | Dinner“ bleiben beim Lesen oben stehen; der Strich unter
dem aktiven Reiter wächst in 220 ms von links (nur `transform`). Auslöser: Lesen des Abschnitts
(IntersectionObserver). Handy: gleich. „Bewegung reduzieren“: Strich springt ohne Übergang, sanftes Scrollen aus.
Sonst bewegt sich nichts außer Farbwechseln bei Hover (180 ms).

## Fakten-Freigabeliste

Quellen: **W** = bestehende Website visitarazu.com (abgerufen 13.12.2026, Startseite, `/cafe-arazu-1` Lunch und
Dinner, `/barazu`); **M** = MapQuest-Eintrag; **B** = Birdeye-Eintrag (zeigt Google-Bewertungen);
**R** = Artikel des Radiosenders WJLT (my1053wjlt.com, 13.03.2026). Das Google-Profil selbst war nicht direkt abrufbar.

| Angabe | Im Entwurf | Quelle | Stand |
|---|---|---|---|
| Name | Cafe Arazu, Bar „Barazu“ | W (Seitentitel, Menüpunkt), M, B | ok |
| Adresse | 17 West Jennings Street, Newburgh, IN 47630 | W, B; M schreibt „Jennings Pl“ | ok (W und B gleich) |
| Telefon | (812) 842-2200 | W, M | ok |
| E-Mail | info@visitarazu.com | W (angezeigter Text). Die Domain hat Mailserver (Google Workspace, MX geprüft) | Link im Entwurf auf diese Adresse; Zustellung nicht getestet |
| Öffnungszeiten | Mo–Sa 11:00 am – 9:00 pm, So 10:00 am – 3:00 pm | W, M, R („seit 9. März sieben Tage geöffnet“) | ok |
| Abweichung Zeiten | Fr/Sa bis 10:00 pm, So geschlossen | B (älterer Stand) | **gelb** auf `visit.html` |
| Leitsatz | „bringing people together through good food“ | W | ok |
| Text des Hauses | „Arazu invites you to sit back …“, „Through food, we discover …“ | W | wörtlich |
| Online bestellen | orders.cake.net/11269067 | W (Knopf „Order Carry-Out and Delivery“) | Bestellseite blockt automatische Abrufe, Ziel nicht geprüft |
| Instagram / Facebook | instagram.com/cafe_arazu, facebook.com/CafeArazu | W | ok |
| Barazu = Bar von Cafe Arazu | „The bar at Cafe Arazu“ | Menüpunkt W, R („full bar program“); Seite `/barazu` ist leer | Lage und Zeiten **gelb** |
| Zwei Terrassen, größere tierfreundlich, Livemusik im Sommer | nur als Frage | R (eine Quelle) | **gelb** |
| Sonntag Brunch | nur als Frage | R | **gelb** |
| Speisekarte, alle Gerichte und Preise | `menu.html`, Startseite (Persian Grill) | W, als Text auf der Seite (kein Bild, kein PDF) | wörtlich übernommen |
| Caprese Burger Platter $15.45 | wie online, mit Frage | W (übrige Platter $15.95) | **gelb** |

**Speisekarte:** Text und Preise stehen auf visitarazu.com als Text (Wix-Speisekarte, Reiter Lunch/Dinner) und
sind von dort übernommen, nicht abgetippt. Unverändert übernommen, zur Durchsicht durch den Betrieb:
Schreibweisen „tziki“, „lavosh“/„lavash“, „Schwarma“/„Shawarma“, „Kalbe“; Suppenpreise als
„Cup $5.95 · Bowl $6.95“ (online zusätzlich ein einzelner Preis $6.95); die Sternchen bei den Salat-Toppings
(„*grilled or fried chicken“, „*smoked salmon“) sind weggelassen, ihre Bedeutung steht nirgends.

## Bilder

Nur Fotos aus der Mediathek der bestehenden Website (Upload-Konto des Betriebs `e17352_…`), keine KI-Bilder.
WebP in 800 px und 1600 px (bzw. Originalbreite, wenn schmaler), mit `srcset`, ohne `loading="lazy"` und
`decoding="async"` (sonst fehlen sie im PDF), Kopfbild mit `fetchpriority="high"`.

| Datei | Motiv | Kennung |
|---|---|---|
| `tisch` | gedeckter Tisch mit Wein und Cocktail (Kopf Startseite) | `24bb3be2…` |
| `bar` | Ausschnitt daraus (Barazu) | `24bb3be2…` |
| `hummus` | Hummus Platter | `6ad8531f…` |
| `kubideh` | Kubideh | `bde27b0e…` |
| `lamm` | Lamb (Sheesh-leek) | `3d90e7c0…` |
| `cigars` | Cuban Cigars | `773ace28…` |
| `suppe` | Soup of the Day | `42ff3f4d…` |
| `burger` | „J Street“ Newburgher | `9230a7b0…` |
| `gyro-salat` | Greek Gyro Salad | `84f8054a…` |
| `lachs` | Old World Mustard Crusted Salmon | `79f00895…` |
| `reis` | Rice of the Day | `3b0fa707…` |

## Was der Betrieb noch liefern muss (gelbe Platzhalter)

1. Schließzeit Freitag und Samstag: 9:00 pm (Website) oder 10:00 pm (ein Verzeichnis)?
2. Ab wann gilt die Dinner-Karte, bis wann Lunch?
3. Sonntag 10 bis 3: gibt es eine Brunch-Karte?
4. Caprese Burger Platter: $15.45 oder $15.95?
5. Barazu: Lage (Raum im Cafe oder eigener Raum/Eingang), Barzeiten, Getränkekarte mit Preisen, Happy Hour/Livemusik,
   zwei bis drei Fotos von Bar und Getränken.
6. Parken, Terrassen (zwei, eine tierfreundlich?), Reservierungen für größere Gruppen.
7. Privacy Policy und Terms (schreibt nicht ORDÉ).
8. Logo als Vektordatei; Freigabe der Fotos (ORDÉ-AGB § 7).

Formular auf `visit.html` ist eine Attrappe (`data-demo`, „In this preview nothing is sent.“).

## Technik

- Statisches HTML, eine CSS- und eine JS-Datei, nichts von fremden Servern, kein Cookie, kein Tracking.
- Adresse, Telefon, Mail, Zeiten und Links stehen nur in `build.py` (`BETRIEB`, `ZEITEN`).
- Die Schrift wird nicht vorgeladen (`rel="preload"`): Über `file://` (Prüfung, PDF) meldet Chromium dafür einen
  CORS-Fehler. Gloock ist 26 KB groß und hat `font-display: swap`.
- Bei `navigator.webdriver` (Screenshots, PDF) steht die Handy-Leiste unten am Seitenende statt über dem Inhalt.
- Heutige Öffnungszeit per JavaScript in der Zeitzone America/Chicago (Newburgh, Warrick County).
- Geprüft: `pruefen.py` ohne Fehler; Screenshots bei 1440, 390 und 360 px mit „Bewegung reduzieren“: kein
  waagerechtes Scrollen, keine Konsolenfehler, keine fehlgeschlagenen Anfragen; Handy-Menü mit `aria-expanded`,
  Escape schließt und gibt den Fokus zurück.

## Checkliste

```
- [ ] 1  Anfrage: Markt, Kundenart, Veit-Prüfung, Seitenzahl, passt zu ORDÉ, Slug
- [ ] 2  Entwurf: gebaut, jede Seite von Hand fertig, Fakten-Freigabeliste,
       pruefen.py ohne Fehler, Desktop/Handy, Link geöffnet, PDF, Mail-Entwurf an Artur
       (gebaut, Fakten-Liste, pruefen.py, Desktop/Handy und PDF erledigt; Link noch nicht online)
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
