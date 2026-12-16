"""Snijdt en verkleint de foto's van de klant voor site-v2 (WebP).

python3 design/site-v2/_build/prep_images.py

Bron: assets/images/ (eigen foto's van De Ketel, uit hun WordPress-mediabibliotheek).
Niet gebruikt: zaak/gevel-houten-lamellen.jpg (Instagram-schermafdruk van een derde)
en gerechten/friet-burgers-met-logo.jpg (logo en hartje over de foto geplakt).

De uitsnede van de burger met mes (held-mes-uit.webp) komt uit tools/matte.py
(numpy + scipy, eenmalig gedraaid in een aparte venv) en wordt hier enkel verkleind.
"""
from pathlib import Path
from PIL import Image, ImageFilter

SITE = Path(__file__).resolve().parents[1]
ROOT = SITE.parents[1]
SRC = ROOT / "assets/images"
OUT = SITE / "assets/img"

# naam, bron, uitsnede (x0, y0, x1, y1) of None, breedtes
JOBS = [
    ("held-mes", "burgers/burger-mes-geel-oranje-bord.jpg", None, [800, 1125]),
    # zinnen met foto (STORY-08)
    ("in-friet", "gerechten/friet-snacks-doos.jpg", (520, 560, 1340, 1110), [480]),
    ("in-burger", "burgers/burger-mes-geel-groen-bord.jpg", (250, 40, 950, 700), [480]),
    ("in-sauzen", "zaak/sausflessen-potjes.jpg", (0, 560, 1440, 1440), [480]),
    ("in-snacks", "gerechten/friet-burgers-snacks-terras.jpg", (200, 540, 820, 960), [480]),
    # van het huis (PRODUCT-02)
    ("huis-ketelbekske", "gerechten/friet-pulled-pork-cheddar.jpg", None, [720, 960]),
    ("huis-ketelburger", "burgers/burger-spiegelei-geel.jpg", None, [720, 1125]),
    ("huis-beenham", "gerechten/schotel-vlees-saus.jpg", None, [720]),
    # rubrieken (home-index en kaart)
    ("r-friet", "gerechten/friet-snacks-doos.jpg", (300, 380, 1440, 1194), [800, 1140]),
    ("r-sauzen", "zaak/sausflessen-potjes.jpg", None, [800, 1440]),
    ("r-ketel", "gerechten/friet-pulled-pork-cheddar.jpg", None, [800, 960]),
    ("r-snacks", "gerechten/friet-burgers-snacks-terras.jpg", None, [800, 960]),
    ("r-burgers", "burgers/burger-spek-cheddar-groen.jpg", None, [800, 1125]),
    ("r-uitdeketel", "gerechten/schotel-calamares-kroket.jpg", None, [720]),
    ("r-salades", "gerechten/salade-bowl.jpg", None, [800, 1080]),
    ("r-groep", "gerechten/friet-salade-rood.jpg", None, [800, 1125]),
    ("r-zoet", "gerechten/wafel-fruitbeker.jpg", None, [720]),
    ("r-allergenen", "sfeer/aardappelzak-muur-sauzen.jpg", None, [800, 1440]),
    # zaak
    ("zaak-toog", "zaak/interieur-toog-cactus.jpg", (0, 330, 1152, 2048), [800, 1152]),
    ("zaak-sauzen", "zaak/sausflessen-potjes.jpg", None, [800]),
    ("eigenaar", "team/uitbaatster-portret-geel.jpg", None, [720]),
]


def run():
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = {}
    for name, src, box, widths in JOBS:
        im = Image.open(SRC / src).convert("RGB")
        if box:
            im = im.crop(box)
        for w in widths:
            w = min(w, im.width)
            h = round(im.height * w / im.width)
            out = im.resize((w, h), Image.LANCZOS) if w != im.width else im.copy()
            if w < im.width:
                out = out.filter(ImageFilter.UnsharpMask(radius=0.6, percent=40, threshold=2))
            out.save(OUT / f"{name}-{w}.webp", quality=80, method=6)
            sizes[f"{name}-{w}"] = (w, h)
    # uitsnede held (RGBA, zelfde maten als held-mes)
    cut = SITE / "_build/src/held-mes-uit.png"
    if cut.exists():
        c = Image.open(cut)
        for w in (800, 1125):
            o = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS) if w != c.width else c
            o.save(OUT / f"held-mes-uit-{w}.webp", quality=82, method=6)
    # OG-beeld 1200x630
    og = Image.open(SRC / "burgers/burger-mes-geel-oranje-bord.jpg").convert("RGB")
    og = og.crop((0, 40, 1125, 40 + 591)).resize((1200, 630), Image.LANCZOS)
    og.save(OUT / "og-de-ketel.jpg", quality=84)
    for k, v in sorted(sizes.items()):
        print(k, v)


if __name__ == "__main__":
    run()
