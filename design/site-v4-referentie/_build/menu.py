"""Leest het Unipage-menu en deelt het in volgens structuur/ (K1-K9).

Bron: _source/bestelplatform/unipage-menu-2026-12-16.md (249 producten).
Regels: frietmaten op één rij, 'speciaal' als tweede prijs, halal als eigenschap,
dubbels samengevoegd, sauzen en dranken als naamlijst per prijs.
Elk Unipage-product wordt precies één keer gebruikt; dat wordt gecontroleerd.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "_source/bestelplatform/unipage-menu-2026-12-16.md"

ALLERGEEN_NAAM = {
    "gluten (tarwe)": "gluten", "soja(bonen)": "soja",
    "zwaveldioxide en sulfiet": "sulfiet",
}
VOLGORDE_14 = ["gluten", "schaaldieren", "ei", "vis", "pindanoten", "soja", "melk",
               "noten", "selder", "mosterd", "sesam", "sulfiet", "lupine", "weekdieren"]


def parse():
    items, rub, cur = {}, None, None
    for line in SRC.read_text().splitlines():
        if line.startswith("### "):
            rub = line[4:].strip()
            continue
        m = re.match(r"- \*\*(.+?)\*\* - € ([\d,]+)", line)
        if m and rub:
            cur = {"rub": rub, "naam": m.group(1).strip(), "prijs": m.group(2),
                   "desc": [], "allergenen": None}
            items[(rub, cur["naam"])] = cur
            continue
        if cur and line.startswith("  "):
            t = line.strip()
            if t.startswith("Allergenen:"):
                al = [a.strip() for a in t[len("Allergenen:"):].split(",")]
                cur["allergenen"] = [ALLERGEEN_NAAM.get(a, a) for a in al]
            else:
                cur["desc"].append(t)
        elif not line.strip():
            pass
        else:
            cur = None
    return items


ITEMS = parse()
USED = set()


def take(rub, naam):
    key = (rub, naam)
    if key not in ITEMS:
        raise KeyError(key)
    if key in USED:
        raise ValueError(f"dubbel gebruikt: {key}")
    USED.add(key)
    return ITEMS[key]


def clean_desc(lines):
    t = " ".join(lines)
    t = re.sub(r"\s+,", ",", t)
    t = re.sub(r",+", ",", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def sort_al(al):
    return sorted(set(al), key=lambda a: VOLGORDE_14.index(a) if a in VOLGORDE_14 else 99)


def row(rub, naam, *, toon=None, desc=None, eenheid=None, labels=(), varianten=(),
        halal=None, dubbel=None, nakijken=False):
    """Eén rij op de kaart.

    varianten: [(label, rub, naam)] extra prijzen op dezelfde rij (bv. speciaal).
    halal: (rub, naam) van de halal-kopie.
    dubbel: (rub, naam) van een dubbel product (zelfde product, andere rubriek).
    """
    it = take(rub, naam)
    r = {"naam": toon or it["naam"], "prijzen": [("", it["prijs"])], "labels": list(labels),
         "desc": desc if desc is not None else clean_desc(it["desc"]),
         "eenheid": eenheid, "allergenen": it["allergenen"], "noot": [],
         "bron": [(rub, naam)]}
    m = re.match(r"Per (\d+) stuks?\.?\s*(.*)", r["desc"])
    if m and not eenheid:
        r["eenheid"] = f"{m.group(1)} stuk" + ("" if m.group(1) == "1" else "s")
        r["desc"] = m.group(2)
    alle_al = [it["allergenen"]]
    for lab, vr, vn in varianten:
        v = take(vr, vn)
        r["prijzen"].append((lab, v["prijs"]))
        r["bron"].append((vr, vn))
        alle_al.append(v["allergenen"])
    if dubbel:
        d = take(*dubbel)
        r["bron"].append(dubbel)
        alle_al.append(d["allergenen"])
        if d["prijs"] != it["prijs"]:
            r["prijzen"] = [("", it["prijs"]), ("of", d["prijs"])]
            r["noot"].append("Twee prijzen in de bestelmodule, te bevestigen.")
    known = [a for a in alle_al if a is not None]
    if known:
        merged = sort_al([x for a in known for x in a])
        if any(sort_al(a) != merged for a in known):
            r["noot"].append("Twee versies met andere gegevens: we tonen ze samen.")
        r["allergenen"] = merged
    if halal:
        h = take(*halal)
        r["bron"].append(halal)
        if h["prijs"] != it["prijs"]:
            r["prijzen"].append(("halal", h["prijs"]))
        r["labels"].append("ook halal")
        r["halal_onbekend"] = True
    if r["allergenen"] and len(r["allergenen"]) >= 8:
        nakijken = True
    if nakijken:
        r["noot"].append("Gegevens worden nagekeken, vraag het ons.")
    if r["desc"] and not r["desc"].endswith((".", "!", "?")):
        r["desc"] += "."
    return r


def halal_only(naam, toon, eenheid=None):
    it = take("Halal snacks", naam)
    return {"naam": toon, "prijzen": [("", it["prijs"])], "labels": ["halal"], "desc": "",
            "eenheid": eenheid, "allergenen": None, "noot": [], "bron": [("Halal snacks", naam)]}


S, B, K, V, BO, SA = "Snacks", "Burgers", "Kroketten", "Veggie snacks", "Bouletten", "Satés"
G, H = "Glutenvrij", "Halal snacks"
ZG = "zonder gluten"


def kaart():
    R = []

    # K1 Friet: maten op één rij + kroketjes
    maten = [take("Frieten", n) for n in ["Mini friet", "Kleine friet", "Middel friet", "Grote friet"]]
    friet = {"naam": "Verse friet", "maten": [(n["naam"].split()[0], n["prijs"]) for n in maten],
             "allergenen": None, "labels": [], "desc": "", "noot": []}
    friet["maten"][1] = ("Klein", friet["maten"][1][1])
    friet["maten"][3] = ("Groot", friet["maten"][3][1])
    R.append({"id": "friet", "titel": "Friet", "h2": "Friet en kroketjes", "groepen": [
        {"titel": None, "rijen": [
            friet,
            row("Frieten", "verse Aardappelkroketjes", toon="Verse aardappelkroketjes",
                eenheid="per stuk", desc="", labels=["huisgemaakt"]),
        ]}]})

    # K3 Friet van De Ketel (kolom naast K1/K2, zoals 'Especiales' in MENU-03)
    R.append({"id": "ketel-specials", "titel": "Van De Ketel", "h2": "Friet van De Ketel", "groepen": [
        {"titel": None, "rijen": [
            row("Frieten", "Ketelbekske", desc="Friet met pulled pork en spek, bbq-saus, cheddar en hempsaus."),
            row("Frieten", "Romboutje", halal=(H, "romboutje H")),
            row("Frieten", "Julientje", halal=(H, "Julientje H")),
            row("Frieten", "Pens 'n Fries", desc="Friet, stoofvleessaus, Ketelsaus, witte pens en bicky ui."),
            row("Schotels uit De Ketel", "Shoarma friet"),
            row("Schotels uit De Ketel", "Shoarma veggie", labels=["veggie"]),
        ]}]})

    # K2 Sauzen: naamlijst per prijs + warme sauzen
    koud = ["Americain", "Andalouse", "BBQ", "Bearnaise", "Bicky bruin", "Bicky geel", "Bicky rood",
            "Cocktail", "Curry (koud)", "Curryketchup", "Hannibal/mammoet", "Joppie", "Ketelsaus",
            "Loempiasaus", "Mayonaise", "Mosterd", "Pepersaus (koud)", "Pickles", "Samurai",
            "Tomatenketchup", "Verse tartare", "Zoete mayo/frietsaus", "Vegan mayonnaise",
            "Pili pili saus", "Speciaalsaus curry", "Speciaalsaus tomaat"]
    per_prijs = {}
    for n in koud:
        it = take("Sauzen", n)
        nk = n in ("Vegan mayonnaise",) or (it["allergenen"] and len(it["allergenen"]) >= 8)
        per_prijs.setdefault(it["prijs"], []).append(
            {"naam": n.replace("Mayonaise", "Mayonaise"), "allergenen": it["allergenen"], "nakijken": nk})
    warm = [
        row("Warme sauzen", "Stoofvleessaus", dubbel=("Sauzen", "Stoofvleessaus")),
        row("Warme sauzen", "Stoofvleessaus De ketel", toon="Stoofvleessaus De Ketel",
            desc="Stoofvleessaus met joppie en bicky ui in één potje."),
        row("Warme sauzen", "Warme huisgemaakte champignonsaus", toon="Champignonsaus",
            labels=["huisgemaakt"]),
        row("Warme sauzen", "Warme huisgemaakte pindasaus", toon="Pindasaus", labels=["huisgemaakt"]),
        row("Warme sauzen", "Warme béarnaisesaus", toon="Warme béarnaisesaus"),
    ]
    R.append({"id": "sauzen", "titel": "Sauzen", "h2": "Sauzen", "naamlijst": sorted(per_prijs.items(),
             key=lambda kv: float(kv[0].replace(",", "."))),
              "groepen": [{"titel": "Warme sauzen", "rijen": warm}]})

    # K4 Snacks in zeven soorten
    sp = lambda n: [("speciaal", S, n)]
    R.append({"id": "snacks", "titel": "Snacks", "h2": "Snacks", "groepen": [
        {"titel": "Frikandellen, worsten en loempia's", "id": "worsten", "rijen": [
            row(S, "Frikandel", varianten=sp("Frikandel speciaal")),
            row(S, "XXL Frikandel", toon="XXL frikandel", varianten=sp("XXL frikandel speciaal")),
            row(G, "Glutenvrije frikandel", labels=[ZG]),
            row(S, "dynamite", toon="Dynamite", labels=["pikant"]),
            row(S, "Mammoetworst", varianten=[("met saus", S, "Mammoetworst met saus")]),
            row(S, "Lookworst", varianten=sp("Lookworst speciaal")),
            row(S, "Paardenlookworst", varianten=sp("Paardenlookworst speciaal")),
            row(S, "Bockworst"),
            row(S, "Cervela rood krom", varianten=sp("Cervela rood krom speciaal"),
                desc="Uit de Kempen."),
            row(S, "Kaas cervela", varianten=sp("Kaas cervela speciaal"), desc="Uit de Kempen, met kaas."),
            row(S, "Loempia"),
            row(S, "Loempidel"),
            row(S, "Mini loempia's", dubbel=(V, "Mini loempia's")),
        ]},
        {"titel": "Gehakt, bouletten en vlees", "id": "gehakt", "rijen": [
            row(S, "Viandel", varianten=sp("Viandel speciaal"), halal=(H, "Viandel H")),
            row(S, "Spicy viandel", labels=["pikant"]),
            row(S, "Mexicano", halal=(H, "Mexicano H")),
            row(BO, "Boulet", varianten=[("speciaal", BO, "Boulet speciaal")], halal=(H, "Boulet H")),
            row(BO, "Boulet De ketel", toon="Boulet De Ketel",
                desc="Boulet met augurk, rode ui, mayonaise en bbq-saus."),
            row(BO, "Kippie boulet", varianten=[("speciaal", BO, "Kippie boulet speciaal")],
                desc="Uit de Kempen."),
            row(BO, "Pikante boulet", varianten=[("speciaal", BO, "Pikante boulet speciaal")],
                desc="Uit de Kempen. Echt pikant.", labels=["pikant"]),
            row(BO, "Berepoot"),
            row(S, "Hamburgervleesje"),
            row(S, "Crizly", halal=(H, "Crizly H")),
            row(S, "Ribster"),
            row(S, "Lucifer"),
            row(S, "Mini lucifers"),
            row(S, "Vuurvreter"),
            row(S, "Pikanto gehaktstaaf", labels=["pikant"]),
            row(S, "Zigeunerstick"),
            row(S, "Picknicker"),
            row(S, "Ragouzi"),
            row(S, "Boxstaef", desc="Krokant, met een beetje pit.", labels=["pikant"]),
            row(S, "De Perlut Kamping Kitsch"),
        ]},
        {"titel": "Kip", "id": "kip", "rijen": [
            row(S, "Kipcorn", halal=(H, "Kipcorn H")),
            row(S, "Kaas kipcorn"),
            row(S, "Kipkrokant"),
            row(S, "Chix"),
            row(S, "Nuggets", halal=(H, "Nuggets H (6)")),
            row(G, "Glutenvrije nuggets", labels=[ZG]),
            row(S, "Hotwings krokant 6 stuks", toon="Hotwings krokant", eenheid="6 stuks",
                desc="Licht pikant, in een krokant korstje.", halal=(H, "Hotwings H (6)"),
                labels=["pikant"]),
            halal_only("Hot & Spicy chicken bites H (6)", "Hot & spicy chicken bites", "6 stuks"),
            halal_only("Stripes H (6)", "Stripes", "6 stuks"),
            halal_only("Chunks H (6)", "Chunks", "6 stuks"),
            row(S, "Sweet chick-in chili"),
            row(S, "Knorkip", desc="Kippenballetjes met spek."),
            row(S, "Kippenboutjes"),
            row(S, "Belcanto crunch", desc="Op basis van kip."),
            row(S, "Belcrunch"),
        ]},
        {"titel": "Kroketten", "id": "kroketten", "rijen": [
            row(K, "Kaaskroket", desc="Met een fris slaatje.", dubbel=(V, "Kaaskroket"), labels=["veggie"]),
            row(G, "Glutenvrije kaaskroket (ook lactosevrij)", toon="Glutenvrije kaaskroket",
                desc="Ook zonder lactose.", labels=[ZG]),
            row(K, "Garnaalkroket", desc="Met een fris slaatje."),
            row(K, "Vleeskroket", nakijken=True),
            row(V, "Vegetarische vleeskroke", toon="Vegetarische vleeskroket", labels=["veggie"]),
            row(K, "Goulashkroket"),
            row(K, "Bitterballen"),
            row(V, "Vegetarische bitterballen", labels=["veggie"]),
            row(K, "Bamischijf", dubbel=(V, "Bamischijf"), labels=["veggie"]),
            row(K, "Bamiballetjes", dubbel=(V, "Bamiballetjes"), labels=["veggie"]),
            row(K, "Scampi look kroketjes", eenheid="4 stuks",
                desc="Ambachtelijk, met slaatje en honing-mosterddressing."),
            row(K, "Gamba green curry kroketjes", eenheid="3 stuks",
                desc="Met slaatje en honing-mosterddressing."),
            row(K, "Beer and chicken kroketjes", desc="Met kip en Brugse Zot, slaatje en honing-mosterddressing."),
            row(K, "Spicy Chorizo kroketjes", toon="Spicy chorizo kroketjes", labels=["pikant"]),
        ]},
        {"titel": "Kaas en veggie", "id": "veggie", "rijen": [
            row(S, "Kaassoufflé", dubbel=(V, "Kaassoufflé"), labels=["veggie"]),
            row(K, "Kaasballetjes", dubbel=(V, "Kaasballetjes"), labels=["veggie"]),
            row(S, "Mozzarella sticks", dubbel=(V, "Mozzarella sticks"), labels=["veggie"]),
            row(S, "Kaashartjes K3(lactosevrij)", toon="Kaashartjes K3", desc="Zonder lactose."),
            row(S, "Triangle trio van Crusty Cheese bites!!", toon="Trio crusty cheese bites",
                desc="Kaasbites met cheddar, guacamole en sriracha. Van elk 2."),
            row(S, "Hete kolen black cheese nuggets", desc="Pittige cheddarnuggets.",
                dubbel=(V, "Hete kolen black cheese nuggets"), labels=["veggie", "pikant"]),
            row(V, "Chili cheese nuggets", eenheid="6 stuks", desc="", labels=["veggie"]),
            row(V, "Veggie nacho cheese bites", desc="", labels=["veggie"]),
            row(V, "Broccoli nuggets", labels=["veggie"]),
            row(V, "Uiringen", labels=["veggie"]),
            row(V, "Vlammetjes", desc="", labels=["veggie"]),
            row(V, "Falafel", desc="", labels=["veggie"]),
            row(V, "Frikandel veggie", varianten=[("speciaal", V, "Frikandel speciaal veggie")],
                labels=["veggie"]),
            row(V, "Kipcorn veggie", labels=["veggie"]),
        ]},
        {"titel": "Vis", "id": "vis", "rijen": [
            row(S, "Calamares"),
            row(S, "Kibbeling"),
            row(S, "fish'n cheesio", toon="Fish'n cheesio", desc="Vis met een laagje kaas in een krokant jasje."),
        ]},
        {"titel": "Satés en stokken", "id": "sates", "rijen": [
            row(SA, "Saté"),
            row(SA, "Kipsaté"),
            row(SA, "Ardeense saté"),
            row(SA, "Sitostick", halal=(H, "Sito H")),
            row(SA, "ketelstok", toon="Ketelstok",
                desc="Ovenspek met lookworst, paprika en ui, met een sausje."),
        ]},
    ]})

    # K5 Burgers
    R.append({"id": "burgers", "titel": "Burgers", "h2": "Burgers", "groepen": [
        {"titel": "Ierse burgerplaten", "id": "burgerplaten", "rijen": [
            row(B, "Ketelburger plaat", desc="Ierse burger, sla, tomaat, rode ui, spiegelei, beenham, licht pittige saus."),
            row(B, "American burger plaat"),
            row(B, "Baconburger plaat"),
            row(B, "Bacon cheese burger plaat"),
            row(B, "Ardeense dubbel plaat"),
            row(B, "Biggetje plaat"),
            row(B, "Joppieburger plaat"),
            row(B, "Pepperburger plaat"),
            row(B, "Cheeseburger plaat", desc="Ierse burger, tomatenketchup, verse ui, cheddar."),
        ]},
        {"titel": "Bicky's", "id": "bicky", "rijen": [
            row(B, "Bicky burger", halal=(H, "Bicky H")),
            row(B, "Bicky speciaal"),
            row(B, "Bicky cheese", halal=(H, "Bicky cheese H")),
            row(B, "Bicky bacon"),
            row(B, "Bicky cheese bacon"),
            row(B, "Bicky chicken", halal=(H, "Bicky chicken H")),
            row(B, "Bicky mexicano", halal=(H, "Bicky mexicano H")),
            row(B, "Bicky veggie", labels=["veggie"]),
        ]},
        {"titel": "Kip, vis en vegan", "id": "kip-vis-vegan", "rijen": [
            row(B, "Kip burger hawai", toon="Kipburger hawai",
                desc="Krokante kipfilet, Ketelsaus, sla, tomaat, ei, ananas en gebakken ui."),
            row(B, "Fish burger"),
            row(B, "Vegan burger", labels=["veggie"]),
            row(B, "Ketel Smash Burger Vegan", desc="Zout, zuur en zoet.", labels=["veggie"], nakijken=True),
            row(B, "Legendary Lemmens", desc="Crumble burger met sla, tomaat, ei en burgersaus van De Vos Lemmens."),
        ]},
        {"titel": "Klassiek", "id": "klassiek", "rijen": [
            row(B, "Hamburger", desc="Enkel vlees en tomatenketchup."),
            row(B, "Cheeseburger"),
        ]},
    ]})

    # K6 Uit de ketel en schotels
    R.append({"id": "uit-de-ketel", "titel": "Uit de ketel", "h2": "Uit de ketel en schotels", "groepen": [
        {"titel": "Vers uit de ketel", "id": "stoofvlees", "rijen": [
            row("Vers uit de ketel", "Stoofvlees", desc="Van varkenswangetjes.", labels=["huisgemaakt"],
                dubbel=("Sauzen", "Stoofvlees")),
            row("Vers uit de ketel", "Vol au vent", toon="Vol-au-vent"),
            row("Vers uit de ketel", "Balletjes in tomatensaus"),
            row("Vers uit de ketel", "Huisbereide Kipsatés in pindasaus", toon="Kipsatés in pindasaus",
                labels=["huisgemaakt"]),
        ]},
        {"titel": "Schotels", "id": "schotels", "rijen": [
            row("Schotels uit De Ketel", "Schotel beenham", desc="Met frietjes, frisse salade en champignonsaus."),
            row("Schotels uit De Ketel", "Fish & chips", desc="Kibbeling, frietjes, verse tartare en groentjes."),
            row("Schotels uit De Ketel", "Bordje calamares en uiringen", desc="Met verse tartare en groentjes."),
            row("Schotels uit De Ketel", "Schotel prepare", toon="Schotel préparé",
                desc="Met frietjes, frisse salade en mayonaise."),
            row("Schotels uit De Ketel", "Duo van kroketten", desc="Een kaaskroket en een garnaalkroket met gemengd slaatje."),
            row("Schotels uit De Ketel", "Schotel Kipschnitzel", toon="Schotel kipschnitzel",
                desc="Met frietjes, groenten en saus naar keuze."),
        ]},
    ]})

    # K7 Salades en broodjes
    R.append({"id": "salades-broodjes", "titel": "Salades", "h2": "Salades en broodjes", "groepen": [
        {"titel": "Salades", "id": "salades", "rijen": [
            row("Salades", "Salade geitenkaas", desc="Geitenkaas, honing, Granny Smith, noten, dressing."),
            row("Salades", "Caeser kip", toon="Caesar met kip",
                desc="Lauw spek, ei, tomaat, croutons en verse parmezaan."),
            row("Salades", "Salade Scampi en Spek en Appel en dressing", toon="Salade scampi, spek en appel"),
            row("Salades", "Salade kibbeling", desc="Met verse tartare."),
            row("Salades", "Salade Calamaris", toon="Salade calamares", desc="Met verse tartare."),
            row("Salades", "Salade kipkrokantjes"),
            row("Salades", "Salade préparé"),
            row("Salades", "Salade gekookte ham"),
            row("Salades", "Salade Falafel", toon="Salade falafel", desc="Met lauwe falafel."),
            row("Salades", "Groot gemengd slaatje"),
        ]},
        {"titel": "Broodjes", "id": "broodjes", "rijen": [
            row("Broodjes", "Broodje martino",
                desc="Préparé, bbq-saus, mosterd, ketchup, ui, sla, tomaat en ei."),
            row("Broodjes", "Broodje mexicano"),
            row("Broodjes", "Broodje vleeskroket", nakijken=True),
            row("Broodjes", "Smos ham kaas", desc="Mayo, sla, ham, kaas, komkommer, tomaat en ei."),
            row("Broodjes", "Smos ham", desc="Mayo, ham, sla, tomaat, komkommer en ei."),
            row("Broodjes", "Smos kaas", desc="Mayo, kaas, sla, tomaat, komkommer en ei.", labels=["veggie"]),
        ]},
    ]})

    # K8 Voor de groep
    R.append({"id": "voor-de-groep", "titel": "Voor de groep", "h2": "Voor de groep", "groepen": [
        {"titel": None, "rijen": [
            row("Kip Bucket", "Kip Bucket", toon="Kip bucket", eenheid="vanaf",
                desc="Stel zelf je bucket samen: chunks, stripes, nuggets of hotwings, met sauzen naar keuze. "
                     "Al het kip in de bucket is halal."),
            row("Voor bij de borrel", "Borrelplank",
                desc="Snoeptomaatjes, komkommer, zilveruitjes, augurk, twee sausjes en snacks naar keuze."),
            row("Voor bij de borrel", "Veggie borrelplank", labels=["veggie"],
                desc="Snoeptomaatjes, komkommer, zilveruitjes, augurk, twee sausjes en snacks naar keuze."),
        ]}]})

    # K9 Zoet, drinken en extra's
    zoet = [
        row("Sweets", "Lemon Cheescake", toon="Lemon cheesecake"),
        row("Sweets", "Jaffa chocolate Donut", toon="Jaffa chocolate donut",
            desc="Donkere chocolade, frisse sinaasvulling."),
        row("Sweets", "Millionaires Dream Donut", toon="Millionaire's dream donut",
            desc="Gevuld met karamel, met koekjescrumble."),
        row("Sweets", "Muffin Red velvet", toon="Muffin red velvet", desc="Gevuld met witte chocolade."),
        row("Sweets", "Muffin Speculaas karamel", toon="Muffin speculaas-karamel"),
        row("Sweets", "Muffin Vanille citroen", toon="Muffin vanille-citroen"),
    ]
    extras = [
        row("Extra's", "Potje préparé"),
        row("Extra's", "Mosselen in 't zuur"),
        row("Extra's", "Potje bolletjes ajuin"),
        row("Extra's", "Gekookt eitje"),
    ]
    TOON_DRANK = {"Chaugfontaine rood": "Chaudfontaine rood", "canada dry": "Canada Dry",
                  "Blik jupiler": "Blik Jupiler", "Blik gini": "Blik Gini", "Blik sprite": "Blik Sprite",
                  "Blik fanta": "Blik Fanta", "Blik red bull": "Blik Red Bull", "Blik monster groen": "Blik Monster groen",
                  "Red bull zero": "Red Bull zero", "Ice tea": "Ice Tea", "Blik Schweppes agrum": "Blik Schweppes Agrum",
                  "Caprisun": "Capri-Sun"}
    dranken = {}
    for (rub, naam), it in ITEMS.items():
        if rub == "Dranken":
            take(rub, naam)
            dranken.setdefault(it["prijs"], []).append(TOON_DRANK.get(naam, naam))
    bons = []
    for (rub, naam), it in list(ITEMS.items()):
        if rub == "Cadeaubon":
            take(rub, naam)
            bons.append(it["prijs"].split(",")[0])
    R.append({"id": "zoet-drinken", "titel": "Zoet en drinken", "h2": "Zoet, drinken en extra's",
              "groepen": [{"titel": "Zoet", "id": "zoet", "rijen": zoet},
                          {"titel": "Extra's", "id": "extras", "rijen": extras}],
              "dranken": sorted(dranken.items(), key=lambda kv: float(kv[0].replace(",", "."))),
              "cadeaubon": bons})

    missing = [k for k in ITEMS if k not in USED]
    if missing:
        raise SystemExit(f"Niet ingedeeld: {missing}")
    return R


if __name__ == "__main__":
    R = kaart()
    n = sum(len(g["rijen"]) for r in R for g in r["groepen"])
    print(len(ITEMS), "producten, ", n, "rijen + naamlijsten")
