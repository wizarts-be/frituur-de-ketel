#!/usr/bin/env python3
"""Bouwt de lo-fi wireframe van Frituur De Ketel (fase 2, structuur).

Geen ontwerp: grijs, kaders, systeemfont. Echte inhoud uit content/ en het
Unipage-menu, zodat testers echte taken kunnen doen.

Gebruik:  python3 wireframe/_build/build.py
Bekijken: cd wireframe && python3 -m http.server 8030
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "wireframe"
MENU_MD = ROOT / "_source/bestelplatform/unipage-menu-2026-12-16.md"

ORDER_URL = "https://de-ketel.unipage.eu/"
TEL = "0477 94 31 16"
TEL_HREF = "tel:+32477943116"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Dorp-Oost+42+9080+Lochristi"
e = html.escape

# Openingsuren: site en Unipage spreken elkaar tegen (open punt 2).
HOURS = [
    ("Maandag", "12:00 – 21:00", None),
    ("Dinsdag", "12:00 – 21:00", None),
    ("Woensdag", "12:00 – 21:00", None),
    ("Donderdag", "12:00 – 21:00", "Unipage: tot 21:15"),
    ("Vrijdag", "13:00 – 21:00", "Unipage: 12:00 – 21:30"),
    ("Zaterdag", "Gesloten", None),
    ("Zondag", "Gesloten", None),
]


def unk(text):
    """Zichtbaar markeren: ontbreekt of tegenstrijdig, klant moet beslissen."""
    return f'<mark class="unk" title="Nog te bevestigen door de klant">{text}</mark>'


def img(asset, label, ratio="4/3", extra=""):
    return (f'<figure class="ph {extra}" style="aspect-ratio:{ratio}" role="img" aria-label="Foto: {e(label)}">'
            f'<span class="ph-x" aria-hidden="true"></span>'
            f'<figcaption><b>Foto</b> {e(label)}<br><code>assets/images/{e(asset)}</code></figcaption></figure>')


def note(title, goal, why):
    return (f'<aside class="note" aria-label="Annotatie"><p class="note-t">{e(title)}</p>'
            f'<p><b>Doel gebruiker:</b> {goal}</p><p><b>Waarom hier:</b> {why}</p></aside>')


def section(sid, label, inner, n, cls=""):
    return (f'<section class="wf {cls}" id="{sid}" data-label="{e(label)}">'
            f'<div class="wrap">{inner}</div>{n}</section>')


def hours_table(highlight=True):
    rows = []
    for i, (d, h, conflict) in enumerate(HOURS):
        val = e(h) + (f' {unk("? " + e(conflict))}' if conflict else "")
        rows.append(f'<tr data-day="{(i + 1) % 7}"><th scope="row">{d}</th><td>{val}</td></tr>')
    return ('<table class="hours' + (' js-today' if highlight else '') + '"><caption class="sr">Openingsuren</caption>'
            + "".join(rows) + "</table>")


def btn_order(label="Bestel online", cls=""):
    return f'<a class="btn btn-primary {cls}" href="{ORDER_URL}" target="_blank" rel="noopener">{label} <span aria-hidden="true">↗</span></a>'


def btn_call(cls=""):
    return f'<a class="btn btn-secondary {cls}" href="{TEL_HREF}">Bel {TEL}</a>'


# ---------------------------------------------------------------- menu data
def parse_menu():
    cats, cur, item = [], None, None
    for line in MENU_MD.read_text(encoding="utf8").splitlines():
        if line.startswith("## ") and cats:
            break
        if line.startswith("### "):
            cur = {"name": line[4:].strip(), "items": []}
            cats.append(cur)
        elif m := re.match(r"- \*\*(.+?)\*\* - (€ [\d,]+)", line):
            item = {"name": m.group(1).strip(), "price": m.group(2), "desc": [], "allergens": ""}
            cur["items"].append(item)
        elif line.startswith("  ") and item:
            t = line.strip()
            if t.startswith("Allergenen:"):
                item["allergens"] = t.split(":", 1)[1].strip()
            elif t and t != "Cadeaubon":
                item["desc"].append(t)
    return cats


def slug(s):
    s = s.lower().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# Volgorde op de site: wat mensen het eerst zoeken bovenaan.
MENU_ORDER = ["Frieten", "Burgers", "Schotels uit De Ketel", "Vers uit de ketel", "Snacks", "Kroketten",
              "Bouletten", "Satés", "Kip Bucket", "Veggie snacks", "Glutenvrij", "Halal snacks", "Sauzen",
              "Warme sauzen", "Broodjes", "Salades", "Voor bij de borrel", "Extra's", "Sweets", "Dranken",
              "Cadeaubon"]

# ---------------------------------------------------------------- shared
NAV = [("menu.html", "Menu"), ("fotos.html", "Foto's"), ("contact.html", "Contact")]


def header(active):
    links = "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''
<div class="wf-bar" role="region" aria-label="Wireframe-balk">
  <span><b>Wireframe</b> Frituur De Ketel · structuur, geen ontwerp</span>
  <label><input type="checkbox" id="toggle-notes" checked> Annotaties tonen</label>
  <span class="legend">{unk("geel")} = nog te bevestigen door de klant</span>
</div>
<a class="skip" href="#main">Naar de inhoud</a>
<header class="site-header" data-label="Nav (sticky)">
  <div class="wrap nav">
    <a class="logo" href="index.html" aria-label="De Ketel, naar home"><span class="logo-ph">LOGO<br><small>rond stempel</small></span><span class="logo-name">De Ketel</span></a>
    <nav aria-label="Hoofdmenu"><ul id="nav-list" class="nav-list">{links}</ul></nav>
    <div class="nav-actions">
      <a class="nav-tel" href="{TEL_HREF}">{TEL}</a>
      {btn_order(cls="btn-sm")}
      <button class="menu-btn" aria-expanded="false" aria-controls="nav-list">Menu</button>
    </div>
  </div>
</header>
<div class="nav-note">{note("Nav (sticky) + vaste balk op gsm", "Altijd binnen één tik kunnen bestellen of bellen, waar je ook bent.",
        "Desktop: logo, Menu · Foto's · Contact, telefoonnummer als tekst en de bestelknop rechts, sticky. Gsm: enkel logo en menuknop bovenaan; Bestel online + Bel staan in een vaste balk onderaan, waar je duim zit. ‘Home’ zit in het logo, zodat het menu drie woorden telt.")}</div>'''


def closing():
    inner = f'''<div class="closing">
  <h2>Honger gekregen?</h2>
  <div class="cta-row">{btn_order()}{btn_call()}</div>
</div>'''
    return section("afsluiter", "Afsluitende sectie", inner,
                   note("Afsluitende sectie (op elke pagina)",
                        "Na het lezen of scrollen meteen de hoofdactie kunnen doen.",
                        "Eén blok: titel, knop, telefoonnummer. Geen ondertitel. Overal dezelfde, zodat het een herkenbaar ‘einde’ wordt."),
                   "closing-sec")


def footer():
    return f'''
<footer class="site-footer" data-label="Footer">
  <div class="wrap foot-grid">
    <div>
      <span class="logo-ph small">LOGO</span>
      <p><b>Frituur De Ketel</b><br>Dorp-Oost 42<br>9080 Lochristi</p>
      <p><a href="{MAPS_URL}" target="_blank" rel="noopener">Route ↗</a></p>
    </div>
    <div>
      <p class="foot-h">Contact</p>
      <p><a href="{TEL_HREF}">{TEL}</a><br>
      <a href="mailto:veerledw@hotmail.com">veerledw@hotmail.com</a> {unk("? eigen domein")}</p>
      <p><a href="https://www.facebook.com/frituurdeketel/" target="_blank" rel="noopener">Facebook</a> ·
      <a href="https://www.instagram.com/explore/locations/1550085455048290/frituur-de-ketel/" target="_blank" rel="noopener">Instagram</a> {unk("? eigen account")}</p>
    </div>
    <div>
      <p class="foot-h">Openingsuren</p>
      {hours_table(False)}
    </div>
    <div>
      <p class="foot-h">Pagina's</p>
      <ul class="plain"><li><a href="menu.html">Menu</a></li><li><a href="fotos.html">Foto's</a></li>
      <li><a href="contact.html">Contact</a></li><li><a href="privacy.html">Privacy</a></li>
      <li><a href="{ORDER_URL}" target="_blank" rel="noopener">Bestel online ↗</a></li></ul>
    </div>
  </div>
  <div class="wrap foot-bottom">© 2026 Frituur De Ketel</div>
  {note("Footer", "Adres, uren en nummer terugvinden zonder te zoeken.",
        "Telefoonnummer altijd in de footer (vaste afspraak). Uren nog eens volledig, want ‘is het open?’ is de meest gestelde vraag.")}
</footer>
<div class="mobile-bar" data-label="Vaste balk gsm">
  {btn_order()}<a class="btn btn-secondary" href="{TEL_HREF}">Bel</a>
</div>'''


def page(fname, title, desc, body, active=None):
    doc = f'''<!doctype html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="wireframe.css">
<script src="wireframe.js" defer></script>
</head>
<body class="show-notes">
{header(active)}
<main id="main">
{body}
{closing()}
</main>
{footer()}
</body>
</html>
'''
    (OUT / fname).write_text(doc, encoding="utf8")


def banner(h1, n):
    return section("banner", "Banner", f'<h1 class="banner-h1">{h1}</h1>', n, "banner")


# ---------------------------------------------------------------- pages
def build_home():
    hero = f'''<div class="hero">
  <div class="hero-text">
    <h1>Frituur De Ketel in Lochristi</h1>
    <p class="slogan">Gevaarlijk lekker</p>
    <p class="status js-status" aria-live="polite">Openingsuren: zie hieronder</p>
    <div class="cta-row">{btn_order()}{btn_call()}</div>
    <p class="small-print">Afhalen aan Dorp-Oost 42, Lochristi · {unk("? enkel afhalen, geen levering")}</p>
  </div>
  {img("burgers/burger-spiegelei-geel.jpg", "Ierse burger met spiegelei op gele achtergrond (of burger-mes-geel-groen-bord.jpg)", "4/3", "hero-img")}
</div>'''
    s1 = section("hero", "Hero", hero, note(
        "Hero",
        "In twee seconden weten: welke frituur, is ze nu open, hoe bestel ik.",
        "H1 met naam en gemeente (SEO, de oude home had geen H1). Status ‘nu open tot …’ beantwoordt de eerste vraag. Bestel online is de primaire knop, bellen de tweede, even groot maar rustiger."))

    usps = [
        ("gerechten/friet-burgers-snacks-terras.jpg", "Verse frieten en ambachtelijke kroketten",
         "Bij de ketel kan u terecht voor verse frieten en heerlijk verse ambachtelijke aardappelkroketten."),
        ("gerechten/schotel-vlees-saus.jpg", "Schotels en eigen stoofvlees",
         "Schotel beenham met verse champignonsaus, eigen bereid stoofvlees…"),
        ("burgers/burger-spek-zwart-bord.jpg", "Ierse burgers", "Onze Ierse burgers …"),
        ("gerechten/salade-bowl.jpg", "Snacks, salades, veggie en glutenvrij",
         "Tal van snacks, salades, vegetarische gerechtjes en glutenvrije snacks."),
    ]
    cards = "".join(f'<li class="card">{img(a, t, "4/3")}<h3>{e(t)}</h3><p>{e(p)}</p></li>' for a, t, p in usps)
    s2 = section("wat-we-maken", "USP's", f'''<h2>Wat we maken</h2>
<ul class="grid-4 plain">{cards}</ul>
<p class="signoff">Voor ieder wel wat wils. Alvast smakelijk eten. Was 't lekker, vertel 't door!<br><b>Team De Ketel</b></p>''',
        note("Wat we maken (USP's)",
             "Snappen waarom De Ketel meer is dan een gewone frituur.",
             "De oude hometekst, letterlijk, opgesplitst in vier blokken met foto. Kopteksten zijn nieuw (uit de tekst afgeleid). Afsluiter ‘Team De Ketel’ houdt de persoonlijke toon."))

    specials = [
        ("Ketelbekske", "€ 14,50", "Friet, pulled pork en spek, afgewerkt met bbq-saus, cheddar en hempsaus. Een explosie van smaken.", "gerechten/friet-pulled-pork-cheddar.jpg"),
        ("Julientje", "€ 12,30", "Friet, kruiden, stoofvleessaus, viandel, mayo en bicky ui.", None),
        ("Romboutje", "€ 12,70", "Frieten, kruiden, stoofvleessaus, mexicano, joppiesaus en bicky ui.", None),
        ("Pens 'n Fries", "€ 13,30", "Friet, stoofvleessaus, Ketelsaus, witte pens, bicky ui.", None),
        ("Ketelburger plaat", "€ 10,50", "Ierse burger, sla, tomaat, rode ui, spiegelei, beenham, licht pittige saus.", "burgers/burger-spiegelei-plank.jpg"),
        ("Stoofvleessaus De ketel", "€ 4,90", "Stoofvleessaus met joppie en bicky ui samen in een potje.", None),
    ]
    rows = "".join(
        f'<li class="dish">{img(a, n, "1/1", "thumb") if a else ""}<div><p class="dish-name">{e(n)}</p><p class="dish-desc">{e(d)}</p></div><p class="price">{p}</p></li>'
        for n, p, d, a in specials)
    s3 = section("specialiteiten", "Huisspecialiteiten", f'''<h2>Huisspecialiteiten</h2>
<ul class="dish-list plain">{rows}</ul>
<p><a class="textlink" href="menu.html">Bekijk het hele menu →</a></p>''',
        note("Huisspecialiteiten",
             "Iets eigens ontdekken en de prijs zien voor je bestelt.",
             "Zes gerechten met ‘Ketel’ of eigen bereiding, met prijs uit Unipage. Enkel tekst + tekstlink naar het menu, geen tweede knop: de bestelknop blijft de enige primaire actie. Foto's enkel waar we een passende foto hebben."))

    s4 = section("anders-eten", "Dieet-strook", '''<ul class="chips plain">
<li><a href="menu.html#veggie-snacks">Vegetarisch en vegan</a></li>
<li><a href="menu.html#glutenvrij">Glutenvrij</a></li>
<li><a href="menu.html#halal-snacks">Halal</a></li>
<li><a href="menu.html#allergenen">Allergenen per gerecht</a></li></ul>''',
        note("Ook voor wie anders eet",
             "Snel checken of er iets is voor mijn dieet of allergie.",
             "Eén rustige strook zonder kop; elke chip springt naar de juiste rubriek op het menu. Staat in de oude tekst en in het menu, en is een vaak gestelde vraag."))

    shots = [("burgers/burger-cheddar-groen.jpg", "Burger op groene achtergrond"),
             ("gerechten/fish-and-chips.jpg", "Fish and chips"),
             ("zaak/terras-parasols.jpg", "Terras met parasols"),
             ("team/team-goodvibes.jpg", "Team De Ketel, #deketel good vibes"),
             ("gerechten/nachos.jpg", "Nachos"),
             ("zaak/interieur-toog-cactus.jpg", "Interieur met toog")]
    strip = "".join(f"<li>{img(a, t, '1/1')}</li>" for a, t in shots)
    s5 = section("fotostrook", "Fotostrook", f'''<h2 class="sr">Foto's</h2>
<ul class="strip plain">{strip}</ul>
<p><a class="textlink" href="fotos.html">Alle foto's →</a></p>''',
        note("Fotostrook",
             "Zin krijgen; zien hoe de zaak en het eten eruitzien.",
             "Zes foto's, scrollbaar op gsm. Geen kop (rust), wel een tekstlink naar de galerij."))

    s6 = section("bezoek", "Bezoek ons", f'''<div class="split">
  <div>
    <h2>Bezoek ons</h2>
    <p><b>Dorp-Oost 42, 9080 Lochristi</b><br>Met terras. {unk("? parking in de buurt")}</p>
    <p><a class="textlink" href="{MAPS_URL}" target="_blank" rel="noopener">Route in Google Maps ↗</a></p>
    {hours_table()}
  </div>
  {img("zaak/gevel-houten-lamellen.jpg", "Gevel met houten lamellen (nieuwe foto gewenst)", "4/3")}
</div>''',
        note("Bezoek ons",
             "Weten waar het is en wanneer ik kan langskomen.",
             "Adres + volledige urentabel, vandaag uitgelicht. Uren voor donderdag en vrijdag zijn tegenstrijdig (geel). Geen ingesloten kaart op home: lichter, en geen cookies nodig."))

    page("index.html", "Frituur De Ketel Lochristi: verse frieten en Ierse burgers",
         "Frituur De Ketel in Lochristi (Dorp-Oost 42): verse frieten, ambachtelijke kroketten, eigen stoofvlees en Ierse burgers. Bestel online en haal af.",
         s1 + s2 + s3 + s4 + s5 + s6)


def build_menu():
    cats = {c["name"]: c for c in parse_menu()}
    order = [n for n in MENU_ORDER if n in cats] + [n for n in cats if n not in MENU_ORDER]
    chips = "".join(f'<li><a href="#{slug(n)}">{e(n)}</a></li>' for n in order)
    blocks = []
    for n in order:
        items = []
        for it in cats[n]["items"]:
            d = " ".join(it["desc"])
            al = (f'<details class="allergens"><summary>Allergenen</summary><p>{e(it["allergens"])}</p></details>'
                  if it["allergens"] else "")
            items.append(f'<li class="dish" data-search="{e((it["name"] + " " + d + " " + n).lower())}">'
                         f'<div><p class="dish-name">{e(it["name"])}</p>'
                         f'{f"<p class=dish-desc>{e(d)}</p>" if d else ""}{al}</div>'
                         f'<p class="price">{it["price"]}</p></li>')
        blocks.append(f'<div class="menu-cat" id="{slug(n)}"><h2>{e(n)} <small>({len(items)})</small></h2>'
                      f'<ul class="dish-list plain">{"".join(items)}</ul></div>')

    s1 = banner("Menu", note("Banner", "Weten op welke pagina ik ben.",
                             "Dunne banner, enkel de paginanaam als H1. Geen zin of pijl eronder (vaste afspraak)."))
    s2 = section("rubrieken", "Rubrieken + zoeken", f'''<div class="menu-tools">
<label class="search"><span>Zoek op het menu</span><input type="search" id="menu-search" placeholder="bv. stoofvlees, bicky, glutenvrij"></label>
<p class="small-print">Prijzen onder voorbehoud. De actuele prijzen staan in de <a href="{ORDER_URL}" target="_blank" rel="noopener">bestelmodule ↗</a>.</p>
</div>
<nav aria-label="Rubrieken"><ul class="chips plain sticky-chips">{chips}</ul></nav>''',
        note("Rubrieken en zoeken",
             "Snel bij ‘mijn’ product en zijn prijs geraken in een lang menu (249 producten).",
             "Horizontale rubriekenbalk die onder de nav blijft plakken (scrollt zijwaarts op gsm). Zoekveld filtert live. Volgorde: wat het meest gezocht wordt eerst (frieten, burgers, schotels)."))
    s3 = section("menu-lijst", "Volledig menu", "".join(blocks) + f'''
<p class="noresult" hidden>Niets gevonden. Bel ons op <a href="{TEL_HREF}">{TEL}</a>.</p>
<div id="allergenen" class="allergen-note"><h2>Allergenen</h2><p>Per gerecht klik je ‘Allergenen’ open. Bron: de bestelmodule (Unipage). {unk("? klant bevestigt dat deze lijst klopt")}</p></div>''',
        note("Volledig menu",
             "Prijs en samenstelling checken, allergenen nakijken, en dan bestellen.",
             "Uit één gegevensbestand (Unipage-export), zodat een prijswijziging één regel is. Allergenen per gerecht ingeklapt, zodat de lijst kort blijft. Geen bestelknop per product: bestellen gebeurt in Unipage (vaste balk onderaan op gsm). Klant kiest nog of het hele menu online mag (open punt 6)."))
    page("menu.html", "Menu en prijzen | Frituur De Ketel Lochristi",
         "Het volledige menu van Frituur De Ketel: frieten, burgers, schotels, snacks, vegetarisch, glutenvrij en halal, met prijzen en allergenen.",
         s1 + s2 + s3, "menu.html")


def build_fotos():
    tsv = (ROOT / "_source/asset-map.tsv").read_text(encoding="utf8").splitlines()[1:]
    paths = [l.split("\t")[1].replace("assets/images/", "") for l in tsv if "/images/" in l]
    group = {"burgers": 0, "gerechten": 0, "sfeer": 1, "zaak": 1, "team": 2}
    paths.sort(key=lambda p: (group.get(p.split("/")[0], 9), p))
    tiles = "".join(
        f'<li><button class="tile" data-i="{i}" data-label="{e(p)}">{img(p, p.split("/")[1].rsplit(".", 1)[0].replace("-", " "), "1/1")}</button></li>'
        for i, p in enumerate(paths))
    s1 = banner("Foto's", note("Banner", "Weten op welke pagina ik ben.", "Enkel H1, zoals op alle subpagina's."))
    s2 = section("galerij", "Galerij", f'''<ul class="gallery plain">{tiles}</ul>
<dialog id="lightbox" aria-label="Foto vergroot"><div class="lb-inner">
<figure class="ph" style="aspect-ratio:4/3"><span class="ph-x"></span><figcaption id="lb-cap"></figcaption></figure>
<div class="lb-nav"><button data-lb="-1">← Vorige</button><span id="lb-count"></span><button data-lb="1">Volgende →</button><button data-lb="close">Sluiten</button></div>
</div></dialog>''',
        note("Galerij met lightbox",
             "Rondkijken: eten, zaak, sfeer.",
             f"Alle {len(paths)} foto's van de oude site, zonder tussenkoppen: eerst eten, dan zaak, dan team. Tik opent groot met vorige/volgende. Elke foto krijgt een echte alt-tekst (de oude site had er geen). Nieuwe foto's van friet, kroketten en gevel gevraagd (open punt 7)."))
    page("fotos.html", "Foto's | Frituur De Ketel Lochristi",
         "Burgers, schotels, frieten en onze zaak aan Dorp-Oost 42 in Lochristi.", s1 + s2, "fotos.html")


def build_contact():
    s1 = banner("Contact", note("Banner", "Weten op welke pagina ik ben.", "Enkel H1."))
    s2 = section("gegevens", "Gegevens en uren", f'''<div class="split">
  <div>
    <h2>Zo bereik je ons</h2>
    <ul class="contact-list plain">
      <li><span class="k">Adres</span> Dorp-Oost 42, 9080 Lochristi · <a href="{MAPS_URL}" target="_blank" rel="noopener">route ↗</a></li>
      <li><span class="k">Bellen</span> <a href="{TEL_HREF}">{TEL}</a></li>
      <li><span class="k">WhatsApp</span> {unk("? zelfde nummer, of weglaten")}</li>
      <li><span class="k">Mail</span> <a href="mailto:veerledw@hotmail.com">veerledw@hotmail.com</a></li>
      <li><span class="k">Bestellen</span> <a href="{ORDER_URL}" target="_blank" rel="noopener">online via de bestelmodule ↗</a> (afhalen)</li>
      <li><span class="k">Socials</span> <a href="https://www.facebook.com/frituurdeketel/" target="_blank" rel="noopener">Facebook</a> · Instagram {unk("? eigen account")}</li>
    </ul>
  </div>
  <div>
    <h2>Openingsuren</h2>
    <p class="status js-status" aria-live="polite"></p>
    {hours_table()}
    <p class="small-print">{unk("? sluitingsdagen en vakanties")}</p>
  </div>
</div>''',
        note("Gegevens en openingsuren",
             "Bellen, de weg vinden of checken of ze open zijn.",
             "Alles klikbaar. Geen contactformulier: een frituur wordt gebeld of er wordt besteld. Uren met ‘vandaag’ uitgelicht; tegenstrijdige uren in geel."))
    s3 = section("kaart", "Kaart", f'''<div class="map-ph" role="img" aria-label="Kaart Dorp-Oost 42 Lochristi">
<p><b>Kaart</b><br>Google Maps laadt pas na een klik (privacy)</p>
<a class="btn btn-secondary" href="{MAPS_URL}" target="_blank" rel="noopener">Toon kaart / route ↗</a></div>''',
        note("Kaart", "Zien waar het precies ligt en een route starten.",
             "Klik-om-te-laden, zodat er zonder toestemming geen Google-cookies zijn."))
    faq = [
        ("Kan ik online bestellen?", f"Ja, via onze <a href='{ORDER_URL}' target='_blank' rel='noopener'>bestelmodule ↗</a>. Je haalt je bestelling af aan Dorp-Oost 42."),
        ("Leveren jullie aan huis?", unk("antwoord klant nodig (vermoedelijk enkel afhalen)")),
        ("Hebben jullie vegetarisch, vegan, glutenvrij of halal?", "Ja: veggie snacks, een vegan burger, glutenvrije frikandel en kaaskroket, en halal snacks. Zie het <a href='menu.html'>menu</a>."),
        ("Kan ik met de kaart betalen?", unk("antwoord klant nodig")),
        ("Is er parking in de buurt?", unk("antwoord klant nodig")),
        ("Verkopen jullie cadeaubonnen?", f"Ja, van € 15 tot € 50, via de <a href='{ORDER_URL}' target='_blank' rel='noopener'>bestelmodule ↗</a>."),
    ]
    items = "".join(f"<details class='faq'><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    s4 = section("faq", "FAQ", f"<h2>Veelgestelde vragen</h2>{items}",
                 note("FAQ", "Een praktische vraag beantwoord krijgen zonder te bellen.",
                      "Enkel vragen met een echt antwoord komen online; gele antwoorden vragen we aan de klant. Krijgt FAQPage-JSON-LD."))
    page("contact.html", "Contact en openingsuren | Frituur De Ketel Lochristi",
         "Adres, openingsuren en telefoonnummer van Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Bel 0477 94 31 16 of bestel online.",
         s1 + s2 + s3 + s4, "contact.html")


def build_privacy():
    s1 = banner("Privacy", note("Banner", "Weten op welke pagina ik ben.", "Enkel H1. Pagina enkel gelinkt in de footer."))
    s2 = section("tekst", "Tekst", f'''<div class="prose">
<div class="text-ph"><b>Tekstblok</b> (nog te schrijven, klant bevestigt)</div>
<ul><li>Wie we zijn: Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi {unk("? ondernemingsnummer")}</li>
<li>Welke gegevens: enkel wat je zelf stuurt (mail, telefoon). Geen formulier op de site.</li>
<li>Bestellen: gebeurt bij Unipage, met hun eigen privacybeleid.</li>
<li>Google Maps: laadt pas na een klik.</li>
<li>Statistieken: {unk("? komt er analytics")}</li></ul></div>''',
        note("Privacytekst", "Weten wat er met mijn gegevens gebeurt.",
             "Kort, in gewone taal. Nodig omdat er Google Maps en een externe bestelmodule zijn."))
    page("privacy.html", "Privacy | Frituur De Ketel Lochristi",
         "Hoe Frituur De Ketel omgaat met je gegevens.", s1 + s2)


if __name__ == "__main__":
    build_home()
    build_menu()
    build_fotos()
    build_contact()
    build_privacy()
    print("Wireframe gebouwd in", OUT)
