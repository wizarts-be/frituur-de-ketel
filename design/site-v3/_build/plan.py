"""Schrijft PLAN.md en plan.html voor site-v3 uit één lijst blokken."""
from pathlib import Path
import html
HIER = Path(__file__).resolve().parents[1]
LIB = "../../research/sectiebibliotheek/img/"
FOTO = "../../assets/images/"

RICHTING = [
    ("Idee", "Rust laten spreken. Per sectie één ding om naar te kijken: een goede foto, een lijst of een zin. Veel witruimte, weinig elementen, geen trucjes. Het karakter komt van hun eigen studiofoto's en van het handgeschreven woordmerk, niet van effecten."),
    ("Ondergrond", "Warm gebroken wit (#F7F4EE) als basis, inkt (#1A1712) voor tekst. Studiogeel (#E6B90A) is het enige accent: de knop Bestel online, de actieve rubriek op de kaart en vandaag in de urentabel. Groen komt alleen nog via de foto's. Geen gekleurde vlakken over de volle breedte meer."),
    ("Letter", "Eén familie: Schibsted Grotesk. Titels in 500 met lichte krimp, tekst in 400, maten in een rustige schaal (15, 17, 21, 28, 40, 64 px). Geen reuzekoppen meer: de grootste titel is de hero, rond 64 px op desktop en 40 op gsm. Prijzen in tabelcijfers zodat ze netjes onder elkaar staan. Fallback Helvetica Neue, geen system-ui."),
    ("Foto's", "Alleen de scherpe studiofoto's (burgers op groen en geel, het bakje op paars, de sauspotjes) en geen zwakke gsm-foto's meer. Ze staan nooit groter dan hun resolutie toelaat: de hero is de enige foto over de volle breedte. Weg: de uitgesneden mes-burger, de cactusfoto met de kraan, de vage frietfoto, de beenham op het BITE ME-papier en de gevelfoto."),
    ("Beweging", "Bijna niets en dat is de bedoeling. De hero-foto komt zacht in beeld (vervagen in 600 ms). Secties schuiven bij het scrollen 8 px omhoog terwijl ze verschijnen, één keer. Onderlijnen en knoppen reageren rustig op hover. Geen clip-onthullingen, geen wisselende foto's, geen scroll-jacking. Bij reduced motion staat alles meteen op zijn plaats."),
    ("Niet gebruikt", "Labels, stempels, postzegels, tickets, polaroids, stickers, scheve elementen, statusstip, reuzewoordmerk in de voet, twee gelijke tegels, zin met miniatuurfoto's, gelijke rijen van drie of vier blokken met een dikke lijn eronder."),
]

BLOKKEN = [
    # (pagina, blok, ids, fotos, beschrijving, waarom rustig)
    ("Alle pagina's", "Navigatie (sticky)", ["HEADER-07"], [],
     "Een lichte balk van 64 px op het gebroken wit (56 op gsm), met een haarlijn eronder zodra je scrolt. Links het woordmerk De Ketel in inkt, klein. Daarnaast Kaart, Praktisch, Allergenen in gewone tekst met een dunne onderlijn bij hover en op de huidige pagina. Rechts een korte status in grijs (\"Open tot 21u\") en één compacte gele knop Bestel online. Op gsm: woordmerk en de drie links, de status en de knop zitten in de balk onderaan.",
     "Licht in plaats van een zwart blok, geen hoekblok over de volle hoogte, alles op één lijn. Zoals Maison Dandoy: de nav valt weg tot je hem zoekt."),
    ("Alle pagina's", "Gsm-balk", ["MOBILEBAR-01"], [],
     "Een witte balk onderaan met een haarlijn erboven. Links de status in twee korte regels, rechts Bel (omlijnd) en Bestel online (geel). Tikdoelen van 48 px.",
     "Dezelfde functie als in v2, maar licht en stil: het oog gaat naar de ene gele knop."),
    ("Alle pagina's", "Voet", ["FOOTER-07", "FOOTER-06"], [],
     "Een rustige voet op inkt, in twee kolommen. Links het adres en het telefoonnummer als twee duidelijke regels (adres linkt naar de route). Rechts de links (Kaart, Praktisch, Allergenen, Facebook, Privacy). Daaronder één dunne lijn met het copyright. Geen uren (die staan erboven op home en op Praktisch), geen reuzewoordmerk.",
     "Twee groepen, geen herhaling van het blok erboven, en het neemt weinig hoogte in."),
    ("Home", "Hero", ["HERO-12"], ["burgers/burger-spek-groen.jpg"],
     "Hun groene studiofoto van de burger met spek, over de volle breedte, ongeveer 80% van het scherm hoog. Linksboven op het lege groen: de titel \"Gevaarlijk lekker.\" (64 px, inkt), één zin \"Frituur in Lochristi. Haal af aan Dorp-Oost 42, maandag tot vrijdag.\" en één gele knop Bestel online. Verder niets: geen tweede link, geen status (die staat al in de nav). Op gsm staat de foto bovenaan en de tekst eronder op het wit.",
     "Eén foto, één zin, één knop. De burger staat in het midden van het beeld en de tekst op de lege studioachtergrond, dus niets overlapt."),
    ("Home", "Wat je bij ons haalt (USP's)", ["USP-11", "INFO-08"], ["zaak/sausflessen-potjes.jpg"],
     "Links de scherpe foto van de saustoog met de potjes, over de halve breedte tot tegen de rand. Rechts een korte titel \"Wat je bij ons haalt\" en een lijst van vier regels met een fijne lijn ertussen, telkens het ding links en het detail rechts: Verse friet, vier maten van € 3,40 tot € 5,20. Kroketjes, van verse aardappelen, € 0,70 per stuk. Sauzen, 31, koud en warm. In Lochristi, sinds 2017. Geen iconen, geen vinkjes.",
     "Vervangt de zin met miniatuurfoto's. Eén beeld en één lijst die je in vijf seconden leest."),
    ("Home", "Van het huis", ["PRODUCT-09"], ["burgers/burger-spiegelei-geel.jpg", "gerechten/friet-pulled-pork-cheddar.jpg", "gerechten/fish-and-chips.jpg"],
     "Zoals Vitsoe: één groot blok en twee kleinere eronder. Bovenaan de Ketelburger plaat: de gele studiofoto (breed) met links naam, één zin over wat erin zit, de prijs en een link \"Op de kaart\". Daaronder, kleiner en naast elkaar: het Ketelbekske en de Fish & chips, elk met foto, naam en prijs. De beenham op het BITE ME-papier valt weg. Op gsm staan ze onder elkaar.",
     "Eén duidelijke hoofdrol en twee bijrollen, geen strook van drie gelijke kolommen, geen groen vlak."),
    ("Home", "De kaart", ["MENU-01"], [],
     "De titel \"De kaart\" (40 px) en één zin. Daaronder een lijst van negen rubrieken als nette tabel: naam, wat erin zit, vanaf-prijs, met strikt uitgelijnde kolommen. Hover geeft een zachte achtergrond en een pijl. Geen wisselende foto ernaast (de frietfoto was vaag). Onder de lijst een gewone link \"Allergenen per product\" in plaats van een rij die een prijs moest zijn.",
     "Een lijst die rust geeft omdat alles op dezelfde lijn staat. De foto's zitten al in de blokken erboven."),
    ("Home", "Uren en adres", ["INFO-08", "FOOTER-07"], [],
     "Twee kolommen op het wit, zonder foto. Links de status als korte zin (\"Vandaag open tot 21u.\"), de melding over de nieuwe uren en de urentabel met vandaag in het vet en een gele lijn ervoor. Rechts het adres, de link naar de route en het telefoonnummer. Het staat hier één keer, de voet herhaalt de uren niet.",
     "Lijsten in plaats van een geel vlak met een foto. Het antwoord op de vraag \"zijn ze open?\" is het eerste wat je ziet."),
    ("Kaart", "Paginakop", ["MENU-01"], [],
     "\"De kaart\" (64 px) met één regel eronder: \"Prijzen van 16 december 2026. Bij elk product staat wat erin zit.\" Meer niet.",
     "Twee regels en dan het eten, zoals de klant wou."),
    ("Kaart", "Rubriekbalk (sticky)", ["MENU-03"], [],
     "Een slanke balk (48 px) onder de navigatie met de negen rubrieken als gewone tekst. De huidige rubriek krijgt een gele onderlijn van 2 px. Op gsm veeg je horizontaal.",
     "Geen geel blok achter de actieve rubriek meer, alleen een lijn."),
    ("Kaart", "Rubrieken", ["MENU-03", "MENU-04", "ALLERGEN-01"], ["burgers/burger-cheddar-groen.jpg", "gerechten/friet-salade-rood.jpg", "gerechten/bakje-paars.jpg"],
     "De lijststructuur die de klant goed vond blijft: titel en één zin in een smalle linkerkolom die blijft staan, de producten rechts met puntlijn, prijs en een kleine regel \"Bevat ...\". Nieuw: geen vierkante foto meer links. Alleen bij de rubrieken met een echte studiofoto (Burgers, Salades en broodjes, Van de Ketel) staat bovenaan de lijst één brede foto (16:9, breedte van de lijst, dus scherp). De andere rubrieken hebben geen foto. Op gsm gaat de puntlijn weg en staat de prijs rechts van de naam. Onbekende allergenen krijgen overal dezelfde zin: \"Allergenen: vraag het ons.\" Opmerkingen voor de bouwer (\"twee prijzen, te bevestigen\", \"wordt nagekeken\") staan niet meer op de site maar in KEUZES.md.",
     "Foto's zitten in de lijst in plaats van ernaast te hangen. Waar er geen goede foto is, staat er geen."),
    ("Praktisch", "Paginakop", ["INFO-09"], [],
     "\"Praktisch\" (64 px) en één zin: \"Alles over afhalen, uren en bereikbaarheid.\"",
     "Kop zoals op de andere pagina's."),
    ("Praktisch", "Eén lijst met alles", ["INFO-09", "INFO-08", "FAQ-08"], [],
     "Eén kolom van rijen, telkens een label links (20%) en het antwoord rechts, met een fijne lijn ertussen: Vandaag, Openingsuren (de tabel), Adres (met route), Bellen, Online bestellen, Afhalen, Betalen, Servicekost, Levering, Cadeaubon. Adres en telefoon staan hier één keer. Wat nog niet bevestigd is (parkeren, terras, betalen aan de toog) staat er niet: dat komt in KEUZES.md. Geen foto (de cactusfoto valt weg).",
     "Vervangt de rijen van drie en vier blokken met een dikke lijn. Eén lijst leest als een dienstregeling, zoals bij het Stedelijk."),
    ("Allergenen", "Paginakop", ["MENU-01"], [],
     "\"Allergenen\" (64 px) en \"Twijfel je? Bel 0477 94 31 16 voor je bestelt.\"",
     "Kop zoals op de andere pagina's."),
    ("Allergenen", "Wat vermijd je?", ["ALLERGEN-02", "ALLERGEN-05"], [],
     "Een afgewerkt paneel op een zachte grijze ondergrond (#EFEBE3), op de breedte van de inhoud. De titel \"Wat vermijd je?\" (28 px) en de 14 allergenen als nette keuzevakjes in een raster van 7 kolommen op desktop en 2 op gsm: een vierkantje dat zich vult met een vinkje, met de naam ernaast. Daaronder een rustige regel met de uitkomst (\"136 producten zonder noten. 11 bevatten het. Van 40 weten we het niet.\") en de schakelaar \"Verberg wat het bevat\". Die regel blijft bovenaan staan tijdens het scrollen. Een link \"Wis keuze\" zet alles terug.",
     "Een formulier dat af is: dezelfde breedte en hetzelfde ritme als de rest, in plaats van witte pillen op een geel vlak."),
    ("Allergenen", "Lijst per product", ["ALLERGEN-05", "ALLERGEN-01"], [],
     "Per rubriek een tabel zoals een technische fiche: product links, \"bevat\" rechts, met een fijne lijn ertussen. Wat je vermijdt wordt doorgestreept of verborgen. Onbekend staat er als \"vraag het ons\", nooit leeg.",
     "Twee kolommen die je kan scannen, in plaats van drie smalle kolommen met losse regels."),
    ("Allergenen", "Vragen en dieet", ["FAQ-08"], [],
     "Onderaan één lijst van korte vragen en antwoorden, met dezelfde opmaak als op Praktisch (vraag links, antwoord rechts): Bakken jullie apart? Wat betekent vraag het ons? Kloppen de gegevens? Zonder gluten, Vegetarisch, Vegan, Halal, elk met de waarschuwing eerst.",
     "Eén vorm voor alle uitleg. Geen kolommen van vier met een lijn eronder."),
    ("Privacy", "Tekst", ["MENU-02"], [],
     "Een smalle kolom gewone tekst met tussentitels, zoals drukwerk.",
     "Niets extra."),
    ("404", "Weg terug", ["HERO-10"], [],
     "\"Deze pagina staat niet op de kaart.\" (40 px) en drie links: Home, De kaart, Bestel online.",
     "Kort en duidelijk."),
]

def md():
    out = ["# Plan v3, Frituur De Ketel (ter goedkeuring, nog niets gebouwd)", "",
           "Rustig, modern, premium. Gebouwd in `design/site-v3/`, v2 blijft staan om te vergelijken.",
           "Visueel plan met de referentiebeelden: `design/site-v3/plan.html`.", "", "## Richting", ""]
    out += [f"- **{k}.** {v}" for k, v in RICHTING]
    huidig = None
    for pag, blok, ids, fotos, besch, waarom in BLOKKEN:
        if pag != huidig:
            out += ["", f"## {pag}", "", "| Blok | ID | Hoe het eruitziet | Waarom rustig |", "|---|---|---|---|"]
            huidig = pag
        f = (" Foto: " + ", ".join(f"`{x}`" for x in fotos) + ".") if fotos else ""
        out.append(f"| {blok} | {' + '.join(ids)} | {besch}{f} | {waarom} |")
    out += ["", "## Wat er gebeurt met de feedback", "",
            "| Punt | In v3 |", "|---|---|",
            "| Hero te druk | Eén foto, titel, zin, één knop (HERO-12). Geen mes vóór de letters. |",
            "| Sectie 2 typisch AI | Vervangen door één foto en een lijst van vier regels (USP-11 + INFO-08). |",
            "| Footer-woordmerk | Weg. Twee rustige kolommen op inkt (FOOTER-07 + FOOTER-06). |",
            "| Kaart: vierkante foto links | Weg. Alleen brede, scherpe foto's in de lijst bij drie rubrieken (MENU-04). |",
            "| Praktisch: rijen van vier | Eén lijst met label links en antwoord rechts (INFO-09). Placeholders en cactusfoto weg. |",
            "| Wat vermijd je? onaf | Afgewerkt paneel met keuzevakjes, uitkomst en wis-knop (ALLERGEN-02 + ALLERGEN-05). |",
            "| Navbar voelt slecht | Lichte, slanke balk met haarlijn en één kleine gele knop (HEADER-07). |",
            "| Bouwnotities zichtbaar | Weg van de site, naar KEUZES.md. Eén vaste zin: \"Allergenen: vraag het ons.\" |",
            "| Adres en telefoon 4 keer | Op elke pagina hoogstens in het blok en in de voet. Voet zonder uren. |",
            "| Index scheef, per product in prijskolom | Tabel met vaste kolommen, Allergenen als gewone link eronder. |",
            "| Vage foto's, BITE ME, cactus | Niet gebruikt. |",
            "| Hero herhaalt Bestel online | De zin zegt waar en wanneer, de knop zegt wat je doet. |",
            "| Van De Ketel | \"Van de Ketel\". |",
            "| Puntlijn alleen op gsm, uren in voet | Puntlijn weg op gsm, uren niet meer in de voet. |",
            "| system-ui | Weg uit de fallback. |", ""]
    (HIER / "PLAN.md").write_text("\n".join(out))

def page():
    e = html.escape
    css = """
:root{--bg:#f7f4ee;--ink:#1a1712;--grijs:#5a554c;--lijn:rgba(26,23,18,.14);--geel:#e6b90a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Helvetica Neue",Helvetica,Arial,sans-serif}
.w{max-width:1180px;margin:0 auto;padding:56px 32px}
h1{font-size:44px;line-height:1.05;font-weight:500;letter-spacing:-.02em;margin:0 0 12px}
h2{font-size:26px;font-weight:500;letter-spacing:-.01em;margin:72px 0 8px;padding-top:24px;border-top:1px solid var(--ink)}
h3{font-size:19px;font-weight:600;margin:0}
.lead{max-width:62ch;color:var(--grijs);font-size:18px;margin:0 0 32px}
dl{display:grid;grid-template-columns:150px 1fr;gap:0;margin:24px 0 0}dt,dd{margin:0;padding:12px 0;border-bottom:1px solid var(--lijn)}dt{font-weight:600}dd{color:#2b2720;max-width:75ch}
.blok{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:40px;padding:40px 0;border-bottom:1px solid var(--lijn)}
.ids{font-size:13px;color:var(--grijs);margin:4px 0 14px;font-variant-numeric:tabular-nums}
.besch{margin:0 0 12px}.waarom{margin:0;color:var(--grijs)}.waarom b{color:var(--ink);font-weight:600}
.refs{display:grid;gap:12px}.refs figure{margin:0}.refs img{width:100%;display:block;border:1px solid var(--lijn);max-height:460px;object-fit:cover;object-position:top}
.refs figcaption{font-size:13px;color:var(--grijs);margin-top:4px}
.fotos{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}.fotos img{height:110px;width:auto;display:block}
.tabel{width:100%;border-collapse:collapse;margin-top:16px}.tabel td{padding:10px 0;border-bottom:1px solid var(--lijn);vertical-align:top}.tabel td:first-child{width:30%;font-weight:600;padding-right:24px}
@media(max-width:800px){.blok{grid-template-columns:1fr}dl{grid-template-columns:1fr}dt{border:0;padding-bottom:0}}
"""
    p = [f'<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Plan v3 | Frituur De Ketel</title><style>{css}</style></head><body><main class="w">',
         '<h1>Plan versie 3: rustig, modern, premium</h1>',
         '<p class="lead">Per sectie één ding om naar te kijken. Veel witruimte, één lettertype, één accentkleur, alleen scherpe foto\'s. Nog niets gebouwd: dit is ter goedkeuring. Versie 2 blijft staan om te vergelijken.</p>',
         '<dl>' + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in RICHTING) + '</dl>']
    huidig = None
    for pag, blok, ids, fotos, besch, waarom in BLOKKEN:
        if pag != huidig:
            p.append(f"<h2>{e(pag)}</h2>"); huidig = pag
        refs = ""
        for i in ids:
            if i.startswith("MOBILEBAR"):
                refs += f'<figure><img src="{LIB}{i}-m.jpg" alt="Referentie {i}" style="object-position:bottom;max-width:320px"><figcaption>{i} (gsm, onderkant)</figcaption></figure>'
                continue
            refs += f'<figure><img src="{LIB}{i}-d.jpg" alt="Referentie {i}"><figcaption>{i}</figcaption></figure>'
        ft = ""
        if fotos:
            ft = '<div class="fotos">' + "".join(f'<img src="{FOTO}{f}" alt="{e(f)}" loading="lazy">' for f in fotos) + "</div>"
        p.append(f'<section class="blok"><div><h3>{e(blok)}</h3><p class="ids">{" + ".join(ids)}</p>'
                 f'<p class="besch">{e(besch)}</p><p class="waarom"><b>Waarom rustig.</b> {e(waarom)}</p>{ft}</div>'
                 f'<div class="refs">{refs}</div></section>')
    p.append("</main></body></html>")
    (HIER / "plan.html").write_text("\n".join(p))

md(); page(); print("ok")
