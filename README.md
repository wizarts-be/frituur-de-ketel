# Frituur De Ketel Lochristi: nieuwe site

Alles van https://www.deketellochristi.be (binnengehaald 2026-12-16), plus het menu van het bestelplatform. Werkwijze: skill `site-remake` (de Chello-werkwijze). Designskill: hallmark.

```
_source/
  html/                 ruwe HTML van home, foto's, contact (+ 2 WordPress-standaardpagina's)
  css/                  Elementor-CSS van de oude site (standaardkleuren, geen huisstijl)
  wp-uploads/2024/09/   alle originele uploads (35 foto's + 2 logo-uitsneden)
  wp-media-library.txt  pad | grootte | afmeting | alt (alle alt-teksten zijn leeg)
  asset-map.tsv         origineel uploadpad -> nieuw pad in assets/
  bestelplatform/       menu.md en HTML van de Unipage-bestelsite (volledig menu met prijzen en allergenen)
content/
  site-info.md          zaak, contact, uren (2 versies), menu-overzicht, SEO, techniek
  pages/                tekst per pagina, letterlijk, met front matter
assets/
  logo/                 logo, enkel 512 px en 100 px JPG
  images/burgers/       9 burgerfoto's (studio op gele/groene achtergrond + aan tafel)
  images/gerechten/     18 gerechten: friet, schotels, salades, soep, nachos, wafel
  images/zaak/          gevel, interieur, terras, stoepbord, saladbar, sausflessen
  images/team/          team (#deketel good vibes) + portret uitbaatster
  images/sfeer/         muurschildering aardappelzak
STRUCTUUR.md            voorstel structuur nieuwe site (fase 2, tekstversie)
wireframe/              klikbare lo-fi wireframe van die structuur (index, menu, fotos, contact, privacy)
  _build/build.py       bouwt de wireframe uit content/ en het Unipage-menu
  _shots/               screenshots 375 en 1440 px
```

## Open punten voor de klant

1. **Logo**: enkel een 512 px JPG met witte achtergrond online. We hebben het origineel nodig (vector: AI, EPS, SVG of PDF).
2. **Openingsuren spreken elkaar tegen**: de site zegt vrijdag 13:00 – 21:00 en donderdag tot 21:00; het bestelplatform zegt vrijdag 12:00 – 21:30 en donderdag tot 21:15. Welke kloppen? Zijn er vakantiesluitingen of feestdagen om te vermelden?
3. **WhatsApp**: de knop op de huidige site linkt nergens naartoe. Is 0477 94 31 16 ook het WhatsApp-nummer, of laten we WhatsApp weg?
4. **Instagram**: er is enkel een locatiepagina gelinkt. Is er een eigen account?
5. **Mailadres**: veerledw@hotmail.com is een persoonlijk adres. Willen jullie een adres op het eigen domein (bv. info@deketellochristi.be)?
6. **Menu op de site**: het volledige menu (249 producten) staat in Unipage. Tonen we op de site een selectie met prijzen (risico: prijzen raken verouderd) of enkel de rubrieken en huisspecialiteiten met een knop naar bestellen?
7. **Foto's**: de meeste zijn Facebook-exports van 2018 tot 2020 (720 tot 1440 px). De studioreeks burgers op kleur is sterk. Graag de originele bestanden en recente foto's (gevel, interieur, team, friet en kroketten, die er nog niet goed op staan).
8. **Tekst over de zaak**: de huidige tekst is kort. Willen jullie iets vertellen over het verhaal (sinds 2017, wie staat er achter de toog, wat maken jullie zelf)?
9. **Naam uitbaatster**: mogen we de naam en het portret gebruiken op de site?
10. **Levering**: enkel afhalen, klopt dat? Parkeren in de buurt om te vermelden?
11. **Oude WordPress-pagina's** `/hello-world/` en `/sample-page/` staan nog online en in de sitemap; die verdwijnen bij de nieuwe site.
