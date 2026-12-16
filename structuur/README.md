# Structuur: Frituur De Ketel Lochristi

Structuurkaart (geen ontwerp): `index.html`. Vervangt het afgewezen voorstel in `../STRUCTUUR.md` en `../wireframe/` (die blijven onaangeroerd). Feedback per blokcode (G1, H3, K4, P2, A1, …).

## Aanbevolen concept: de kaart is de site

- De homepage **is** de kaart. Erboven één blok "Vandaag" met de status per kanaal (afhalen, leveren, bellen) en een sprong naar het juiste kanaal.
- Al de rest dat geen eten is, staat op `/praktisch/` (uren, afhalen, levering, route, bellen, cadeaubon). Allergenen en dieet staan op `/allergenen/`.
- Weg: fotopagina, "over ons", "wat we maken", huisspecialiteiten-strook, FAQ, afsluitend "Honger gekregen?"-blok.

## Navigatie

- Op mobiel: een kop met de naam en één statuszin, en altijd zichtbaar **Kaart · Praktisch · Allergenen** (geen hamburger). Vast onderaan staan **Bestellen · Bellen**.
- "Bestellen" kiest zelf het kanaal volgens dag en uur: 1 tik naar afhalen, of 2 tikken als ook levering kan.
- Op desktop staat dat allemaal in één kopregel. De inhoud van de kaart blijft dan als kolom naast de lijst staan.

## Kaart (249 producten)

- **Bron:** de kaart wordt automatisch gemaakt uit `de-ketel.unipage.eu/menu.md`, dus de prijzen zijn altijd juist. De site houdt alleen een indelingstabel bij.
- **Indeling:** 9 rubrieken, in de volgorde waarin je een frituurbestelling samenstelt: Friet, Sauzen, Friet van De Ketel, Snacks (7 soorten), Burgers, Uit de ketel en schotels, Salades en broodjes, Voor de groep, Zoet en drinken.
- **Minder rijen (±175 in plaats van 249):**
  - frietmaten op één rij;
  - "speciaal" als tweede prijs op dezelfde rij;
  - halal als eigenschap van een product, niet als kopie;
  - dubbels samengevoegd;
  - sauzen en dranken als naamlijst per prijs.
- Alles staat open in de pagina, zodat de kaart doorzoekbaar blijft.
- **Allergenen** staan bij elk product als tekst. Zijn er geen gegevens, dan staat er "niet gekend, vraag het ons", nooit een lege plek.
- **Bestellen:** tik je op een product, dan opent hetzelfde product in Unipage (`/item/<id>`).

## Nieuwe vondsten

- **Er is een tweede Unipage-winkel voor levering** (`de-ketel-delivery.unipage.eu`): eigen nummer, minimum € 25, levering op di–do-avond. Die is nu alleen te vinden via een kale URL in de welkomsttekst.
- **Allergenen:** 80 producten hebben geen gegevens, waarvan ±56 etenswaren. Een paar gegevens spreken zichzelf tegen (een "vegan" burger met ei, vegan mayo met vis).
- **Unipage-instellingen:** groepsbestelling staat uit, de servicekost is € 0,70 en tijdsloten zijn per 5 minuten.

## Afhankelijkheden (zie deel 11 van de kaart)

- **D1:** de uren zijn bevestigd (ma–do 12–21, vr 13–21, za–zo dicht). Google en Unipage moeten nog gelijkgezet worden.
- **D2:** levering: uren, zone, kosten en welk nummer.
- **D3:** allergenen aanvullen in Unipage.
- **D4:** frituurvet en aparte friteuse. Dit blokkeert de labels glutenvrij, vegan en halal.
- **D5:** parkeren, terras en betaalmiddelen.
- **D6:** verschillende prijzen bij dubbele producten.
- **D7:** testen of de productlinks van Unipage stabiel zijn.
