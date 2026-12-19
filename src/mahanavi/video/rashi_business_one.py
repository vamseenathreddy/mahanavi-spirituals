"""2027 business Short (Telugu) for ONE rashi: suitable businesses, 12 months with stars, friendly precautions.

    python -m mahanavi.video.rashi_business_one --rashi 0 --out out/b.mp4 [--still out/b.png]"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from mahanavi.content import rashi_business as rb
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_short as base
from mahanavi.video.lakshmi_name_short import GOLD, H, W, WHITE
from mahanavi.video.rashi_month_short import STAR_GOLD, ZOD, emoji, tf
from mahanavi.video.rashi_year_short import CH, CW, _star

SECONDS = 14.0
GREEN, AMBER = (150, 235, 170), (255, 205, 130)
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


# Backgrounds (owner 2026-12-18: the purple starry sky was already used for the 2027 yearly rashi cards, so this Short gets its own).
THEMES = {
    "emerald": dict(top=(3, 36, 31), mid=(5, 62, 52), bot=(1, 15, 16), glow=(14, 122, 92), glow2=(10, 84, 70), lines=(110, 215, 170),
                    neb=(26, 150, 118), tw=(215, 245, 232), outline=(78, 138, 122), note=(165, 200, 190)),
    "maroon": dict(top=(66, 8, 24), mid=(92, 14, 30), bot=(22, 3, 12), glow=(170, 44, 52), glow2=(120, 28, 40), lines=(236, 168, 100),
                   neb=(196, 62, 70), tw=(255, 232, 214), outline=(140, 88, 92), note=(212, 176, 176)),
    # love life Short (owner 2026-12-18: "some love background, not emerald"): rose and wine; the soft hearts are drawn by the love scene so they can beat
    "love": dict(top=(60, 6, 40), mid=(98, 12, 64), bot=(26, 3, 24), glow=(218, 62, 112), glow2=(150, 34, 94), lines=(255, 170, 200),
                 neb=(222, 72, 132), tw=(255, 232, 242), outline=(150, 92, 122), note=(226, 184, 206)),
    # Sade Sati Short (owner 2026-12-19 00:02: "background should be rich blue"): royal and navy blue, a true blue (hue about 220), not the violet sky of the yearly cards
    "blue": dict(top=(3, 24, 84), mid=(6, 58, 156), bot=(2, 10, 46), glow=(36, 124, 238), glow2=(20, 84, 186), lines=(150, 206, 255),
                 neb=(30, 112, 226), tw=(226, 240, 255), outline=(86, 132, 196), note=(176, 208, 244)),
    # bronze and deep brown (the "most powerful rashis" card, with the Sun)
    "bronze": dict(top=(44, 26, 8), mid=(84, 52, 14), bot=(20, 11, 4), glow=(206, 142, 40), glow2=(146, 94, 26), lines=(246, 206, 130),
                   neb=(196, 128, 44), tw=(255, 240, 214), outline=(150, 114, 70), note=(224, 196, 150)),
    # owner 2026-12-19 19:41 IST: "change background theme to gold". A rich, bright gold sky; the headings turn deep brown ("head") so they read on gold
    "gold": dict(top=(150, 100, 16), mid=(228, 172, 46), bot=(174, 118, 24), glow=(255, 224, 120), glow2=(240, 184, 60), lines=(255, 240, 180),
                 neb=(255, 206, 90), tw=(255, 252, 236), outline=(176, 124, 40), note=(60, 30, 2), head=(40, 18, 0), sub=(84, 42, 0), body=(40, 18, 0)),
}
THEME = "emerald"


def heart_specs(seed: int = 5) -> list[tuple[float, float, float, float, float]]:
    """(centre x, centre y, size, opacity, beat delay in s) of the soft hearts of the love card, in card units (1080 x 1920)"""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(26):
        cx, cy, k = float(rng.uniform(0, CW)), float(rng.uniform(0, CH)), float(rng.uniform(1.6, 6.5))
        out.append((cx, cy, k, rng.uniform(26, 70) / 255.0 * (1.3 if k > 4.5 else 1.0), float(rng.uniform(0, 2.0))))
    return out


def couple_silhouette(scale: float = 0.78) -> Image.Image:
    """a happy couple facing each other and holding both hands, the girl lifting one leg up behind her; a dark silhouette (RGBA, built from simple
    shapes, 700 x 420 units times scale) with a closed happy eye on each profile (no mouth: a drawn smile looked like open teeth); the ground line is the bottom edge"""
    k = 4
    w, h = 700, 420
    im = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col, lite = (22, 3, 26, 240), (255, 205, 222, 235)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    E = lambda cx, cy, rx, ry: [(cx - rx) * k, (cy - ry) * k, (cx + rx) * k, (cy + ry) * k]

    def limb(pts, wd):
        d.line(P(pts), fill=col, width=int(wd * k), joint="curve")
        for x, y in pts:
            d.ellipse(E(x, y, wd / 2, wd / 2), fill=col)
    # man, facing right
    d.ellipse(E(255, 92, 26, 29), fill=col)                                                     # head
    d.polygon(P([(277, 92), (288, 98), (277, 103)]), fill=col)                                  # nose and chin of the profile
    d.polygon(P([(243, 116), (267, 116), (269, 140), (241, 140)]), fill=col)                    # neck
    d.polygon(P([(224, 142), (288, 142), (280, 252), (230, 252)]), fill=col)                    # shoulders and torso
    d.ellipse(E(256, 146, 34, 14), fill=col)
    d.polygon(P([(231, 246), (258, 246), (254, 408), (232, 408)]), fill=col)                    # legs
    d.polygon(P([(256, 246), (281, 246), (278, 408), (258, 408)]), fill=col)
    d.ellipse(E(243, 408, 24, 7), fill=col)
    d.ellipse(E(272, 408, 24, 7), fill=col)
    limb([(278, 152), (318, 204), (352, 246)], 16)                                              # both arms reach out to hold her hands
    limb([(272, 160), (314, 216), (349, 258)], 16)
    # woman, facing left, leaning in
    d.ellipse(E(446, 104, 24, 27), fill=col)                                                    # head
    d.polygon(P([(425, 102), (420, 110), (430, 116)]), fill=col)                                # nose and chin
    d.ellipse(E(462, 78, 15, 15), fill=col)                                                     # hair bun
    d.polygon(P([(452, 92), (488, 96), (505, 150), (490, 176), (468, 130)]), fill=col)          # hair flowing behind her
    d.polygon(P([(438, 128), (456, 128), (458, 152), (438, 152)]), fill=col)                    # neck
    d.polygon(P([(414, 150), (478, 150), (470, 228), (426, 228)]), fill=col)                    # shoulders and bodice
    d.polygon(P([(424, 222), (472, 222), (532, 352), (392, 360)]), fill=col)                    # flowing dress
    d.arc(E(462, 356, 70, 12), 0, 180, fill=col, width=5 * k)
    limb([(440, 350), (438, 408)], 11)                                                          # standing leg
    d.ellipse(E(432, 408, 14, 6), fill=col)
    limb([(472, 346), (496, 380), (538, 330)], 11)                                              # the other leg folds up behind her
    d.ellipse(E(543, 325, 11, 6), fill=col)
    limb([(424, 160), (388, 208), (352, 248)], 14)                                              # both arms hold his hands
    limb([(430, 168), (390, 222), (349, 258)], 14)
    d.ellipse(E(351, 252, 10, 14), fill=col)                                                    # joined hands
    for cx, cy, sg in ((259, 90, 1), (441, 102, -1)):                                           # happy faces: closed smiling eye and a smile
        d.arc(E(cx + 9 * sg, cy - 2, 5, 4), 200, 340, fill=lite, width=int(1.8 * k))
    return im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)


def silhouette_origin(sil: Image.Image) -> tuple[int, int]:
    return int(CW / 2 - sil.width / 2), CH - 6 - sil.height


def _couple(g: np.ndarray) -> np.ndarray:
    """warm rose glow low in the sky and the couple standing in it (love card only)"""
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    d = np.sqrt(((xx - CW / 2) / 430) ** 2 + ((yy - 1790) / 330) ** 2)
    g = g + (np.clip(1 - d, 0, 1) ** 1.6 * 0.75)[..., None] * np.asarray((255, 130, 150), np.float32)
    sil = couple_silhouette()
    x0, y0 = silhouette_origin(sil)
    a = np.asarray(sil.getchannel("A"), np.float32)[..., None] / 255.0
    g[y0:y0 + sil.height, x0:x0 + sil.width] = g[y0:y0 + sil.height, x0:x0 + sil.width] * (1 - a) + np.asarray(sil.convert("RGB"), np.float32) * a
    return g


def background(theme: str = THEME) -> Image.Image:
    """deep gradient, soft glows and light shafts, a faint flower-of-life lattice (stronger at the edges so the text stays clean),
    and soft golden bokeh. No pin-point dots, so nothing competes with the rating stars."""
    t = THEMES[theme]
    y = np.linspace(0, 1, CH, dtype=np.float32)[:, None, None]
    top, mid, bot = (np.array(t[k], np.float32) for k in ("top", "mid", "bot"))
    g = np.broadcast_to(np.where(y < 0.45, top + (mid - top) * (y / 0.45), mid + (bot - mid) * ((y - 0.45) / 0.55)), (CH, CW, 3)).copy()
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)

    def blob(cx, cy, rx, ry, color, k):
        d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        return (np.clip(1 - d, 0, 1) ** 2 * k)[..., None] * np.asarray(color, np.float32)

    g += blob(CW * 0.5, 170, 980, 460, t["glow"], 0.5)                       # warm light behind the heading
    g += blob(CW * 0.95, 1050, 760, 760, t["glow2"], 0.35)
    g += blob(CW * 0.05, 1500, 620, 620, t["glow2"], 0.28)
    for off, w in ((-300.0, 150.0), (380.0, 110.0)):                           # two soft diagonal light shafts
        d = (xx * 0.5 + yy * 0.866 - (off + CH * 0.36)) / w
        g += (np.exp(-d * d) * 0.07)[..., None] * np.asarray(t["glow"], np.float32)
    lay = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    r = 120
    for row in range(-1, int(CH / (r * 0.866)) + 3):
        for col in range(-1, CW // r + 3):
            cx, cy = col * r + (r / 2 if row % 2 else 0), row * r * 0.866
            ld.ellipse([cx - r, cy - r, cx + r, cy + r], outline=t["lines"] + (255,), width=2)
    la = np.asarray(lay.getchannel("A"), np.float32) / 255.0
    edge = np.clip(((xx - CW / 2) / (CW / 2)) ** 2 + ((yy - CH / 2) / (CH / 2)) ** 2, 0, 1) ** 0.8
    a = (la * (0.22 + 0.78 * edge) * 0.13)[..., None]                          # faint, mostly at the edges
    g = g * (1 - a) + np.asarray(t["lines"], np.float32) * a
    rng = np.random.default_rng(23)
    for _ in range(30):                                                         # soft golden bokeh
        cx, cy, rr = float(rng.uniform(0, CW)), float(rng.uniform(0, CH)), float(rng.uniform(14, 52))
        x0, x1, y0, y1 = int(max(cx - rr, 0)), int(min(cx + rr, CW)), int(max(cy - rr, 0)), int(min(cy + rr, CH))
        if x1 > x0 and y1 > y0:
            d = np.sqrt((xx[y0:y1, x0:x1] - cx) ** 2 + (yy[y0:y1, x0:x1] - cy) ** 2) / rr
            ring = np.clip(1 - d, 0, 1) * 0.5 + np.clip(1 - np.abs(d - 0.9) * 8, 0, 1) * 0.5
            g[y0:y1, x0:x1] += ring[..., None] * np.asarray(GOLD, np.float32) * float(rng.uniform(0.05, 0.11))
    if theme == "love":
        g = _couple(g)
    g += rng.normal(0, 0.9, (CH, CW, 1)).astype(np.float32)                    # dither, so dark gradients do not band after encoding
    return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))


Y0, ROWH = 472, 52      # owner 2026-12-18: content sits higher so nothing touches the Shorts buttons


def slot_xy(i: int, s: int) -> tuple[float, float]:
    """Centre of star slot s (0..4) in month row i, on the 1080x1920 canvas."""
    return 300 + s * 46, Y0 + i * ROWH + 25


def draw_row(d, c: dict, i: int, stars: bool = True) -> None:
    m = c["months"][i]
    yy = Y0 + i * ROWH
    if i % 2 == 0:
        d.rounded_rectangle([40, yy - 3, CW - 40, yy + ROWH - 8], radius=14, fill=(255, 255, 255, 14))
    d.text((62, yy + 3), m["month_te"], font=tf(34, "Bold"), fill=WHITE)
    if stars:
        for s in range(5):
            _star(d, 300 + s * 46, yy + 25, 18, s < m["stars"])
    d.text((540, yy + 10), m["phrase"], font=tf(27, "Medium"), fill=(255, 235, 170) if m["stars"] >= 4 else WHITE)


def card(rashi: int, rows: bool = True, theme: str = THEME) -> Image.Image:
    c = rb.one(rashi)
    img = background(theme)
    d = ImageDraw.Draw(img, "RGBA")
    z = emoji(ZOD[rashi], 80)
    t1 = f"{c['disp']} రాశి వారి వ్యాపారం"
    f1 = tf(62, "Black")
    w1 = d.textlength(t1, font=f1) + (z.width + 18 if z else 0)
    x = int((CW - w1) / 2)
    if z:
        img.paste(z, (x, 62), z)
        x += z.width + 18
    d.text((x, 60), t1, font=f1, fill=GOLD)
    t2 = "2027 లో ఎలా ఉంటుంది?"
    d.text(((CW - d.textlength(t2, font=f1)) / 2, 148), t2, font=f1, fill=WHITE)
    # businesses that suit
    d.text((60, 226), "మీకు సరిపోయే వ్యాపారాలు", font=tf(36, "Black"), fill=GOLD)
    fl = tf(34, "Bold")
    tl = f"రాశి అధిపతి: {c['lord']}"
    d.text((CW - 60 - d.textlength(tl, font=fl), 228), tl, font=fl, fill=(255, 235, 170))
    fb = tf(32, "Bold")
    for k, b in enumerate(c["business"]):           # two columns, three rows
        d.text((84 + (k // 3) * 480, 276 + (k % 3) * 42), "•  " + b, font=base._fit(d, "•  " + b, 32, "Bold", 440), fill=WHITE)
    # months
    y0 = Y0
    d.text((60, y0 - 50), "నెలవారీ వ్యాపార ఫలితం", font=tf(36, "Black"), fill=GOLD)
    rowh = ROWH
    for i in range(12 if rows else 0):
        draw_row(d, c, i)
    # precautions
    y = y0 + 12 * rowh + 14
    d.text((60, y), "తీసుకోవాల్సిన జాగ్రత్తలు", font=tf(36, "Black"), fill=AMBER)
    for t in c["tips"]:
        y += 44
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 29, "Medium", CW - 140), fill=WHITE)
    y += 50
    d.text((60, y), "ఎవరితో జాగ్రత్తగా ఉండాలి", font=tf(36, "Black"), fill=AMBER)
    for t in c["people"]:
        y += 44
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 29, "Medium", CW - 140), fill=WHITE)
    l1, l2 = lines_for("rashi_business")
    size = 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1400 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(24, "Medium")
    d.text(((CW - d.textlength(DISCLAIMER, font=fd)) / 2, 1572), DISCLAIMER, font=fd, fill=THEMES[theme]["note"])
    return img.resize((W, H), Image.LANCZOS)


def render(rashi: int, out: Path, still: Path | None = None, music: Path | None = None) -> Path:
    orig, base.card = base.card, lambda: card(rashi)          # reuse the video encoder of the all-rashi card ...
    try:
        return base.render(out, still, music)
    finally:
        base.card = orig                                       # ... and give the all-rashi card back afterwards


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    ap.add_argument("--out", type=Path, default=Path("out/rashi_business_one.mp4"))
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.rashi, a.out, a.still))


if __name__ == "__main__":
    main()
