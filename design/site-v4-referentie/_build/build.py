"""Bouwt site/index.html en site/privacy/index.html.

python3 site/_build/build.py
Menu: _source/bestelplatform/unipage-menu-2026-12-16.md via menu.py (zelfde indeling als v3).
Referentie: rumbekeplatse.be (one-pager), vertaald naar de huisstijl in brand/index.html.
"""
import html
import json
from pathlib import Path

import menu

ROOT = Path(__file__).resolve().parents[1]
E = html.escape

BESTEL = "https://de-ketel.unipage.eu/"
ROUTE = "https://www.google.com/maps/search/?api=1&query=Frituur+De+Ketel+Dorp-Oost+42+9080+Lochristi"
TEL, TEL_TOON = "+32477943116", "0477 94 31 16"
FB = "https://www.facebook.com/frituurdeketel/"
UREN = [("Maandag", "12:00", "21:00"), ("Dinsdag", "12:00", "21:00"), ("Woensdag", "12:00", "21:00"),
        ("Donderdag", "12:00", "21:00"), ("Vrijdag", "13:00", "21:00"), ("Zaterdag", None, None),
        ("Zondag", None, None)]

# ---------------------------------------------------------------- doodles
# Lijntekeningen in de geest van de muurtekeningen. viewBox 64x64, stroke = currentColor.
DOODLES = {
    "frietstok": '<path d="M9 44 49 15l6 8-40 29Z"/><path d="m9 44 4-5 40-28-4 4"/><path d="m53 11 6 8-4 4"/>',
    "puntzak": '<path d="M15 29h34L32 61Z"/><path d="M20 29 17 9m8 20-1-23m7 23 1-21m5 21 3-19m3 19 5-15"/><path d="M17 9h3M23 6h3M31 8h3M38 10h3M45 14h3"/><circle cx="32" cy="41" r="5"/>',
    "aardappel": '<path d="M13 35c-4-12 8-22 20-21 14 1 22 11 18 23-4 12-18 16-28 12-6-3-9-8-10-14Z"/><path d="M24 26c1 1 2 1 3 0m10 4c1 1 2 1 3 0m-14 12c1 1 2 1 3 0"/>',
    "burger": '<path d="M12 29c0-15 40-15 40 0Z"/><path d="M24 21h2m6-3h2m6 3h2"/><path d="M10 35h44"/><path d="M10 41c3-3 5-3 8 0s5 3 8 0 5-3 8 0 5 3 8 0 5-3 8 0 2 1 4 0"/><path d="M12 47h40c0 6-3 8-8 8H20c-5 0-8-2-8-8Z"/>',
    "fles": '<path d="M21 26h22l2 30c0 2-1 3-3 3H22c-2 0-3-1-3-3Z"/><path d="M24 26v-8h16v8"/><path d="m30 18 1-11h2l1 11"/><path d="M24 38h16v10H24Z"/>',
    "kroket": '<rect x="10" y="22" width="44" height="20" rx="10" transform="rotate(-18 32 32)"/><path d="M20 30h1m6-4h1m6 0h1m6-4h1M22 38h1m7-2h1m7-3h1m6-3h1"/>',
    "ketel": '<path d="M12 27h40c1 16-6 27-20 27S11 43 12 27Z"/><path d="M8 27h48"/><path d="M12 33c-6 0-7 8 0 8m40-8c6 0 7 8 0 8"/><path d="m21 54-3 6m25-6 3 6"/><path d="M26 20c-3-4 3-6 0-11m8 11c-3-4 3-6 0-11m8 11c-3-4 3-6 0-11"/>',
    "kom": '<path d="M9 30h46c-2 14-10 22-23 22S11 44 9 30Z"/><path d="M24 52h16"/><path d="M20 30c0-6 6-10 10-6 2-6 12-6 13 2m-24 0c-2-4 0-7 3-7"/>',
    "emmer": '<path d="M14 24h36l-5 34H19Z"/><path d="M12 24h40"/><path d="M18 24c0-18 28-18 28 0"/><path d="M24 34c4 4 12 4 16 0"/>',
    "beker": '<path d="M19 18h26l-4 40H23Z"/><path d="M17 18h30"/><path d="m35 18 4-13 6 1"/><path d="M21 30h22"/>',
    "cadeau": '<rect x="10" y="26" width="44" height="30" rx="2"/><path d="M8 18h48v8H8Zm24 0v38"/><path d="M32 18c-4-10-16-12-15-4 1 5 15 4 15 4Zm0 0c4-10 16-12 15-4-1 5-15 4-15 4Z"/>',
}


def sprite():
    s = "".join(f'<symbol id="d-{k}" viewBox="0 0 64 64">{v}</symbol>' for k, v in DOODLES.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{s}</svg>'


def dood(naam, cls=""):
    return f'<svg class="dood {cls}" aria-hidden="true"><use href="#d-{naam}"/></svg>'


PIJL = '<svg class="pijl" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13m-5-5 5 5-5 5"/></svg>'


def img(naam, alt, ws=(700, 1100), sizes="(max-width: 700px) 90vw, 40vw", cls="", eager=False):
    src = ", ".join(f"assets/img/{naam}-{w}.webp {w}w" for w in ws)
    lazy = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="assets/img/{naam}-{ws[0]}.webp" srcset="{src}" sizes="{sizes}" '
            f'alt="{E(alt)}" {lazy} decoding="async">')


# ---------------------------------------------------------------- kaart
ICOON = {"friet": "puntzak", "ketel-specials": "frietstok", "sauzen": "fles", "snacks": "kroket",
         "burgers": "burger", "uit-de-ketel": "ketel", "salades-broodjes": "kom",
         "voor-de-groep": "emmer", "zoet-drinken": "beker"}
TITEL = {"friet": "Friet", "ketel-specials": "Ketelspecials", "sauzen": "Sauzen", "snacks": "Snacks",
         "burgers": "Burgers", "uit-de-ketel": "Stoofvlees en schotels", "salades-broodjes": "Salades en broodjes",
         "voor-de-groep": "Voor de groep", "zoet-drinken": "Zoet en drinken"}


def prijs(p, lab=""):
    lab = f'<i>{E(lab)}</i> ' if lab else ""
    return f'<span class="pil">{lab}€&nbsp;{p}</span>'


def rij(r):
    labs = "".join(f'<em>{E(l)}</em>' for l in r.get("labels", []))
    eenheid = f' <span class="eh">{E(r["eenheid"])}</span>' if r.get("eenheid") else ""
    desc = f'<span class="d">{E(r["desc"])}</span>' if r.get("desc") else ""
    prijzen = r.get("prijzen", [])
    # 'of' = dubbele prijs in Unipage, nog te bevestigen: toon enkel de eerste.
    prijzen = [p for p in prijzen if p[0] != "of"]
    pp = "".join(prijs(p, lab) for lab, p in prijzen)
    return (f'<li><span class="n">{E(r["naam"])}{eenheid}{labs}</span><span class="pt" aria-hidden="true"></span>'
            f'<span class="pp">{pp}</span>{desc}</li>')


def rubriek(r):
    rid = r["id"]
    volg = ["friet", "ketel-specials", "snacks", "sauzen", "burgers", "uit-de-ketel", "salades-broodjes", "voor-de-groep", "zoet-drinken"].index(rid)
    out = [f'<details class="rub" id="k-{rid}" open data-rub style="--o:{volg}">',
           f'<summary>{dood(ICOON[rid], "rub-icoon")}<h3>{E(TITEL[rid])}</h3><span class="plus" aria-hidden="true"></span></summary>']
    if rid == "friet":
        verse = r["groepen"][0]["rijen"][0]
        out.append("<ul>" + "".join(
            f'<li><span class="n">{E(m)} friet</span><span class="pt" aria-hidden="true"></span>'
            f'<span class="pp">{prijs(p)}</span></li>' for m, p in verse["maten"]))
        out.append("".join(rij(x) for x in r["groepen"][0]["rijen"][1:]) + "</ul>")
    else:
        for g in r["groepen"]:
            if g.get("titel"):
                out.append(f'<h4>{E(g["titel"])}</h4>')
            out.append("<ul>" + "".join(rij(x) for x in g["rijen"]) + "</ul>")
    if rid == "sauzen":
        out.append('<h4>Koude sauzen</h4><ul>')
        for p, namen in r["naamlijst"]:
            n = ", ".join(x["naam"] for x in namen)
            out.append(f'<li class="lijst"><span class="n">{E(n)}</span><span class="pt" aria-hidden="true"></span>'
                       f'<span class="pp">{prijs(p)}</span></li>')
        out.append("</ul>")
    if rid == "zoet-drinken":
        out.append('<h4>Drinken</h4><ul>')
        for p, namen in r["dranken"]:
            out.append(f'<li class="lijst"><span class="n">{E(", ".join(namen))}</span>'
                       f'<span class="pt" aria-hidden="true"></span><span class="pp">{prijs(p)}</span></li>')
        out.append("</ul>")
    out.append("</details>")
    return "".join(out)


def kaart_html():
    R = {r["id"]: r for r in menu.kaart()}
    links = ["friet", "snacks", "voor-de-groep", "zoet-drinken"]
    rechts = ["ketel-specials", "sauzen", "burgers", "uit-de-ketel", "salades-broodjes"]
    nav = "".join(f'<a href="#k-{k}">{E(TITEL[k])}</a>' for k in ["friet", "ketel-specials", "snacks", "sauzen",
                                                                    "burgers", "uit-de-ketel", "salades-broodjes",
                                                                    "voor-de-groep", "zoet-drinken"])
    bons = R["zoet-drinken"]["cadeaubon"]
    return f'''<div class="kaart reveal">
  <div class="kaart-kop">
    <h2 id="kaart-titel">De <i>kaart</i></h2>
    {dood("ketel", "kaart-ketel")}
  </div>
  <nav class="kaart-nav" aria-label="Rubrieken op de kaart">{nav}</nav>
  <div class="kaart-kolommen">
    <div class="kol">{"".join(rubriek(R[k]) for k in links)}</div>
    <div class="kol">{"".join(rubriek(R[k]) for k in rechts)}</div>
  </div>
  <div class="kaart-voet">
    <p>Allergenen? Vraag het aan de toog, of bekijk ze per product in de webshop. Prijzen van 16 december 2026. Cadeaubon van € {bons[0]} tot € {bons[-1]}.</p>
    <a class="ovaal ovaal-groen" href="{BESTEL}">Bestel online</a>
  </div>
</div>'''


# ---------------------------------------------------------------- stukken
def uren_rijen():
    out = []
    groepen = [("Maandag tot donderdag", "12 tot 21 uur", (0, 1, 2, 3)),
               ("Vrijdag", "13 tot 21 uur", (4,)), ("Zaterdag en zondag", None, (5, 6))]
    for naam, u, dagen in groepen:
        waarde = f'<b>{u}</b>' if u else '<b class="dicht">Gesloten</b>'
        out.append(f'<li data-dagen="{",".join(map(str, dagen))}"><span>{naam}</span>'
                   f'<span class="pt" aria-hidden="true"></span>{waarde}</li>')
    return "".join(out)


def jsonld():
    dagen = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    spec = [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": UREN[i][1], "closes": UREN[i][2]}
            for i, d in enumerate(dagen)]
    data = {"@context": "https://schema.org", "@type": "Restaurant", "name": "Frituur De Ketel",
            "slogan": "Gevaarlijk lekker", "servesCuisine": "Frituur", "priceRange": "€",
            "telephone": TEL, "url": "https://www.deketellochristi.be/", "image": "https://www.deketellochristi.be/assets/img/og.jpg",
            "address": {"@type": "PostalAddress", "streetAddress": "Dorp-Oost 42", "postalCode": "9080",
                        "addressLocality": "Lochristi", "addressCountry": "BE"},
            "openingHoursSpecification": spec, "hasMenu": "https://www.deketellochristi.be/#kaart",
            "potentialAction": {"@type": "OrderAction", "target": BESTEL}, "sameAs": [FB]}
    return json.dumps(data, ensure_ascii=False)


def kop(base=""):
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<div class="status" aria-live="polite"><div class="status-band" data-status>
  <span>Maandag tot donderdag open van 12 tot 21 uur, vrijdag van 13 tot 21 uur</span><span>Maandag tot donderdag open van 12 tot 21 uur, vrijdag van 13 tot 21 uur</span>
</div></div>
<header class="nav" data-nav>
  <a class="logo" href="{base}./#top" aria-label="De Ketel, naar boven"><img src="{base}assets/img/woordmerk.svg" alt="" width="104" height="48"></a>
  <nav class="links" aria-label="Hoofdmenu" data-links>
    <a href="{base}./#over">Over ons</a><a href="{base}./#kaart">Kaart</a><a href="{base}./#contact">Contact</a><a href="{ROUTE}">Route</a>
  </nav>
  <a class="bestel" href="{BESTEL}">Bestel online</a>
  <button class="menuknop" type="button" aria-expanded="false" aria-controls="gsm-menu" data-menuknop>Menu</button>
</header>
<div class="gsm-menu" id="gsm-menu" hidden data-gsm>
  <a href="{base}./#over">Over ons</a><a href="{base}./#kaart">Kaart</a><a href="{base}./#contact">Contact</a><a href="{ROUTE}">Route</a>
  <a class="ovaal ovaal-geel" href="{BESTEL}">Bestel online</a>
</div>'''


def voet(base=""):
    return f'''<footer class="voet" id="contact">
  <div class="voet-raster">
    <dl class="voet-info">
      <div><dt class="vh">Adres</dt><dd><a href="{ROUTE}">Dorp-Oost 42<br>9080 Lochristi</a></dd></div>
      <div><dt class="vh">Telefoon</dt><dd><a class="tel" href="tel:{TEL}">{TEL_TOON}</a></dd></div>
      <div><dt class="vh">Pagina's</dt><dd><a href="{base}./#over">Over ons</a><br><a href="{base}./#kaart">Kaart</a><br><a href="{BESTEL}">Bestel online</a></dd></div>
      <div><dt class="vh">Volg ons</dt><dd><a href="{FB}">Facebook</a></dd></div>
    </dl>
    <div class="uren-kaart">
      <h2>Openingsuren</h2>
      <ul class="uren" data-uren>{uren_rijen()}</ul>
      <p class="uren-noot">Afhalen aan de toog of online bestellen. Bestel je online, dan haal je warm af op het uur dat je kiest.</p>
    </div>
  </div>
  <p class="slot" aria-hidden="true"><span>Gevaarlijk</span> <i>lekker</i></p>
  <div class="voet-onder"><span>© 2026 Frituur De Ketel</span><a href="{base}privacy/">Privacy</a></div>
</footer>'''


HEAD = '''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add("js")</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1d2024">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/boska-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/boska-500-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/css/site.css">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.deketellochristi.be/assets/img/og.jpg">
<meta property="og:locale" content="nl_BE">
{extra}
<script src="{base}assets/js/site.js" defer></script>
</head>
'''


def home():
    head = HEAD.format(title="Frituur De Ketel Lochristi | Gevaarlijk lekker", base="",
                       desc="Frituur in Lochristi, aan Dorp-Oost 42. Verse friet, kroketjes van verse aardappelen, "
                            "Ierse burgers en eigen stoofvlees. Bestel online en haal warm af.",
                       extra=f'<link rel="canonical" href="https://www.deketellochristi.be/">\n'
                             f'<script type="application/ld+json">{jsonld()}</script>')
    strip = [("burger-groen", "Burger met spek op een groene achtergrond"),
             ("ketelbekske", "Het Ketelbekske in een kartonnen beker"),
             ("cadeau", None),
             ("friet-salade", "Friet en een salade op rood"),
             ("burger-cheddar", "Burger met cheddar en augurk op groen"),
             ("muur", "De muurtekening met verse bijgerechten in kommetjes"),
             ("burger-mes", "Burger met een mes erdoor op geel")]
    kaarten = []
    for i, (n, alt) in enumerate(strip):
        if n == "cadeau":
            kaarten.append(f'<a class="s-kaart s-cadeau" href="{BESTEL}">{dood("cadeau")}<span class="s-t">Cadeaubon</span>'
                           '<span class="s-k">Weet je niet wat geven? Een bon voor De Ketel valt altijd in de smaak. Van € 15 tot € 50, online te koop.</span></a>')
        else:
            kaarten.append(f'<figure class="s-kaart">{img(n, alt, sizes="(max-width: 700px) 70vw, 30vw")}</figure>')

    specials = [
        ("ketelburger", "Ketelburger plaat", "Ierse burger met sla, tomaat, rode ui, spiegelei, beenham en een licht pikante saus.", "10,50",
         "De Ketelburger met spiegelei op een gele achtergrond"),
        ("ketelbekske", "Ketelbekske", "Friet met pulled pork en spek, bbq-saus, cheddar en hempsaus.", "14,50",
         "Het Ketelbekske op paars"),
        ("fish-chips", "Fish &amp; chips", "Kibbeling, frietjes, verse tartare en groentjes.", "17,30",
         "Fish and chips met tartaar en citroen"),
    ]
    sp_knoppen = "".join(
        f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-special="{i}">{naam}</button>'
        for i, (_, naam, *_r) in enumerate(specials))
    sp_tekst = "".join(
        f'<div class="sp-tekst" data-sp="{i}"{"" if i == 0 else " hidden"}><h3>{naam}</h3><p>{E(t)}</p>{prijs(p)}</div>'
        for i, (_, naam, t, p, _a) in enumerate(specials))
    sp_beeld = "".join(
        f'<div class="sp-beeld{" is-aan" if i == 0 else ""}" data-spb="{i}">{img(n, a, sizes="(max-width: 900px) 92vw, 46vw")}</div>'
        for i, (n, _naam, _t, _p, a) in enumerate(specials))

    body = f'''<body id="top">
{sprite()}
{kop()}
<main id="inhoud">

<section class="held" aria-labelledby="held-titel">
  <div class="held-doodles" aria-hidden="true" data-doodles>
    <span class="dd dd1" data-d="1.4">{dood("frietstok")}</span>
    <span class="dd dd2" data-d="-.9">{dood("frietstok")}</span>
    <span class="dd dd3" data-d="2">{dood("frietstok")}</span>
    <span class="dd dd4" data-d="-1.6">{dood("puntzak")}</span>
    <span class="dd dd5" data-d="1">{dood("aardappel")}</span>
    <span class="dd dd6" data-d="-1.2">{dood("burger")}</span>
    <span class="dd dd7" data-d=".7">{dood("frietstok")}</span>
  </div>
  <h1 id="held-titel"><span class="r"><span>Frituur De&nbsp;Ketel</span></span><span class="r r2"><i>gevaarlijk lekker</i></span></h1>
  <p class="held-zin">Verse friet, kroketjes van echte aardappelen en burgers die je met twee handen eet. Aan Dorp-Oost in Lochristi.</p>
  <div class="held-onder">
    <p class="held-adres"><a href="{ROUTE}">Dorp-Oost 42,<br>9080 Lochristi</a></p>
    <div class="held-knoppen">
      <a class="ovaal ovaal-geel" href="{BESTEL}">Bestel online</a>
      <a class="ovaal ovaal-wit" href="#kaart">Bekijk de kaart</a>
    </div>
  </div>
</section>

<section class="over" id="over" aria-labelledby="over-titel">
  <div class="over-fotos" data-kantel>
    <figure class="f1">{img("portret", "De uitbaatster van De Ketel, lachend op een gele achtergrond", ws=(600, 900), sizes="(max-width: 900px) 60vw, 26vw")}</figure>
    <figure class="f2">{img("team", "Het team van De Ketel achter de toog met een bordje good vibes", ws=(800, 1200), sizes="(max-width: 900px) 70vw, 30vw")}</figure>
  </div>
  <div class="over-tekst reveal">
    <h2 id="over-titel">Welkom aan de toog</h2>
    <p>Sinds 2017 bakken we aan Dorp-Oost in Lochristi elke weekdag verse friet. De kroketjes draaien we van verse aardappelen, het stoofvlees maken we van varkenswangetjes, en de champignonsaus en de pindasaus komen uit onze eigen ketel.</p>
    <p class="groot">Een goede puntzak, een saus naar keuze en een babbel aan de toog. Meer moet dat niet zijn.</p>
    <p class="vet">Kom langs, of bestel online en haal warm af op het uur dat jou past.</p>
  </div>
</section>

<section class="reden" aria-labelledby="reden-titel">
  <div class="reden-kop reveal">
    <h2 id="reden-titel">Alles vers, alles uit de ketel</h2>
    <p>Verse friet, 31 sauzen, Ierse burgers en schotels voor wie honger heeft. Maandag tot vrijdag, vanaf de middag.</p>
  </div>
  <div class="strook" data-strook><div class="strook-rail">{"".join(kaarten)}</div></div>
</section>

<section class="menu" id="kaart" aria-labelledby="kaart-titel">
{kaart_html()}
</section>

<section class="pauze" aria-labelledby="pauze-titel">
  <figure class="p-foto p-links" data-kantel>{img("sauzen", "Een rij sausflessen met potjes saus ervoor", sizes="(max-width: 700px) 45vw, 26vw")}</figure>
  <figure class="p-foto p-rechts" data-kantel>{img("friet-doos", "Friet en snacks in een doos met het logo van De Ketel", sizes="(max-width: 700px) 45vw, 26vw")}</figure>
  <div class="pauze-tekst reveal">
    <h2 id="pauze-titel">Proef en geniet, good vibes inbegrepen</h2>
    <p>Kies je saus aan de rij flessen, neem plaats op het terras of neem alles warm mee naar huis. Wie twijfelt, vraagt het aan de toog: wij kennen de kaart vanbuiten.</p>
    <a class="ovaal ovaal-groen" href="{ROUTE}">Routebeschrijving</a>
  </div>
</section>

<section class="huis" aria-labelledby="huis-titel">
  <div class="huis-tekst reveal">
    <h2 id="huis-titel">Van het huis</h2>
    <div class="sp-knoppen" role="tablist" aria-label="Huisspecialiteiten">{sp_knoppen}</div>
    {sp_tekst}
    <a class="pijllink" href="#kaart">Bekijk de kaart {PIJL}</a>
  </div>
  <div class="huis-beeld reveal">{sp_beeld}</div>
</section>

<section class="band" aria-labelledby="band-titel">
  <span class="bd bd1" aria-hidden="true">{dood("puntzak")}</span>
  <span class="bd bd2" aria-hidden="true">{dood("aardappel")}</span>
  <span class="bd bd3" aria-hidden="true">{dood("fles")}</span>
  <span class="bd bd4" aria-hidden="true">{dood("burger")}</span>
  <h2 id="band-titel" class="reveal">Bestel online, <i>haal warm af</i></h2>
  <div class="band-knoppen reveal">
    <a class="ovaal ovaal-geel" href="{BESTEL}">Bestel online</a>
    <a class="ovaal ovaal-donker" href="tel:{TEL}">Bel {TEL_TOON}</a>
  </div>
</section>

</main>
{voet()}
</body>
</html>
'''
    return head + body


def privacy():
    head = HEAD.format(title="Privacy | Frituur De Ketel Lochristi", base="../",
                       desc="Hoe Frituur De Ketel omgaat met je gegevens.",
                       extra='<meta name="robots" content="noindex">')
    body = f'''<body class="p-privacy">
{sprite()}
{kop("../")}
<main id="inhoud" class="tekstpagina">
  <h1>Privacy</h1>
  <p class="intro">Deze site verzamelt zelf geen gegevens. Er is geen formulier, er zijn geen advertentiecookies en we volgen je niet.</p>
  <h2>Online bestellen</h2>
  <p>Bestellen gebeurt via Unipage, op een aparte site. Je naam, telefoonnummer en bestelling gaan naar Unipage en naar ons, enkel om je bestelling klaar te maken. Lees ook het privacybeleid van Unipage op hun site.</p>
  <h2>Bellen of een bericht sturen</h2>
  <p>Bel je ons of stuur je een bericht via Facebook, dan gebruiken we je gegevens alleen om je te antwoorden.</p>
  <h2>Kaart en route</h2>
  <p>De link naar de route opent Google Maps. Vanaf dan geldt het privacybeleid van Google.</p>
  <h2>Vragen</h2>
  <p>Frituur De Ketel, Dorp-Oost 42, 9080 Lochristi. Bel <a href="tel:{TEL}">{TEL_TOON}</a>.</p>
</main>
{voet("../")}
</body>
</html>
'''
    return head + body


if __name__ == "__main__":
    (ROOT / "index.html").write_text(home())
    (ROOT / "privacy").mkdir(exist_ok=True)
    (ROOT / "privacy/index.html").write_text(privacy())
    print("gebouwd:", ROOT / "index.html")
