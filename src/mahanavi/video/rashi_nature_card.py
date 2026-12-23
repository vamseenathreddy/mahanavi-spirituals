"""
Video card for content/rashi_nature_2027: cracked glass (trust once broken) on deep plum, Shiva and Durga in gold rings beside the year, four large ruby rows with each
sign's nature, the other eight in a compact grid, and a cool blue panel with one mantra for cooling anger. All text is on screen from the first frame and never moves; only small glints run along the cracks, each a whole number of times
per loop, so the Short replays without a seam. Mahanavi music only (rashi_business_anim.render).
"""
from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mahanavi.config import PROJECT_ROOT
from mahanavi.content import rashi_nature_2027 as T
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import zodiac_glyphs as zg
from mahanavi.video.rashi_2027_table import fit, font
from mahanavi.video.rashi_year_short import CH, CW

SECONDS = 12.0
CX = 500                                   # visual centre: the right edge of the screen carries the Shorts buttons
LEFT, RIGHT = 48, 940
ROW_Y, ROW_H, ROW_GAP = 408, 166, 8        # the four large rows
GRID_Y, CELL_H, CELL_GAP = 1108, 72, 6     # the other eight, two per row
PANEL = (48, 1424, 940, 1652)              # the mantra; the Shorts title bar begins below about 1650
DEITIES = PROJECT_ROOT / "assets" / "images" / "deities"
# picture, centre of the face crop and its side (source pixels), centre of the ring on the card
GODS = (("shiva_n2", (139, 136), 196, (164, 136)), ("durga_g2", (153, 108), 168, (836, 136)))
GOD_R = 94
CRACK_AT = (500, 112)

IVORY = (255, 246, 232)
CREAM = (255, 222, 204)
GOLD_TOP, GOLD_LOW = (255, 244, 188), (246, 170, 52)
RUBY_TOP, RUBY_LOW = (188, 24, 52), (112, 6, 34)


def _cracks() -> tuple[list[list[tuple[float, float]]], list[list[tuple[float, float]]]]:
    """(rays from the impact point, short connecting pieces and branches)"""
    rnd = random.Random(41)
    ox, oy = CRACK_AT
    rays, bits = [], []
    for k in range(13):
        ang = 2 * math.pi * k / 13 + rnd.uniform(-0.16, 0.16)
        pts, x, y, d = [(float(ox), float(oy))], float(ox), float(oy), 0.0
        while -60 < x < CW + 60 and -60 < y < CH + 60:
            step = rnd.uniform(70, 170)
            a = ang + rnd.uniform(-0.22, 0.22)
            x, y, d = x + step * math.cos(a), y + step * math.sin(a), d + step
            pts.append((x, y))
        rays.append(pts)
    for i, ray in enumerate(rays):
        nxt = rays[(i + 1) % len(rays)]
        for j in (1, 3, 5):
            if j < len(ray) and j < len(nxt) and rnd.random() < 0.75:
                mid = ((ray[j][0] + nxt[j][0]) / 2 + rnd.uniform(-34, 34), (ray[j][1] + nxt[j][1]) / 2 + rnd.uniform(-34, 34))
                bits.append([ray[j], mid, nxt[j]])
        for p in ray[2::2]:
            if rnd.random() < 0.6:
                a = rnd.uniform(0, 2 * math.pi)
                q = (p[0] + rnd.uniform(40, 110) * math.cos(a), p[1] + rnd.uniform(40, 110) * math.sin(a))
                bits.append([p, q])
    return rays, bits


def _background() -> Image.Image:
    y = np.linspace(0, 1, CH)[:, None]
    stops = np.array([0.0, 0.34, 0.68, 1.0])
    cols = np.array([(34, 8, 44), (20, 10, 48), (16, 8, 36), (48, 6, 26)], np.float32)
    grad = np.stack([np.interp(y[:, 0], stops, cols[:, c]) for c in range(3)], axis=1)
    g = np.repeat(grad[:, None, :], CW, axis=1)
    yy, xx = np.mgrid[0:CH, 0:CW]
    halo = np.exp(-(((xx - CRACK_AT[0]) / 460.0) ** 2 + ((yy - CRACK_AT[1] - 90) / 340.0) ** 2))
    g = g + halo[..., None] * np.array([92, 18, 62], np.float32)
    img = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")

    rays, bits = _cracks()
    rnd = random.Random(9)
    for i, a in enumerate(rays):                               # see-through shards between neighbouring cracks
        b = rays[(i + 1) % len(rays)]
        for j in range(0, min(len(a), len(b)) - 1):
            if rnd.random() < 0.38:
                shard = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
                ImageDraw.Draw(shard).polygon([a[j], a[j + 1], b[j + 1], b[j]], fill=rnd.choice([(255, 220, 255), (190, 160, 255), (255, 170, 200)]) + (rnd.randint(9, 24),))
                img.alpha_composite(shard)
    glow = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for p in rays:
        gd.line(p, fill=(230, 170, 255, 62), width=9, joint="curve")
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(img, "RGBA")

    def fade(q, near: int) -> int:
        return max(20, int(near - 0.085 * math.dist(q, CRACK_AT)))

    for p in rays:
        for q0, q1 in zip(p, p[1:]):
            d.line([(q0[0] + 4, q0[1] + 3), (q1[0] + 4, q1[1] + 3)], fill=(0, 0, 0, 90), width=2)
            d.line([q0, q1], fill=(255, 232, 250, fade(q0, 135)), width=3)
    for p in bits:
        d.line(p, fill=(255, 232, 250, fade(p[0], 90)), width=2)
    for radius in (70, 150, 250):                              # rings around the point of impact
        pts = []
        for p in rays:
            x, y_ = NatureScene._along(p, min(1.0, radius / max(1.0, sum(math.dist(u, v) for u, v in zip(p, p[1:])))))
            pts.append((x, y_))
        for k, (q0, q1) in enumerate(zip(pts, pts[1:] + pts[:1])):
            if (k + radius) % 4:
                d.line([q0, q1], fill=(255, 232, 250, fade(q0, 112)), width=2)

    d.rounded_rectangle([14, 14, CW - 15, CH - 15], radius=48, outline=(236, 182, 90, 210), width=4)
    d.rounded_rectangle([28, 28, CW - 29, CH - 29], radius=38, outline=(236, 182, 90, 90), width=2)
    return img


def _ramp(top: int, bottom: int, c0, c1) -> Image.Image:
    """vertical gradient over the whole canvas that runs from c0 at y=top to c1 at y=bottom"""
    u = np.clip((np.arange(CH) - top) / max(1, bottom - top), 0, 1)[:, None]
    col = np.array(c0, np.float32) * (1 - u) + np.array(c1, np.float32) * u
    return Image.fromarray(np.repeat(col[:, None, :], CW, axis=1).astype(np.uint8), "RGB").convert("RGBA")


def _letters(img: Image.Image, x: float, y: float, text: str, face, anchor: str, top, low=None) -> None:
    """clean lettering: one soft shadow for contrast, then the colour (a gradient when `low` is given). No outline and no raised edge, so the gaps
    inside the Telugu letters stay open on a phone (owner 2026-12-23: the outlined, embossed text looked heavily bold)."""
    d = ImageDraw.Draw(img, "RGBA")
    _x0, y0, _x1, y1 = d.textbbox((x, y), text, font=face, anchor=anchor)
    shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shade).text((x + 2, y + 3), text, font=face, anchor=anchor, fill=(0, 0, 0, 200))
    img.alpha_composite(shade.filter(ImageFilter.GaussianBlur(2.6)))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text((x, y), text, font=face, anchor=anchor, fill=255)
    img.paste(_ramp(int(y0), int(y1), top, low or top), (0, 0), mask)


def _medal(img: Image.Image, rashi: int, cx: float, cy: float, radius: int) -> None:
    """the rashi's symbol in a gold ring"""
    s = 3
    size = (radius * 2 + 12) * s
    lay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    mid = size / 2
    r = radius * s
    d.ellipse([mid - r, mid - r, mid + r, mid + r], fill=(30, 6, 34, 245), outline=(255, 205, 100, 255), width=max(3, radius // 12) * s)
    box = radius * 1.12
    if rashi == 0:                       # Mesha: the two curled horns and the stem, as on the other rashi cards
        strokes = [[(sg * 0.42 * (1 - math.cos(math.radians(t))), -0.42 * math.sin(math.radians(t))) for t in range(0, 205, 5)] for sg in (-1, 1)]
        strokes.append([(0.0, 0.95 * k / 20) for k in range(21)])
        ys = [y for st in strokes for _, y in st]
        xs = [x for st in strokes for x, _ in st]
        k = min(box / (max(xs) - min(xs)), box / (max(ys) - min(ys)))
        my = (max(ys) + min(ys)) / 2
        strokes = [[(x * k, (y - my) * k) for x, y in st] for st in strokes]
    else:
        strokes = zg.strokes(rashi, box, box)
    width = max(4, radius // 9) * s
    for st in strokes:
        pts = [(mid + x * s, mid + y * s) for x, y in st]
        d.line(pts, fill=(255, 224, 140, 255), width=width, joint="curve")
        for px, py in (pts[0], pts[-1]):
            d.ellipse([px - width / 2, py - width / 2, px + width / 2, py + width / 2], fill=(255, 224, 140, 255))
    lay = lay.resize((size // s, size // s), Image.LANCZOS)
    img.alpha_composite(lay, (int(round(cx - size / s / 2)), int(round(cy - size / s / 2))))


def _god(img: Image.Image, name: str, face, side: int, at, radius: int) -> None:
    """a deity's face in a double gold ring with a soft halo behind it"""
    cx, cy = at
    halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([cx - radius - 16, cy - radius - 16, cx + radius + 16, cy + radius + 16], fill=(255, 196, 90, 120))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(14)))
    half = side / 2
    pic = Image.open(DEITIES / f"{name}.jpg").convert("RGB").crop((int(face[0] - half), int(face[1] - half), int(face[0] + half), int(face[1] + half)))
    size = radius * 2
    pic = pic.resize((size, size), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    img.paste(pic, (cx - radius, cy - radius), mask.resize((size, size), Image.LANCZOS))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([cx - radius - 2, cy - radius - 2, cx + radius + 2, cy + radius + 2], outline=(255, 214, 120, 255), width=8)
    d.ellipse([cx - radius - 10, cy - radius - 10, cx + radius + 10, cy + radius + 10], outline=(255, 214, 120, 150), width=2)


def text_layer() -> Image.Image:
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    rows = T.table()

    # heading
    year = str(T.YEAR)
    _letters(img, CX, 102, year, font(142, 800, 100), "mm", GOLD_TOP, GOLD_LOW)
    for name, face, side, at in GODS:
        _god(img, name, face, side, at, GOD_R)
    _letters(img, CX, 220, T.HEAD_1, fit(T.HEAD_1, 110, 700, 480), "mm", IVORY)

    ribbon = [(LEFT, 288), (RIGHT, 288), (RIGHT - 30, 342), (RIGHT, 396), (LEFT, 396), (LEFT + 30, 342)]
    mask = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(mask).polygon(ribbon, fill=255)
    img.paste(_ramp(288, 396, RUBY_TOP, RUBY_LOW), (0, 0), mask)
    d.line(ribbon + [ribbon[0]], fill=(255, 208, 110, 255), width=4, joint="curve")
    _letters(img, CX, 342, T.HEAD_2, fit(T.HEAD_2, 90, 700, RIGHT - LEFT - 80), "mm", IVORY)

    # the four large rows
    for i, r in enumerate(rows[:T.TOP]):
        top = ROW_Y + i * (ROW_H + ROW_GAP)
        box = [LEFT, top, RIGHT, top + ROW_H]
        card = Image.new("L", (CW, CH), 0)
        ImageDraw.Draw(card).rounded_rectangle(box, radius=34, fill=255)
        ruby = _ramp(top, top + ROW_H, (150, 18, 52), (74, 6, 38))
        ruby.putalpha(card.point(lambda v: v * 232 // 255))
        img.alpha_composite(ruby)
        d.rounded_rectangle(box, radius=34, outline=(255, 206, 108, 255 if i == 0 else 170), width=5 if i == 0 else 3)
        _medal(img, r["rashi"], LEFT + 60, top + 50, 42)
        _letters(img, LEFT + 124, top + 54, r["name"], font(76, 700), "lm", IVORY)
        _letters(img, RIGHT - 24, top + 56, f"{r['score']}%", font(96, 700, 100), "rm", GOLD_TOP, GOLD_LOW)
        _letters(img, (LEFT + RIGHT) / 2, top + 130, r["nature"], fit(r["nature"], 60, 600, RIGHT - LEFT - 40), "mm", CREAM)

    # the other eight
    mid_gap = 10
    cell_w = (RIGHT - LEFT - mid_gap) / 2
    for n, r in enumerate(rows[T.TOP:]):
        x0 = LEFT + (n % 2) * (cell_w + mid_gap)
        y0 = GRID_Y + (n // 2) * (CELL_H + CELL_GAP)
        d.rounded_rectangle([x0, y0, x0 + cell_w, y0 + CELL_H], radius=26, fill=(14, 4, 30, 205), outline=(214, 160, 255, 120), width=2)
        cy = y0 + CELL_H / 2
        _medal(img, r["rashi"], x0 + 38, cy, 28)
        _letters(img, x0 + 76, cy, r["name"], fit(r["name"], 52, 600, cell_w - 76 - 140), "lm", IVORY)
        _letters(img, x0 + cell_w - 14, cy + 1, f"{r['score']}%", font(55, 700, 100), "rm", GOLD_TOP, GOLD_LOW)

    # the mantra, on a cool blue panel
    x0, y0, x1, y1 = PANEL
    panel = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(panel).rounded_rectangle(list(PANEL), radius=36, fill=255)
    blue = _ramp(y0, y1, (14, 74, 122), (6, 30, 66))
    blue.putalpha(panel.point(lambda v: v * 244 // 255))
    img.alpha_composite(blue)
    d.rounded_rectangle(list(PANEL), radius=36, outline=(150, 222, 255, 235), width=4)
    mid = (x0 + x1) / 2
    wide = x1 - x0 - 44
    _letters(img, mid, y0 + 41, T.MANTRA_HEAD, fit(T.MANTRA_HEAD, 48, 600, wide), "mm", (190, 236, 255))
    _letters(img, mid, y0 + 116, T.MANTRA[0], fit(T.MANTRA[0], 76, 700, wide), "mm", GOLD_TOP, GOLD_LOW)
    _letters(img, mid, y0 + 187, T.MANTRA[1], fit(T.MANTRA[1], 76, 700, wide), "mm", GOLD_TOP, GOLD_LOW)
    return img


class NatureScene:
    """the interface rashi_business_anim.render/thumbnail expects: seconds, sfx, frame_arr(t), frame(t)"""
    sfx: list = []

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.seconds = SECONDS
        size = (A.W, A.H)
        self.bg = np.asarray(_background().resize(size, Image.LANCZOS).convert("RGB")).copy()
        txt = np.asarray(text_layer().convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")).astype(np.float32)
        a = txt[..., 3:4] / 255.0
        self.prem = np.clip(txt[..., :3] * a, 0, 255).astype(np.uint8)
        self.keep = np.ascontiguousarray(np.repeat(np.clip(255.0 - txt[..., 3:4], 0, 255).astype(np.uint8), 3, axis=2))
        rays, _bits = _cracks()
        rnd = random.Random(5)
        self.glints = [(ray, rnd.random(), 1 + k % 2, rnd.uniform(9, 16)) for k, ray in enumerate(rays)]

    @staticmethod
    def _along(pts, u: float) -> tuple[float, float]:
        segs = [(a, b, math.dist(a, b)) for a, b in zip(pts, pts[1:])]
        left = u * sum(s[2] for s in segs)
        for a, b, n in segs:
            if left <= n:
                k = left / n
                return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
            left -= n
        return pts[-1]

    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.bg.copy()
        u = t / self.seconds
        glow = np.zeros_like(arr)
        for ray, phase, turns, r in self.glints:
            s = (u * turns + phase) % 1.0
            x, y = self._along(ray, s)
            strength = math.sin(math.pi * s)
            if strength > 0.05 and -30 < x < CW + 30 and -30 < y < CH + 30:
                A._stamp(glow, x * A.SC, y * A.SC, r * 2.2 * A.SC, (255, 214, 240), 0.55 * strength)       # noqa: SLF001
                A._stamp(glow, x * A.SC, y * A.SC, r * 0.6 * A.SC, (255, 250, 240), 0.95 * strength)       # noqa: SLF001
        pulse = 0.20 + 0.10 * math.sin(2 * math.pi * 3 * u)
        A._stamp(glow, CRACK_AT[0] * A.SC, CRACK_AT[1] * A.SC, 210 * A.SC, (150, 40, 100), pulse)          # noqa: SLF001
        arr = cv2.add(arr, glow)
        return cv2.add(cv2.multiply(arr, self.keep, scale=1 / 255.0), self.prem)

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))


def render(out: Path, **kw) -> Path:
    with A._at_width(1080):                                  # noqa: SLF001  (full Shorts size keeps the small Telugu letters sharp)
        return A.render(0, out, cls=NatureScene, **kw)


def thumbnail(out: Path, width: int = 1080) -> Path:
    return A.thumbnail(0, out, width=width, cls=NatureScene)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.thumb:
        print(thumbnail(a.thumb))
    if a.out:
        print(render(a.out))


if __name__ == "__main__":
    main()
