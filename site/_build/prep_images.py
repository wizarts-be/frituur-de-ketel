"""Webformaten voor site/ uit assets/images. python3 site/_build/prep_images.py"""
from PIL import Image
from pathlib import Path
R = Path(__file__).resolve().parents[2]; A = R/'assets/images'; O = R/'site/assets/img'
O.mkdir(parents=True, exist_ok=True)
JOBS = {  # naam: (bron, breedtes, crop als fractie of None)
 'portret': ('team/uitbaatster-portret-geel.jpg', (600, 900), None),
 'team': ('team/team-goodvibes.jpg', (800, 1200), None),
 'burger-groen': ('burgers/burger-spek-groen.jpg', (700, 1100), None),
 'burger-cheddar': ('burgers/burger-cheddar-groen.jpg', (700, 1100), None),
 'ketelburger': ('burgers/burger-spiegelei-geel.jpg', (700, 1100), None),
 'burger-mes': ('burgers/burger-mes-geel-groen-bord.jpg', (700, 1100), None),
 'ketelbekske': ('gerechten/bakje-paars.jpg', (700, 1100), None),
 'friet-salade': ('gerechten/friet-salade-rood.jpg', (700, 1100), None),
 'fish-chips': ('gerechten/fish-and-chips.jpg', (700, 1100), (0, 0, 1, .9)),
 'sauzen': ('zaak/sausflessen-potjes.jpg', (700, 1100), None),
 'muur': ('sfeer/aardappelzak-muur-sauzen.jpg', (700, 1100), None),
 'friet-doos': ('gerechten/friet-snacks-doos.jpg', (700, 1100), None),
 'terras-tafel': ('gerechten/friet-burgers-snacks-terras.jpg', (700, 960), None),
}
for n, (src, ws, crop) in JOBS.items():
    im = Image.open(A/src).convert('RGB')
    if crop:
        w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    for w in ws:
        c = im.copy()
        if c.width > w: c = c.resize((w, round(c.height*w/c.width)), Image.LANCZOS)
        c.save(O/f'{n}-{w}.webp', quality=80, method=6)
    print(n, im.size)
og = Image.open(A/'burgers/burger-spiegelei-geel.jpg').convert('RGB').resize((1200, 781)).crop((0, 75, 1200, 705))
og.save(O/'og.jpg', quality=82)
