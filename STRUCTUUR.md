# Structuur nieuwe site: Frituur De Ketel Lochristi

Nog geen ontwerp: enkel wat er komt, in welke volgorde en waarom. Inhoud uit `content/`, foto's uit `assets/`.

## Doel en hoofdactie

- **Doel**: mensen uit Lochristi en omgeving (Zaffelare, Zeveneken, Destelbergen, Wachtebeke) die vandaag frieten willen, laten bestellen bij De Ketel en tonen dat het hier meer is dan een gewone frituur: verse frieten, ambachtelijke kroketten, eigen stoofvlees, Ierse burgers.
- **Hoofdactie**: online bestellen (Unipage, afhalen). Knoptekst: "Bestel online".
- **Tweede actie**: bellen (0477 94 31 16).
- **Wat bezoekers zoeken**: is het nu open, wat kost het, waar is het, kan ik bestellen. Uren en adres staan daarom op elke pagina, hoog op home en in de footer.

## Sitemap

| Pagina | Nieuwe URL | In menu | Oude URL (301) |
|---|---|---|---|
| Home | `/` | logo | `/` |
| Menu | `/menu/` | ja | nieuw |
| Foto's | `/fotos/` | ja | `/fotos/` (blijft) |
| Contact | `/contact/` | ja | `/contact/` (blijft) |
| Bestel online | extern, https://de-ketel.unipage.eu/ | knop rechts | |
| Privacy | `/privacy/` | enkel footer | nieuw (nodig zodra er Google Maps of analytics op staat) |
| | | | `/hello-world/`, `/sample-page/`, `/category/uncategorized/` → 301 naar `/` |

Menu: Menu · Foto's · Contact · **Bestel online** (knop). Op gsm: logo, knop "Bestel online" en een menuknop.

Bewust geen aparte "Over ons"-pagina: de tekst is te kort. Het verhaal komt als één sectie op home. Levert de klant meer (open punt 8), dan kan het later een pagina worden.

## Per pagina

### Home `/`

1. **Hero**: logo of naam "De Ketel" als H1 ("Frituur De Ketel in Lochristi"), slogan "Gevaarlijk lekker", knop "Bestel online" + telefoonnummer. Daaronder een korte regel met vandaag open/gesloten en de uren van vandaag (uit de urentabel). Foto: de burgerstudioreeks op kleur (`burgers/burger-spiegelei-geel.jpg` of `burger-mes-geel-groen-bord.jpg`), of friet als de klant betere foto's levert.
2. **Wat we maken** (de oude hometekst, letterlijk maar opgesplitst): verse frieten, ambachtelijke aardappelkroketten, schotel beenham met verse champignonsaus, eigen bereid stoofvlees, Ierse burgers, snacks, salades, vegetarisch en glutenvrij. Dit worden de USP's als drie à vier korte blokken met foto (`gerechten/friet-burgers-snacks-terras.jpg`, `gerechten/schotel-vlees-saus.jpg`, `burgers/burger-spek-zwart-bord.jpg`, `gerechten/salade-bowl.jpg`). Afsluiten met "Voor ieder wel wat wils." en "Team De Ketel".
3. **Huisspecialiteiten**: vier à zes gerechten met naam, korte omschrijving en prijs uit Unipage (Ketelbekske, Julientje, Romboutje, Pens 'n Fries, Ketelburger plaat, Stoofvleessaus De ketel). Tekstlink "Bekijk het hele menu" naar `/menu/`.
4. **Ook voor wie anders eet**: één rustige regel of strook: vegetarisch en vegan, glutenvrij, halal. (Staat in de oude tekst en het menu; zoekers vragen ernaar.)
5. **Foto's**: strook van vijf à zes foto's (studio-burgers, terras, team), link naar `/fotos/`.
6. **Bezoek ons**: adres, urentabel, kaartje of link naar Google Maps, terras vermelden.
7. **Afsluitende sectie** (gedeeld blok, zie onder).

### Menu `/menu/`

1. **Banner**: H1 "Menu".
2. **Rubrieken** met ankerlinks bovenaan (frieten, burgers, schotels, vers uit de ketel, snacks, kroketten, veggie, glutenvrij, halal, sauzen, broodjes, salades, sweets, dranken, cadeaubon). Per product naam, korte omschrijving en prijs. Allergenen achter een "allergenen"-uitklapper per product of in één tabel onderaan.
3. Regel "Prijzen onder voorbehoud, de actuele prijzen staan in de bestelmodule" met link.
4. **Afsluitende sectie**.

Bron: `_source/bestelplatform/unipage-menu-2026-12-16.md`. Keuze voor de klant (open punt 6): volledig menu met prijzen, of enkel de rubrieken en specialiteiten. Voorstel: volledig, want "frituur lochristi prijzen" en "menu" zijn waar mensen op zoeken. Het menu wordt één gegevensbestand dat `build.py` omzet, zodat een prijswijziging één regel is.

### Foto's `/fotos/`

1. **Banner**: H1 "Foto's".
2. **Galerij** met lightbox, alle 35 foto's, gegroepeerd zonder koppen: eerst gerechten en burgers, dan de zaak (gevel, interieur, terras), dan team. Alt-tekst per foto (de oude site had er geen).
3. **Afsluitende sectie**.

Wegvallen: de dubbele galerij op de oude contactpagina.

### Contact `/contact/`

1. **Banner**: H1 "Contact".
2. **Gegevens**: adres, GSM (klikbaar), WhatsApp (als bevestigd), mail, Facebook, Instagram (als er een account is).
3. **Openingsuren**: tabel, vandaag uitgelicht.
4. **Kaart**: Google Maps (pas laden na klik, wegens privacy) of een statische kaart met link naar routebeschrijving.
5. Geen contactformulier: een frituur wordt gebeld of besteld, niet gemaild. Bestellen gaat via Unipage.
6. **Afsluitende sectie**.

Wegvallen: de fotogalerij van 14 foto's op de oude contactpagina (die staan al op `/fotos/`), het dubbele blok "Informatie" (stond twee keer op dezelfde pagina).

### Privacy `/privacy/`

Korte standaardtekst (welke gegevens, Google Maps, Unipage als externe bestelmodule). Geen banner met tekst eronder, enkel H1 "Privacy". Tekst nog te schrijven en door de klant te bevestigen.

## Terugkerende blokken

- **Nav**: logo links, Menu · Foto's · Contact, knop "Bestel online" rechts. Sticky, dun.
- **Afsluitende sectie** (onderaan elke pagina, één blok): titel (bv. "Honger gekregen?"), knop "Bestel online" en het telefoonnummer. Geen ondertitel.
- **Footer**: logo, adres, telefoonnummer, mail, urentabel, Facebook en Instagram, links Menu · Foto's · Contact · Privacy. "© 2026 Frituur De Ketel". Telefoonnummer altijd zichtbaar.
- **Formulieren**: geen.
- **Open of gesloten**: kleine JS-functie die uit de urentabel "Nu open tot 21:00" of "Morgen open vanaf 12:00" toont, in de hero en op contact. Zonder JS gewoon de tabel.

## SEO van bij het begin

| Pagina | Title | Meta description |
|---|---|---|
| Home | Frituur De Ketel Lochristi: verse frieten en Ierse burgers | Frituur De Ketel in Lochristi (Dorp-Oost 42): verse frieten, ambachtelijke kroketten, eigen stoofvlees en Ierse burgers. Bestel online en haal af. |
| Menu | Menu en prijzen \| Frituur De Ketel Lochristi | Het volledige menu van Frituur De Ketel: frieten, burgers, schotels, snacks, vegetarisch, glutenvrij en halal, met prijzen en allergenen. |
| Foto's | Foto's \| Frituur De Ketel Lochristi | Burgers, schotels, frieten en onze zaak aan Dorp-Oost 42 in Lochristi. |
| Contact | Contact en openingsuren \| Frituur De Ketel Lochristi | Adres, openingsuren en telefoonnummer van Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Bel 0477 94 31 16 of bestel online. |

- **H1** op elke pagina (de oude home had er geen).
- **USP's** op home (sectie 2) en specialiteiten (sectie 3).
- **FAQ**: kort op contact of home, enkel met antwoorden van de klant: kan ik online bestellen, leveren jullie, hebben jullie glutenvrij/vegan/halal, kan ik betalen met kaart, is er parking, verkopen jullie cadeaubonnen.
- **JSON-LD**: `Restaurant` (subtype van LocalBusiness, `servesCuisine` friet/Belgisch) met adres, geo, telefoon, `openingHoursSpecification`, `hasMenu` → `/menu/`, `acceptsReservations: false`, `potentialAction` OrderAction naar Unipage. Op home en contact. `Menu` met `MenuSection` en `MenuItem` op `/menu/`. `FAQPage` waar de FAQ staat. `BreadcrumbList` op subpagina's.
- **Alt-teksten** op alle foto's, beschrijvend (bv. "Ierse burger met spek en spiegelei op een geel bord").
- **Google Bedrijfsprofiel**: uren daar gelijk zetten met de site (zie open punt 2).
- 301's voor de WordPress-restpagina's, sitemap.xml en robots.txt opnieuw.
