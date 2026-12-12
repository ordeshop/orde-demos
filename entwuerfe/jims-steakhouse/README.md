# Entwurf Jim's Steak House, Peoria (Illinois)

Kostenloser Gestaltungsvorschlag von ORDÉ, Stand 12.12.2026.
Vorschau: https://ordeshop.github.io/orde-demos/jims-steakhouse/

Bauen: `python3 entwuerfe/jims-steakhouse/build.py` (im Repo-Ordner). Alle Angaben, die mehrfach
vorkommen (Adresse, Telefon, Zeiten, Preis Date Night), stehen einmal oben in `build.py`.

## Umfang

Die bestehende Seite jimssteakhouse.net hat neun Menüpunkte (Home, Menu, Wine Menu, About, Events,
Live Music, Banquet Room, Reservations, Contact). Der Entwurf fasst sie in drei Seiten zusammen,
damit ein Gast alles Wichtige ohne Suchen findet:

| Neue Seite | Enthält von der alten Seite |
|---|---|
| `index.html` (Home) | Home, About, Live Music, Reservations, Contact, Date Night, Teaser Banquet Room |
| `menu.html` (Menu & Wine) | Menu, Wine Menu (der Menüpunkt führt heute auf eine 404-Seite), Bar, Date Night |
| `banquet-room.html` | Banquet Room mit Hors d'oeuvres und Anfrageformular (Attrappe) |
| `privacy.html`, `terms.html` | Platzhalter, der Text kommt vom Betrieb |

Nicht übernommen: die Seite Events (allgemeiner Werbetext ohne Termine) und die Stockfotos
(Feuerwerk, Baseball, Konzert).

## Gestaltungsplan

- **Idee in einem Satz:** Ein Gast sieht im ersten Bildschirm, dass heute geöffnet ist, was Jim's
  ausmacht (dry-aged Steaks, Piano-Bar, Innenstadt) und wie er einen Tisch bekommt.
- **Das Merkmal:** Die Farben kommen aus dem Speisesaal selbst: Mahagoni-Täfelung, grüner Teppich,
  Messing der Leuchter, weiße Tischdecken. Date Night steht mit einem einzigen Preis groß auf Grün.
- **Farben:** Mahagoni #2A1710 (Grund), Mahagoni tief #1C0F0A (Kopf, Fuß), Saalgrün #1D3A2C
  (Flächen), Messing #CDA660 (einzige Akzentfarbe: Anruf-Knopf, Preis), Leinen #F4F1EA
  (Speisekarte), Tinte #24150F (Text auf Leinen).
- **Schriften:** DM Serif Display (Überschriften, Gerichte) und Red Hat Display (Text), lokal als
  woff2, OFL. Das Logo bleibt der bestehende Schriftzug.
- **Baukasten:** A DM Serif Display + Red Hat Display, Satz „als Liste“ · B Volltonflächen im
  Wechsel Mahagoni, Grün, Leinen · C Speisekarte · D geteilt: Text links, Speisesaal rechts ·
  E kein Bewegungsmoment (ruhig wie der Saal) · F Live-Öffnungszeiten (Zeitzone Chicago) · G Kopfzeile,
  am Handy Pille unten mit „Call“ und „Directions“.
- **Bewusst nicht:** keine Einblende-Animationen, keine Karten-Raster, keine Stockfotos, keine
  erfundenen Jahreszahlen oder Bewertungen, keine Preise auf der Speisekarte (der Betrieb hat sie
  wegen der Inflation entfernt).
- **Gegenprüfung Standardlook:** kein Creme-mit-Serife-Look (Grund ist dunkles Holz, Leinen nur
  für die Karte), kein Schwarz-mit-Neon (Akzent ist Messing aus dem Raum), kein Zeitungsraster.
- **Geprüft:** `pruefen.py` ohne Fehler, Screenshots 1440 und 390 px mit „Bewegung reduzieren“,
  kein waagerechtes Scrollen, Handy-Menü mit Tastatur und Escape, Kontrast Messing auf Mahagoni
  und Grün über 4,5 : 1, Tippflächen mindestens 44 px.

## Fakten-Freigabeliste

| Angabe | Wert im Entwurf | Quelle | Stand |
|---|---|---|---|
| Name, Adresse | Jim's Steak House, 110 SW Jefferson Ave, Peoria, IL 61602 | Website (Fuß, Kontakt), Signatur in der Mail des Betriebs | bestätigt |
| Telefon | (309) 673-5300 | Website, Signatur in der Mail des Betriebs | bestätigt |
| E-Mail | jimssteakhouse@gmail.com | Website | übernommen |
| Date Night | $74.95 für zwei | Startseite sagt $74.95, Speisekarte $69.95; Jim's hat am 02.12.2026 per Mail $74.95 bestätigt | bestätigt |
| Inhalt Date Night | Hauswein (Flasche), Bruschetta, 2 × 5 oz Filet, Kartoffel, Salat, Cherries Jubilee | Website, beide Seiten gleich | übernommen |
| Öffnungszeiten | Mo–Sa 16–21 Uhr, So geschlossen | Seite Reservations; Seite Contact sagt „Nightly at 4PM, please call for closing time“ | **gelb, Frage offen** |
| Parken | Niagara Parking Garage | Seite Contact | übernommen |
| Live-Musik | Mi Bonnie 7–10, Do Ed & Judy 7–10, Fr/Sa Harfe 6–8, Fr Ben & Kate ab 8, Sa Ed & Judy ab 8 | Seite Live Music („may vary“) | übernommen, Hinweis steht dabei |
| Renaissance Room | 3. Stock, bis 90 Gäste, eigene Bar | Startseite (3rd Floor), Seite Banquet Room (90 Gäste, Bar) | übernommen |
| Preise Hors d'oeuvres | wie auf der Website | Seite Banquet Room; die Speisekarte sagt, Preise seien wegen Inflation entfernt | **gelb, Frage offen** |
| Geschichte | „more than half a century ago“, dry-aged, corn-fed beef aus Central Illinois | Seite About | übernommen, kein Gründungsjahr genannt |
| Speisekarte, Weine, Bar | wie auf der Website, ohne Essenspreise | Seite Menu | übernommen, Schreibweisen korrigiert (unten) |

**Korrigierte Schreibweisen** (bitte bestätigen): Marlborough, Piedmont, Veuve du Vernay, Prosecco,
Sonoma-Cutrer, Gascón, Greenwing (alte Seite: Greenwig), Pouilly-Fuissé, Goldeneye, Château La Nerthe
Châteauneuf-du-Pape, Stags' Leap, Trivento Golden Reserve Malbec, Penfolds Bin 28 (alte Seite: Ben 28),
Beaulieu Vineyard, Louis M. Martini, Canvasback Cabernet, Taittinger, Veuve Clicquot, Dom Pérignon,
Georges de Latour, Frog's Leap, Silver Oak Alexander Valley, Carmenère, Jumbo Sea Scallops, Rémy,
Flor de Caña, Myers's. „Orin Swift 8 Years in the Desert“ stand doppelt (auch unter Sparkling) und steht
jetzt nur bei den Red Blends. Unklar und unverändert: „Stefano Christiania Pinot Grigio“, „Sella Antica“.

## Was der Betrieb noch liefern müsste

- richtige Öffnungszeiten (ein Wert für alle Seiten)
- ob die Preise der Hors d'oeuvres noch gelten
- Texte für Privacy Policy und Terms of Use
- gern aktuelle Fotos von Speisen (heute gibt es nur zwei Steak-Fotos)

## Checkliste

```
- [x] 1  Anfrage: Markt USA, Restaurant, 3 Seiten, passt zu ORDÉ, Slug jims-steakhouse
- [ ] 2  Entwurf: gebaut, jede Seite von Hand fertig, Fakten-Freigabeliste,
       pruefen.py ohne Fehler, Desktop/Handy, Link geöffnet, PDF, Mail-Entwurf an Artur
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

Fotos und Logo stammen von der bestehenden Website des Betriebs (jimssteakhouse.net).
