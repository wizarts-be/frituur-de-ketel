"""Beelden voor site-v3 (enkel scherpe studiofoto's, nooit opgeschaald).
Draait met numpy/scipy (hero-uitbreiding): de scratch-venv of elke python met numpy, scipy en Pillow."""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter1d

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "assets/images"
OUT = Path(__file__).resolve().parents[1] / "assets/img"


def save(im, name, widths, q=82):
    for w in widths:
        x = im if im.width == w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        x.save(OUT / f"{name}-{w}.webp", quality=q, method=6)


def crop_ratio(im, rw, rh, fx=.5, fy=.5):
    W, H = im.size
    if W / H > rw / rh:
        nw = round(H * rw / rh); x = round((W - nw) * fx); return im.crop((x, 0, x + nw, H))
    nh = round(W * rh / rw); y = round((H - nh) * fy); return im.crop((0, y, W, y + nh))


def held_breed():
    """Studioachtergrond links verlengen: de burger blijft op ware grootte, de titel krijgt rustig groen."""
    src = Image.open(SRC / "burgers/burger-spek-groen.jpg").convert("RGB")
    a = np.asarray(src).astype(float)
    EXT, B = 760, 320
    col = gaussian_filter1d(a[:, :12, :].mean(axis=1), 8, axis=0)
    fill = np.repeat(col[:, None, :], EXT, axis=1) * np.linspace(.95, 1, EXT)[None, :, None]
    t = np.linspace(0, 1, B)[None, :, None] ** 1.5
    a[:, :B, :] = a[:, :B, :] * t + col[:, None, :] * (1 - t)
    c = np.concatenate([fill, a], axis=1)
    c += np.random.default_rng(1).normal(0, 1.4, c.shape)
    return Image.fromarray(np.clip(c, 0, 255).astype("uint8"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hb = held_breed()
    save(hb, "held-breed", [1280, hb.width])
    hb.crop((hb.width - 1200 - 40, 51, hb.width - 40, 681)).save(OUT / "og-de-ketel.jpg", quality=86)
    g = Image.open(SRC / "burgers/burger-spek-groen.jpg").convert("RGB")
    save(crop_ratio(g, 4, 3, .5, .7), "held-gsm", [600, 900])
    save(crop_ratio(Image.open(SRC / "zaak/sausflessen-potjes.jpg").convert("RGB"), 4, 5, .5, .5), "sauzen", [720, 1080])
    save(Image.open(SRC / "burgers/burger-spiegelei-geel.jpg").convert("RGB"), "ketelburger", [800, 1125])
    save(Image.open(SRC / "gerechten/friet-pulled-pork-cheddar.jpg").convert("RGB"), "ketelbekske", [640, 960])
    fc = Image.open(SRC / "gerechten/fish-and-chips.jpg").convert("RGB").crop((0, 0, 1440, 1080))
    save(fc, "fishchips", [800, 1200])
    for naam, f in [("m-burgers", "burgers/burger-cheddar-groen.jpg"), ("m-salades", "gerechten/friet-salade-rood.jpg"),
                    ("m-ketel", "gerechten/bakje-paars.jpg")]:
        save(crop_ratio(Image.open(SRC / f).convert("RGB"), 16, 9, .5, .55), naam, [800, 1125])
    print("ok", sorted(p.name for p in OUT.glob("*.webp")))


if __name__ == "__main__":
    main()
