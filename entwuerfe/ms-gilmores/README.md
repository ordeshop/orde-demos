# Entwurf Ms. Gilmore's Tea Room & Boutique, Springfield (Missouri)

Kostenloser Gestaltungsvorschlag von ORDÉ, Stand 13.12.2026.
Fertige Seiten: `demos/entwuerfe/ms-gilmores/`

Bauen: `python3 entwuerfe/ms-gilmores/build.py` (im Repo-Ordner). Adresse, Telefon, Mail und beide
Öffnungszeiten stehen einmal oben in `build.py`. `site.css` und `site.js` liegen hier und werden beim Bauen
nach `assets/` kopiert. Bilder, Schriften und Favicon liegen schon unter `assets/`.

## Umfang

Die bestehende Seite msgilmores.com (Wix) hat sieben Menüpunkte und eine versteckte Seite für
Spendenanfragen. Der Entwurf übernimmt alle:

| Neue Seite | Enthält von der alten Seite |
|---|---|
| `index.html` | Home (Einleitungstext, Zeiten, Newsletter „Gilmores Good News“), Kurzfassungen von Tea Room, Bakery, Boutique, Events, Gift Card |
| `menu.html` | Tea Room Menu. Die Karte war auf der alten Seite nur als Bilder da; hier steht sie als Text (abgeschrieben, siehe unten) |
| `bakery.html` | Gilmore's Bakery mit Bestellanfrage (Attrappe), dazu die Tortensorten von der Event-Seite |
| `events.html` | Book Private Party/Event: Räume, Bedingungen, sechs Pakete, Torten, Anfrageformular (Attrappe) |
| `boutique.html` | Window Shopping, 16 Fotos aus dem Laden |
| `gift-cards.html` | Buy Gift Card. Der Kauf läuft heute über Clover und ist nicht nachgebaut, der Knopf ist ein Platzhalter |
| `contact.html` | Contact (Kontaktformular als Attrappe, Parken) und Donations (Formular als Attrappe) |
| `privacy.html` | Platzhalter, der Text kommt vom Betrieb |

Nicht übernommen: das Hintergrundvideo der Startseite (Tasse wird eingeschenkt, Zeiten fest ins Bild
geschrieben), die Werbebanner (Christmas Open House, Spring Merch) und das Foto mit der Auszeichnung
(Text darauf nicht sicher lesbar).

## Gestaltungsplan

- **Idee in einem Satz:** Die gedruckte Speisekarte des Hauses wird zur Website: weiße Bögen auf Schwarz,
  Schreibschrift am Rand, das goldene G mit Krone, und oben sofort, ob Tea Room und Laden heute offen haben.
- **Das Merkmal:** Bögen. Jedes Foto und jeder Teil der Speisekarte steht in einem Rundbogen wie auf der
  Karte des Hauses; am Desktop läuft daneben senkrecht die Schreibschrift („Soup & Sandwich Menu“, „Tea by the Pot“).
- **Farben:** Tinte #121110 (Kopf der Startseite, Speisekarte, Fuß), Papier #FFFFFF (Bögen, Inhalt),
  Nebel #F1F0ED (Wechselfläche), Gold #C9A14A (nur auf Schwarz: Hauptknopf, „& Boutique“, Zierlinie),
  Gold tief #7D5B14 (Zierlinie und Unterstreichung auf Weiß), Platzhalter-Gelb #FFF1A8.
  Herkunft: Logo (Gold-G), Speisekarte (Schwarz-Weiß), Damast-Tischdecken.
- **Schriften:** EB Garamond (Überschriften, Gerichte in Versalien wie auf der Karte, Kursive für Akzente),
  Familjen Grotesk (Text, Knöpfe, Preise), Pinyon Script nur für die senkrechten Randtitel der Speisekarte.
  Alle lokal als woff2, OFL. EB Garamond und Pinyon Script sind neu im Register.
- **Baukasten:** A EB Garamond + Familjen Grotesk (+ Pinyon Script am Rand), Satz „gemischt“ und „senkrecht“
  · B Papier und Tinte mit Gold aus dem Logo · C Fenster (Bögen) und Speisekarte · D Bühne: Bogenfoto in der
  Mitte, Name links, „Today at Gilmore's“ rechts · E kein Bewegungsmoment (nur Hover und Menü) · F
  Live-Öffnungszeiten für zwei Bereiche (Zeitzone America/Chicago) · G Kopfzeile, am Handy Schublade und
  Leiste unten mit Call, Menu, Directions.
- **Bewusst nicht:** kein Vollbildfoto mit Namen unten links, keine Einblende-Animationen, keine gleichen
  Karten mit Icons, keine Labels über Überschriften, keine erfundenen Bewertungen oder Jahreszahlen, keine
  Namen von Inhabern, kein KI-Bild, kein Video.
- **Gegenprüfung Standardlook:** kein Creme mit Serife (reines Weiß und Schwarz wie die Karte des Hauses),
  kein Schwarz mit Neon (Gold aus dem Logo, sparsam), kein Zeitungsraster. Unterscheidet sich von den
  übrigen Entwürfen in Kopf (Bühne mit Bogen), Schrift und Farbe.
- **Geprüft:** `pruefen.py` ohne Fehler; Screenshots 1440, 390 und 360 px mit „Bewegung reduzieren“, alle
  acht Seiten; kein waagerechtes Scrollen; Handy-Menü (Schublade, Escape, Fokus); Konsole ohne Fehler;
  Startseite unter 1 MB Erstladung.

## Fakten-Freigabeliste

Quelle, wenn nicht anders genannt: msgilmores.com, abgerufen am 13.12.2026.

| Angabe | Wert im Entwurf | Quelle | Stand |
|---|---|---|---|
| Name | Ms. Gilmore's Tea Room & Boutique / Gilmore's | Titel und Fuß der Website | übernommen |
| Adresse | 211 E. Commercial St., Springfield, MO 65803 | Kontaktseite, Fuß, gedruckte Speisekarte | übernommen; im Kopf der alten Seite steht „Commerical“, hier korrigiert |
| Telefon | 417.866.7000 | Fuß, Kontaktseite, Speisekarte | übernommen |
| E-Mail | gilmores@msgilmores.com | Fuß der Website (Link richtig) | übernommen, überall richtig verlinkt |
| Zeiten Tea Room | Di–Fr 11–14:30, Sa 10:30–15 | Fuß, Kontaktseite, Video der Startseite | übernommen |
| Zeiten Bakery & Boutique | Di–Sa 10–16 | dieselben Quellen | übernommen |
| Feiertage | – | nicht genannt | **gelb, Frage offen** |
| Reservierung | nur für Events; große Gruppen vorher anrufen | Fuß, Kontaktseite | übernommen |
| Parken | „reserved parking just around the corner“ | Kontaktseite (Karte ohne Straßennamen) | übernommen, genaue Lage **gelb** |
| Slogan | „Where it's always tea time!“ | gedruckte Speisekarte (Bild) | übernommen |
| Einleitung | „From elegant to eclectic…“ und Absatz | Startseite | übernommen, leicht gekürzt |
| Event-Räume | zwei Räume, $75/Stunde, bis 30 und bis 40 Gäste, Geschirr inklusive, Vintage-Hüte | Event-Seite | übernommen |
| Event-Bedingungen | ab 10 Gästen Pakete, Änderungen 24 h vorher, 18 % Trinkgeld, Anzahlung, Telefon Di–Fr 10–16, Beginn 10:30 oder 13:30 | Event-Seite | übernommen |
| Pakete | Premier $20.99, Deluxe $17.99, Standard $15.99, Quiche $15.99, High Tea $15.99, Children's $10.99 | Event-Seite | übernommen |
| Torte 10" | $85, elf Sorten, Füllung +$10, 5 Werktage Vorlauf | Event-Seite | übernommen; ob auch für Abholung bestellbar: **gelb** |
| Bäckerei | Specialty Cakes, Macarons, Holiday Desserts, Lemon Bars, 5 Werktage Vorlauf | Bakery-Seite | übernommen |
| Gutscheine | digital in jedem Betrag per Mail (Clover), QR-Kopie mitbringen, gedruckt per Telefon oder im Laden | Gift-Card-Seite | übernommen; Kauf-Link **gelb** |
| Spenden | Unterstützung von Organisationen in Springfield, Schwerpunkt Innenstadt und Commercial Street; keine Anfragen vor Ort | Seite /donations | übernommen |
| Social Media | instagram.com/msgilmores, facebook.com/msgilmorestearoom | Kopf und Fuß | übernommen |
| Speisekarte | alle Gerichte, Beschreibungen und Preise | vier Bilder auf der Menu-Seite (Soup & Sandwich, Salad/Tea Party/Entrée, Desserts/Drinks, Kid's Menu) | abgeschrieben; Preise **gelb** (aktuell?) |
| Inhaber | – | auf der Website nicht genannt | bewusst weggelassen |

**Beim Abschreiben der Karte angepasst** (bitte bestätigen): „Ooey Gooey Bars $4,99“ und „Truffles $3,25“
als $4.99 und $3.25; bei Macarons ist der Preis im Bild überklebt, lesbar $3.25; „The Three Sister's“ als
„The Three Sisters“; „per addition guest“ als „per additional guest“. Unverändert übernommen: „The Humbolt
Hot Brown“, „Kid's Menu“. Der Erdbeer-Shooter kostet laut Karte $1.99, als Zusatz zu Event-Paketen laut
Event-Seite $1.50; beides steht so an seiner Stelle.

## Was der Betrieb noch liefern müsste

- Feiertage und Schließtage
- genaue Lage des Parkplatzes
- ob die Preise der Speisekarte noch gelten
- Link zum Gutschein-Shop (heute Clover) oder die Entscheidung, ihn zu behalten
- Text der Privacy Policy
- gern aktuelle Fotos aus der Boutique und vom Tea Room

## Checkliste

```
- [x] 1  Anfrage: Markt USA, Tea Room mit Bäckerei und Boutique, 8 Seiten, passt zu ORDÉ, Slug ms-gilmores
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

Fotos und Logo stammen von der bestehenden Website des Betriebs (msgilmores.com).
