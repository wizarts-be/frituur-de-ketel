"""Bouwt site-v3 van Frituur De Ketel (statische HTML, rustig en modern).

python3 design/site-v3/_build/build.py

Elke sectie draagt data-section="<ID>" uit research/sectiebibliotheek (tweede ID in data-section-extra).
Alle interne links zijn relatief (GitHub Pages onder een subpad).
De kaart komt uit menu.py (Unipage-export van 16-12-2026). Bouwnotities uit die export komen
niet op de site: ze staan in KEUZES.md. Producten waarvan de gegevens nog nagekeken worden,
tonen we als "vraag het ons" (nooit leeg, nooit een onzekere "Bevat").
"""
import html
import json
import re
from pathlib import Path

from menu import kaart, VOLGORDE_14

SITE = Path(__file__).resolve().parents[1]
ROOT = SITE.parents[1]
LIB = ROOT / "research/sectiebibliotheek"

UNIPAGE = "https://de-ketel.unipage.eu/"
DELIVERY = "https://de-ketel-delivery.unipage.eu/"
TEL = "tel:+32477943116"
TEL_TXT = "0477 94 31 16"
MAPS = "https://www.google.com/maps/search/?api=1&query=Frituur+De+Ketel+Dorp-Oost+42+9080+Lochristi"
FB = "https://www.facebook.com/frituurdeketel/"
DOMEIN = "https://www.deketellochristi.be"
DATUM = "16 december 2026"
UREN_KORT = "Ma tot do 12 tot 21u, vr 13 tot 21u"
ONBEKEND = "Allergenen: vraag het ons."

e = html.escape

HOORN = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
         '<path d="M6.6 3.5 9.4 7c.4.5.4 1.2 0 1.7l-1.6 1.9a13 13 0 0 0 5.6 5.6l1.9-1.6c.5-.4 1.2-.4 1.7 0l3.5 2.8'
         'c.5.4.6 1.1.2 1.6l-1.6 2.2c-.5.6-1.3.9-2 .7C9.5 20.2 3.8 14.5 2.1 6.9c-.2-.8.1-1.6.7-2L5 3.3'
         'c.5-.4 1.2-.3 1.6.2Z" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')
PIJL = ('<svg class="ico ico--pijl" viewBox="0 0 20 20" aria-hidden="true" focusable="false">'
        '<path d="M4 10h11M11 6l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')

BIB = {}
for f in (LIB / "data").glob("*.json"):
    for s in json.loads(f.read_text()):
        BIB[s["id"]] = {"naam": s["name"], "site": s["site"], "img": s["images"][0].replace("img/", "")}

DAGEN = [("Maandag", 1, 12, 21), ("Dinsdag", 2, 12, 21), ("Woensdag", 3, 12, 21), ("Donderdag", 4, 12, 21),
         ("Vrijdag", 5, 13, 21), ("Zaterdag", 6, None, None), ("Zondag", 0, None, None)]


def sec(ids):
    ids = ids.split()
    a = f'data-section="{ids[0]}"'
    if len(ids) > 1:
        a += f' data-section-extra="{" ".join(ids[1:])}"'
    return a


def img(r, name, widths, alt, cls="", sizes="100vw", lazy=True):
    from PIL import Image
    ws = sorted(widths)
    w, h = Image.open(SITE / f"assets/img/{name}-{ws[-1]}.webp").size
    srcset = ", ".join(f"{r}assets/img/{name}-{x}.webp {x}w" for x in ws)
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{r}assets/img/{name}-{ws[-1]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}"{load}>')


def urentabel():
    rijen = "".join(f'<tr data-dag="{nr}"><th scope="row"><span>{n}</span></th><td>{f"{o} tot {c}u" if o else "Gesloten"}</td></tr>'
                    for n, nr, o, c in DAGEN)
    return f'<table class="uren"><caption class="sr">Openingsuren per dag</caption><tbody>{rijen}</tbody></table>'


# ---------- gedeelde delen ----------
def kop(r, actief):
    links = [("Kaart", "menu/", "menu"), ("Praktisch", "praktisch/", "praktisch"), ("Allergenen", "allergenen/", "allergenen")]
    li = "".join(f'<li><a href="{r}{h}"{" aria-current=" + chr(34) + "page" + chr(34) if k == actief else ""}>{n}</a></li>'
                 for n, h, k in links)
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="kop" {sec("HEADER-07")}>
  <div class="kop__in">
    <a class="kop__merk" href="{r or './'}" aria-label="De Ketel, naar de startpagina"><span class="woordmerk" aria-hidden="true"></span></a>
    <nav class="kop__nav" aria-label="Hoofdmenu"><ul>{li}</ul></nav>
    <p class="kop__status" data-status="kop">{UREN_KORT}</p>
    <a class="knop knop--klein kop__bestel" href="{UNIPAGE}">Bestel online</a>
  </div>
</header>'''


def tray():
    return f'''<nav class="tray" aria-label="Bestellen of bellen" {sec("MOBILEBAR-01")}>
  <p class="tray__status" data-status="tray">{UREN_KORT}</p>
  <a class="tray__bel" href="{TEL}">{HOORN}<span>Bel</span></a>
  <a class="knop tray__bestel" href="{UNIPAGE}">Bestel online</a>
</nav>'''


def voet(r):
    return f'''<footer class="voet" {sec("FOOTER-07 FOOTER-06")}>
  <div class="voet__in">
    <div class="voet__zaak">
      <p class="voet__naam">Frituur De Ketel</p>
      <p><a href="{MAPS}">Dorp-Oost 42, 9080 Lochristi</a></p>
      <p><a href="{TEL}">{TEL_TXT}</a></p>
    </div>
    <nav aria-label="Voet">
      <ul class="voet__links">
        <li><a href="{r}menu/">Kaart</a></li>
        <li><a href="{r}praktisch/">Praktisch</a></li>
        <li><a href="{r}allergenen/">Allergenen</a></li>
        <li><a href="{FB}">Facebook</a></li>
        <li><a href="{r}privacy/">Privacy</a></li>
      </ul>
    </nav>
  </div>
  <p class="voet__klein">© 2026 Frituur De Ketel. Prijzen van {DATUM}.</p>
</footer>'''


ZAAK_LD = {
    "@context": "https://schema.org", "@type": "FastFoodRestaurant", "@id": f"{DOMEIN}/#zaak",
    "name": "Frituur De Ketel", "alternateName": "De Ketel", "slogan": "Gevaarlijk lekker",
    "url": f"{DOMEIN}/", "image": [f"{DOMEIN}/assets/img/og-de-ketel.jpg"], "telephone": "+32477943116",
    "address": {"@type": "PostalAddress", "streetAddress": "Dorp-Oost 42", "postalCode": "9080",
                "addressLocality": "Lochristi", "addressRegion": "Oost-Vlaanderen", "addressCountry": "BE"},
    "servesCuisine": ["Belgisch", "Frieten", "Burgers"], "priceRange": "€",
    "acceptsReservations": False, "hasMenu": f"{DOMEIN}/menu/",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"],
         "opens": "12:00", "closes": "21:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "13:00", "closes": "21:00"}],
    "potentialAction": {"@type": "OrderAction", "target": {"@type": "EntryPoint", "urlTemplate": UNIPAGE}},
    "sameAs": [FB],
}


def pagina(*, r, pad, titel, meta, actief, body, ld, noindex=False, klasse="", basis=False):
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    base = ('<script>(function(){var m=location.pathname.match(/^(.*\\/site-v3\\/)/);'
            'document.write(\'<base href="\'+(m?m[1]:"./")+\'">\');})();</script>') if basis else ""
    doc = f'''<!doctype html>
<html lang="nl-BE" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{base}
<title>{e(titel)}</title>
<meta name="description" content="{e(meta)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{DOMEIN}{pad}">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_BE">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(meta)}">
<meta property="og:image" content="{DOMEIN}/assets/img/og-de-ketel.jpg">
<meta name="theme-color" content="#f7f4ee">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script>document.documentElement.className="js";</script>
{lds}
</head>
<body class="{klasse}">
{kop(r, actief)}
<main id="inhoud">
{body}
</main>
{voet(r)}
{tray()}
<script>window.BIB=__BIB__;window.LIBPAD="{r}../../research/sectiebibliotheek/img/";</script>
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''
    used = set()
    for a, b in re.findall(r'data-section="([^"]+)"(?: data-section-extra="([^"]+)")?', doc):
        used.update([a] + b.split())
    doc = doc.replace("__BIB__", json.dumps({k: BIB[k] for k in sorted(used) if k in BIB}, ensure_ascii=False))
    doc = doc.replace("€ ", "€ ")
    doc = doc.replace("Dorp-Oost", "Dorp\u2011Oost")
    doc = re.sub(r"Ambachtelijk, (\w)", lambda m: m.group(1).upper(), doc)  # verboden woord, uit de bestelmodule
    return re.sub(r"\n\s*\n", "\n", doc)


# ---------- kaartgegevens ----------
R_MENU = kaart()
BYID = {x["id"]: x for x in R_MENU}
NOTITIES = []  # bouwnotities, gaan naar KEUZES.md


def euro(p):
    return float(p.replace(",", "."))


def nakijken(rw):
    return any("nagekeken" in n for n in rw.get("noot", []))


def allergenen_van(rw):
    """None = onbekend of nog na te kijken: dan zeggen we 'vraag het ons'."""
    if "maten" in rw:
        return None
    return None if nakijken(rw) else rw.get("allergenen")


for x in R_MENU:
    for g in x["groepen"]:
        for rw in g["rijen"]:
            for n in rw.get("noot", []):
                NOTITIES.append((x["h2"], rw["naam"], n))
            if rw.get("halal_onbekend"):
                NOTITIES.append((x["h2"], rw["naam"], "Halal-versie: allergenen niet gekend."))
    for _, lijst in x.get("naamlijst", []):
        for s in lijst:
            if s["nakijken"]:
                NOTITIES.append((x["h2"], s["naam"], "Gegevens worden nagekeken (op de site: vraag het ons)."))

RUBRIEKEN = [
    # id, kort, titel, regel, foto
    ("friet", "Friet", "Friet", "Vier maten en verse aardappelkroketjes.", None),
    ("sauzen", "Sauzen", "Sauzen", "Koud of warm, van mayonaise tot stoofvleessaus.", None),
    ("ketel-specials", "Van de Ketel", "Van de Ketel", "Ketelbekske, Romboutje, Julientje en Pens 'n Fries.", "m-ketel"),
    ("snacks", "Snacks", "Snacks", "Frikandel, kroketten, kip, vis en veggie.", None),
    ("burgers", "Burgers", "Burgers", "Ierse burgerplaten en bicky's.", "m-burgers"),
    ("uit-de-ketel", "Uit de ketel", "Uit de ketel", "Stoofvlees, vol-au-vent en schotels.", None),
    ("salades-broodjes", "Salades", "Salades en broodjes", "Tien salades en zes broodjes.", "m-salades"),
    ("voor-de-groep", "Voor de groep", "Voor de groep", "Kip bucket en borrelplanken.", None),
    ("zoet-drinken", "Zoet en drinken", "Zoet en drinken", "Donuts, muffins, cheesecake en frisdrank.", None),
]
FOTO_ALT = {"m-ketel": "Kartonnen beker met vlees aan spiesjes en saus, op een paarse achtergrond",
            "m-burgers": "Burger met augurk, cheddar en sla op een groene achtergrond",
            "m-salades": "Salade in een bakje en friet in een papieren zak, op een rode achtergrond"}


def rubriek_stats(x):
    prijzen, n = [], 0
    maten = [p for g in x["groepen"] for rw in g["rijen"] for _, p in rw.get("maten", [])]
    for g in x["groepen"]:
        for rw in g["rijen"]:
            n += 1
            if not maten and "maten" not in rw:
                prijzen += [euro(p) for lab, p in rw["prijzen"] if lab in ("", "of")]
    prijzen += [euro(p) for p in maten]
    for p, lijst in x.get("naamlijst", []):
        n += len(lijst); prijzen.append(euro(p))
    for p, lijst in x.get("dranken", []):
        n += len(lijst); prijzen.append(euro(p))
    return n, f"{min(prijzen):.2f}".replace(".", ",")


def friet_bereik():
    m = BYID["friet"]["groepen"][0]["rijen"][0]["maten"]
    return m[0][1], m[-1][1]


def aantal_sauzen():
    x = BYID["sauzen"]
    return sum(len(l) for _, l in x["naamlijst"]) + sum(len(g["rijen"]) for g in x["groepen"])


def vind(naam):
    for x in R_MENU:
        for g in x["groepen"]:
            for rw in g["rijen"]:
                if rw["naam"] == naam:
                    return x, rw
    raise KeyError(naam)


# ---------- home ----------
def home():
    r = ""
    held = f'''
<section class="held" {sec("HERO-12")} aria-labelledby="held-kop">
  <picture class="held__beeld">
    <source media="(min-width: 760px)" srcset="assets/img/held-breed-1280.webp 1280w, assets/img/held-breed-1885.webp 1885w" sizes="100vw">
    <img src="assets/img/held-gsm-900.webp" srcset="assets/img/held-gsm-600.webp 600w, assets/img/held-gsm-900.webp 900w" sizes="100vw"
      width="900" height="675" alt="Burger met spek, cheddar en sla op een blauw bord, tegen een groene achtergrond" fetchpriority="high">
  </picture>
  <div class="held__tekst">
    <h1 id="held-kop">Gevaarlijk lekker.</h1>
    <p>Frituur in Lochristi. Haal af aan Dorp-Oost&nbsp;42, van maandag tot vrijdag.</p>
    <a class="knop" href="{UNIPAGE}">Bestel online</a>
  </div>
</section>'''

    # USP: de sterkste claim is de kop zelf (USP-06, Magic Spoon), naast het beeld dat hem bewijst (USP-11, Loop).
    # De rest als gewone lopende tekst, kleiner. Geen lijst van vier gelijke regels (N3: één USP dominant).
    lo, hi = friet_bereik()
    haal = f'''
<section class="haal" {sec("USP-06 USP-11")} aria-labelledby="haal-kop">
  <figure class="haal__foto">{img(r, "sauzen", [720, 1080], "Sausflessen met pompjes en gestapelde potjes saus op de toog", "", "(min-width: 960px) 50vw, 100vw")}</figure>
  <div class="haal__tekst">
    <h2 id="haal-kop">{aantal_sauzen()} sauzen aan de toog, koud en warm.</h2>
    <p>De champignonsaus en de pindasaus maken we zelf, net als het stoofvlees van varkenswangetjes. De friet is vers, in vier maten van € {lo} tot € {hi}, en de kroketjes zijn van verse aardappelen, € 0,70 per stuk.</p>
    <a class="pijllink" href="menu/#sauzen">Alle sauzen op de kaart {PIJL}</a>
  </div>
</section>'''

    _, kb = vind("Ketelburger plaat")
    _, kk = vind("Ketelbekske")
    _, fc = vind("Fish & chips")
    huis = f'''
<section class="huis" {sec("PRODUCT-09")} aria-labelledby="huis-kop">
  <h2 class="huis__kop" id="huis-kop">Van het huis</h2>
  <div class="huis__raster">
    <figure class="huis__foto">{img(r, "ketelburger", [800, 1125], "Ierse burger met spiegelei, beenham en cheddar tegen een gele achtergrond", "", "(min-width: 900px) 58vw, 100vw")}</figure>
    <div class="huis__tekst">
      <h3>Ketelburger plaat</h3>
      <p>{e(kb["desc"])}</p>
      <p class="huis__prijs">€ {kb["prijzen"][0][1]}</p>
      <dl class="huis__ook">
        <div><dt>Ketelbekske <span>€ {kk["prijzen"][0][1]}</span></dt><dd>{e(kk["desc"])}</dd></div>
        <div><dt>Fish &amp; chips <span>€ {fc["prijzen"][0][1]}</span></dt><dd>{e(fc["desc"])}</dd></div>
      </dl>
      <a class="pijllink" href="menu/">Naar de kaart {PIJL}</a>
    </div>
  </div>
</section>'''

    totaal = 0
    rijen = []
    for rid, kort, titel, regel, _ in RUBRIEKEN:
        n, lo = rubriek_stats(BYID[rid])
        totaal += n
        rijen.append(f'<li><a href="menu/#{rid}"><span class="index__naam">{e(titel)}</span>'
                     f'<span class="index__regel">{e(regel)}</span><span class="index__prijs">vanaf € {lo}</span>{PIJL}</a></li>')
    index = f'''
<section class="index" {sec("MENU-01")} aria-labelledby="index-kop">
  <div class="index__kop">
    <h2 id="index-kop">De kaart</h2>
    <p>{totaal} producten, met prijs en wat erin zit.</p>
  </div>
  <ul class="index__lijst">{"".join(rijen)}</ul>
  <p class="index__onder"><a class="pijllink" href="allergenen/">Allergenen per product {PIJL}</a></p>
</section>'''

    zaak = f'''
<section class="zaak" {sec("INFO-08 FOOTER-07")} aria-labelledby="zaak-kop">
  <div class="zaak__uren">
    <h2 id="zaak-kop" data-status="zaak">Open van maandag tot vrijdag.</h2>
    <p class="zaak__nieuw">Nieuw sinds december: ook open op maandag en dinsdag, gesloten in het weekend.</p>
    {urentabel()}
  </div>
  <div class="zaak__adres">
    <h3>Adres</h3>
    <p>Dorp-Oost 42<br>9080 Lochristi</p>
    <p><a class="pijllink" href="{MAPS}">Route in Google Maps {PIJL}</a></p>
    <h3>Bellen</h3>
    <p><a class="zaak__tel" href="{TEL}">{TEL_TXT}</a></p>
    <p class="zaak__klein">Voor een grote bestelling of een allergie.</p>
  </div>
</section>'''
    return pagina(r=r, pad="/", actief="home", klasse="p-home",
                  titel="Frituur De Ketel Lochristi | Friet, stoofvlees en Ierse burgers",
                  meta="Frituur De Ketel, Dorp-Oost 42 in Lochristi: verse friet, stoofvlees van varkenswangetjes, "
                       "kroketjes en Ierse burgers. Open ma tot do 12 tot 21u, vr 13 tot 21u. Bestel online en haal af.",
                  body=held + haal + huis + index + zaak, ld=[ZAAK_LD])


# ---------- kaart ----------
def prijs_html(prijzen):
    out = []
    for lab, p in prijzen:
        if not lab:
            out.append(f"€ {p}")
        elif lab == "of":
            continue  # tweede prijs uit de webshop, nog te bevestigen: zie KEUZES.md
        else:
            out.append(f'<span class="var">{e(lab)} € {p}</span>')
    return " ".join(out)


def al_regel(al, cls="al"):
    if al is None:
        return f'<p class="{cls} {cls}--vraag">{ONBEKEND}</p>'
    return f'<p class="{cls}">Bevat {", ".join(al)}.</p>'


def gerecht(rw):
    if "maten" in rw:
        maten = "".join(f'<li><span class="maat__naam">{m}</span><span class="maat__prijs">€ {p}</span></li>'
                        for m, p in rw["maten"])
        return (f'<li class="item item--maten"><p class="item__naam">Verse friet</p>'
                f'<ol class="maten" aria-label="Maten en prijzen">{maten}</ol>{al_regel(None)}</li>')
    extra = ([rw["eenheid"]] if rw.get("eenheid") else []) + rw["labels"]
    extra_html = f' <span class="item__extra">{e(", ".join(extra))}</span>' if extra else ""
    desc = f'<p class="item__desc">{e(rw["desc"])}</p>' if rw["desc"] else ""
    return (f'<li class="item"><p class="item__regel"><span class="item__naam">{e(rw["naam"])}{extra_html}</span>'
            f'<span class="item__lijn" aria-hidden="true"></span><span class="item__prijs">{prijs_html(rw["prijzen"])}</span></p>'
            f'{desc}{al_regel(allergenen_van(rw))}</li>')


def groep(g):
    gid = f' id="{g["id"]}"' if g.get("id") else ""
    kop = f'<h3 class="groep__kop"{gid}>{e(g["titel"])}</h3>' if g["titel"] else ""
    return f'<div class="groep">{kop}<ul class="items">{"".join(gerecht(x) for x in g["rijen"])}</ul></div>'


def sauslijst(per_prijs):
    li = []
    for prijs, lijst in per_prijs:
        for x in lijst:
            al = None if x["nakijken"] else x["allergenen"]
            li.append(f'<li class="item"><p class="item__regel"><span class="item__naam">{e(x["naam"])}</span>'
                      f'<span class="item__lijn" aria-hidden="true"></span><span class="item__prijs">€ {prijs}</span></p>{al_regel(al)}</li>')
    return f'<ul class="items items--twee">{"".join(li)}</ul>'


def menu_pagina():
    r = "../"
    nav = "".join(f'<li><a href="#{rid}">{e(kort)}</a></li>' for rid, kort, *_ in RUBRIEKEN)
    secties = []
    for rid, kort, titel, regel, foto in RUBRIEKEN:
        x = BYID[rid]
        if rid == "sauzen":
            inner = (f'<div class="groep"><h3 class="groep__kop">Koude sauzen</h3>{sauslijst(x["naamlijst"])}</div>'
                     + groep(x["groepen"][0]))
        elif rid == "zoet-drinken":
            inner = "".join(groep(g) for g in x["groepen"])
            dr = "".join(f'<div class="nl__blok"><p class="nl__prijs">€ {p}</p><ul class="nl__lijst">'
                         + "".join(f'<li><span class="nl__naam">{e(n)}</span></li>' for n in l) + "</ul></div>"
                         for p, l in x["dranken"])
            inner += (f'<div class="groep nl"><h3 class="groep__kop" id="dranken">Dranken</h3><div class="nl__rij">{dr}</div>'
                      f'<p class="al al--vraag">{ONBEKEND}</p></div>'
                      f'<div class="groep"><h3 class="groep__kop" id="cadeaubon">Cadeaubon</h3>'
                      f'<p class="bon">Van € {", ".join(x["cadeaubon"][:-1])} of {x["cadeaubon"][-1]}, '
                      f'te koop in <a href="{UNIPAGE}">onze webshop</a>.</p></div>')
        else:
            inner = "".join(groep(g) for g in x["groepen"])
        fig = (f'<figure class="rubriek__foto">{img(r, foto, [800, 1125], FOTO_ALT[foto], "", "(min-width: 960px) 58vw, 100vw")}</figure>'
               if foto else "")
        secties.append(f'''
<section class="rubriek" id="{rid}" aria-labelledby="{rid}-kop">
  <div class="rubriek__kop"><h2 id="{rid}-kop">{e(titel)}</h2><p>{e(regel)}</p></div>
  <div class="rubriek__lijst">{fig}{inner}</div>
</section>''')

    body = f'''
<header class="paginakop" {sec("MENU-01")}>
  <h1>De kaart</h1>
  <p>Prijzen van {DATUM}. Bij elk product staat wat erin zit.</p>
</header>
<nav class="rubriekbalk" aria-label="Rubrieken" {sec("MENU-03")}><ul>{nav}</ul></nav>
<div class="kaart" {sec("MENU-03 MENU-04 ALLERGEN-01")}>
{"".join(secties)}
  <p class="kaart__slot">Twijfel je over een allergie? Bel <a href="{TEL}">{TEL_TXT}</a> voor je bestelt, of zoek het op bij de <a href="../allergenen/">allergenen</a>.</p>
</div>'''

    ld_menu = {"@context": "https://schema.org", "@type": "Menu", "name": "Menu Frituur De Ketel",
               "inLanguage": "nl-BE", "hasMenuSection": []}
    for x in R_MENU:
        items = []
        for g in x["groepen"]:
            for rw in g["rijen"]:
                if "maten" in rw:
                    items += [{"@type": "MenuItem", "name": f"Friet {m.lower()}",
                               "offers": {"@type": "Offer", "price": p.replace(",", "."), "priceCurrency": "EUR"}}
                              for m, p in rw["maten"]]
                    continue
                items.append({"@type": "MenuItem", "name": rw["naam"],
                              "offers": {"@type": "Offer", "price": rw["prijzen"][0][1].replace(",", "."), "priceCurrency": "EUR"}})
        ld_menu["hasMenuSection"].append({"@type": "MenuSection", "name": x["h2"], "hasMenuItem": items})
    return pagina(r=r, pad="/menu/", actief="menu", klasse="p-menu",
                  titel="De kaart | Frituur De Ketel Lochristi",
                  meta="De kaart van Frituur De Ketel in Lochristi: friet, sauzen, snacks, Ierse burgers, stoofvlees, "
                       "schotels en salades, met prijzen en allergenen bij elk product.",
                  body=body, ld=[ld_menu])


# ---------- praktisch ----------
def praktisch():
    r = "../"
    rijen = [
        ("Vandaag", f'<p class="rij__groot" data-status="zaak">Open van maandag tot vrijdag.</p>'
                    f'<p>Nieuw sinds december: ook open op maandag en dinsdag, gesloten in het weekend.</p>'),
        ("Openingsuren", urentabel()),
        ("Adres", f'<p class="rij__groot">Dorp-Oost 42, 9080 Lochristi</p><p><a class="pijllink" href="{MAPS}">Route in Google Maps {PIJL}</a></p>'),
        ("Bellen", f'<p class="rij__groot"><a href="{TEL}">{TEL_TXT}</a></p><p>Voor een grote bestelling, een allergie of een wijziging.</p>'),
        ("Online bestellen", f'<p>In onze webshop. Kies een dag, tot vijf dagen vooruit, en een tijdslot van vijf minuten.</p>'
                             f'<p><a class="knop" href="{UNIPAGE}">Bestel online</a></p>'),
        ("Afhalen", "<p>Aan de toog, Dorp-Oost 42.</p>"),
        ("Betalen", "<p>Online bij je bestelling, of bij het afhalen.</p>"),
        ("Servicekost", "<p>€ 0,70 per online bestelling.</p>"),
        ("Levering", f'<p>Via onze <a href="{DELIVERY}">aparte bestelwinkel voor levering</a>.</p>'),
        ("Cadeaubon", f'<p>Van € 15 tot € 50, te koop in <a href="{UNIPAGE}">onze webshop</a>.</p>'),
    ]
    dl = "".join(f'<div class="rij" id="{re.sub(r"[^a-z]", "", a.lower())}"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rijen)
    body = f'''
<header class="paginakop" {sec("INFO-09")}>
  <h1>Praktisch</h1>
  <p>Uren, adres, bestellen en afhalen.</p>
</header>
<section class="rijlijst" {sec("INFO-09 INFO-08 FAQ-08")} aria-label="Praktische info">
  <dl>{dl}</dl>
</section>'''
    page = {"@context": "https://schema.org", "@type": "ContactPage", "about": {"@id": f"{DOMEIN}/#zaak"}}
    return pagina(r=r, pad="/praktisch/", actief="praktisch", klasse="p-praktisch",
                  titel="Praktisch: uren en adres | Frituur De Ketel Lochristi",
                  meta="Openingsuren, adres en telefoon van Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. "
                       "Open maandag tot donderdag 12 tot 21u, vrijdag 13 tot 21u. Online bestellen en afhalen.",
                  body=body, ld=[ZAAK_LD, page])


# ---------- allergenen ----------
def allergenen():
    r = "../"

    def prod(naam, al):
        data = "?" if al is None else " ".join(al)
        bevat = ONBEKEND if al is None else ("Bevat " + ", ".join(al) + "." if al else "Geen van de 14.")
        cls = ' class="is-vraag"' if al is None else ""
        return (f'<tr data-al="{e(data)}"><th scope="row"><span class="prod__naam">{e(naam)}</span><span class="prod__vlag" hidden></span></th>'
                f'<td{cls}>{e(bevat)}</td></tr>')

    tabellen = []
    for x in R_MENU:
        rows = []
        for g in x["groepen"]:
            for rw in g["rijen"]:
                rows.append(prod("Verse friet" if "maten" in rw else rw["naam"], allergenen_van(rw)))
        for _, lijst in x.get("naamlijst", []):
            for s in lijst:
                rows.append(prod(s["naam"], None if s["nakijken"] else s["allergenen"]))
        if x["id"] == "zoet-drinken":
            rows.append(prod("Dranken", None))
        titel = x["h2"].replace("Friet van De Ketel", "Van de Ketel")
        tabellen.append(f'<table class="altabel"><caption>{e(titel)}</caption>'
                        f'<thead><tr><th scope="col">Product</th><th scope="col">Wat erin zit</th></tr></thead>'
                        f'<tbody>{"".join(rows)}</tbody></table>')

    alle = [rw for x in R_MENU for g in x["groepen"] for rw in g["rijen"]]
    zg = [rw["naam"] for rw in alle if "zonder gluten" in rw.get("labels", [])]
    veg = [rw["naam"] for rw in alle if "veggie" in rw.get("labels", [])]
    hal = [rw["naam"] for rw in alle if {"ook halal", "halal"} & set(rw.get("labels", []))]
    vakjes = "".join(f'<li><label class="vakje"><input type="checkbox" value="{a}"><span>{a.capitalize()}</span></label></li>'
                     for a in VOLGORDE_14)
    vragen = [
        ("Bakken jullie apart?", "Dat bevestigen we nog: in welk vet we bakken en of er een aparte friteuse is. "
                                 "Tot dan noemen we niets veilig glutenvrij, vegan of halal."),
        ("Wat betekent “vraag het ons”?", "Dat we het van dat product niet zeker weten. Het betekent niet dat er niets in zit. "
                                         f"Bel <a href=\"{TEL}\">{TEL_TXT}</a> voor je bestelt."),
        ("Kloppen de gegevens altijd?", f"Ze komen uit onze webshop ({DATUM}). Recepten en leveranciers kunnen wijzigen."),
        ("Zonder gluten", "<b>Zonder gluten als ingrediënt, niet veilig bij coeliakie</b> zolang de friteuse niet bevestigd is. "
                          + e(", ".join(zg)) + "."),
        ("Vegetarisch", "<b>Volgens de rubriek veggie in onze webshop.</b> Het frituurvet bevestigen we nog. "
                        + e(", ".join(veg)) + "."),
        ("Vegan", "<b>Nog te bevestigen.</b> Falafel, Vlammetjes, Vegan burger en Ketel Smash Burger Vegan staan als vegan "
                  "in onze webshop, maar de gegevens zijn niet eenduidig. Vraag het ons."),
        ("Halal", "<b>Halal vlees, geen halal frituur</b> zolang het vet niet bevestigd is. Van de halal-versies kennen we de allergenen niet. "
                  + e(", ".join(hal)) + "."),
    ]
    vr = "".join(f'<div class="rij"><dt>{q}</dt><dd><p>{a}</p></dd></div>' for q, a in vragen)
    body = f'''
<header class="paginakop" {sec("MENU-01")}>
  <h1>Allergenen</h1>
  <p>Twijfel je? Bel <a href="{TEL}">{TEL_TXT}</a> voor je bestelt.</p>
</header>
<section class="filter" {sec("ALLERGEN-02 ALLERGEN-05")} aria-labelledby="filter-kop">
  <div class="paneel">
    <div class="paneel__kop">
      <h2 id="filter-kop">Wat vermijd je?</h2>
      <p>Vink aan wat je niet mag of wil. Noten en pindanoten zijn twee aparte allergenen.</p>
    </div>
    <fieldset class="vakjes"><legend class="sr">Allergenen</legend><ul>{vakjes}</ul></fieldset>
    <p class="paneel__let"><b>Bij een ernstige allergie: bel eerst.</b> Alles gaat door dezelfde keuken, en in welk vet we bakken en of er een aparte friteuse is, bevestigen we nog.</p>
  </div>
</section>
  <div class="stand" data-stand>
    <p class="stand__tekst" aria-live="polite" data-stand-tekst>Nog niets aangevinkt. Hieronder staat bij elk product wat erin zit.</p>
    <div class="stand__knoppen">
      <label class="schakel"><input type="checkbox" data-verberg><span>Toon alleen wat het zeker niet bevat</span></label>
      <button type="button" class="wis" data-wis hidden>Wis keuze</button>
    </div>
  </div>
<section class="altabellen" {sec("ALLERGEN-05 ALLERGEN-01")} aria-label="Allergenen per product">
  {"".join(tabellen)}
</section>
<section class="rijlijst rijlijst--vragen" {sec("FAQ-08")} aria-labelledby="vragen-kop">
  <h2 id="vragen-kop">Vragen en diëten</h2>
  <dl>{vr}</dl>
</section>'''
    page = {"@context": "https://schema.org", "@type": "WebPage", "about": {"@id": f"{DOMEIN}/#zaak"}}
    return pagina(r=r, pad="/allergenen/", actief="allergenen", klasse="p-allergenen",
                  titel="Allergenen | Frituur De Ketel Lochristi",
                  meta="Allergenen per product bij Frituur De Ketel in Lochristi, met een filter per allergeen. "
                       "Twijfel je? Bel 0477 94 31 16.",
                  body=body, ld=[page])


def privacy():
    r = "../"
    body = f'''
<header class="paginakop" {sec("MENU-02")}>
  <h1>Privacy</h1>
</header>
<article class="drukwerk" {sec("MENU-02")}>
  <h2>Wie</h2>
  <p>Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Vragen over deze tekst: bel <a href="{TEL}">{TEL_TXT}</a>.</p>
  <h2>Wat deze site bijhoudt</h2>
  <p>Niets over jou. Geen cookies, geen statistieken, geen advertenties. Lettertypes en foto's staan op onze eigen server.</p>
  <h2>Bestellen</h2>
  <p>Online bestellen gebeurt in onze webshop bij Unipage. Wat je daar invult, valt onder het privacybeleid van Unipage.</p>
  <h2>Kaarten en sociale media</h2>
  <p>De links naar Google Maps en Facebook doen pas iets bij die diensten als je erop tikt.</p>
</article>'''
    return pagina(r=r, pad="/privacy/", actief="privacy", noindex=True, klasse="p-privacy",
                  titel="Privacy | Frituur De Ketel Lochristi",
                  meta="Hoe Frituur De Ketel in Lochristi met je gegevens omgaat: geen cookies, geen tracking.",
                  body=body, ld=[])


def niet_gevonden():
    r = ""
    body = f'''
<section class="weg" {sec("HERO-10")} aria-labelledby="weg-kop">
  <h1 id="weg-kop">Deze pagina staat niet op de kaart.</h1>
  <ul class="weg__links">
    <li><a class="pijllink" href="./">Naar de startpagina {PIJL}</a></li>
    <li><a class="pijllink" href="menu/">De kaart {PIJL}</a></li>
    <li><a class="pijllink" href="{UNIPAGE}">Bestel online {PIJL}</a></li>
  </ul>
</section>'''
    return pagina(r=r, pad="/404", actief="", noindex=True, klasse="p-404", basis=True,
                  titel="Niet gevonden | Frituur De Ketel Lochristi",
                  meta="Deze pagina bestaat niet. Ga naar de kaart of bestel online bij Frituur De Ketel.",
                  body=body, ld=[])


def notities_md():
    rijen = "\n".join(f"| {a} | {b} | {c} |" for a, b, c in NOTITIES)
    (SITE / "_build/notities.md").write_text(
        "| Rubriek | Product | Notitie uit de bestelmodule |\n|---|---|---|\n" + rijen + "\n")


if __name__ == "__main__":
    for f, fn in [("index.html", home), ("menu/index.html", menu_pagina), ("praktisch/index.html", praktisch),
                  ("allergenen/index.html", allergenen), ("privacy/index.html", privacy), ("404.html", niet_gevonden)]:
        (SITE / f).write_text(fn())
    notities_md()
    print("ok", len(NOTITIES), "notities")
