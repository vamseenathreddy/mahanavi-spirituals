"""The calm 2027 table card: a moonlit night, soft pink lotus petals drifting slowly, diyas on the water, twelve rashi rows with their good and careful
months, and a good word at the end (owner 23 Dec 2026: "visually soothing and add a good word"). The text is complete and still from the first frame so it can
be paused and read; every moving thing repeats exactly once per loop, so the Short replays without a seam. Mahanavi music only.

    python -m mahanavi.video.rashi_2027_table --out out/table.mp4 --thumb out/table.jpg
"""
from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mahanavi.content import rashi_2027_table as T
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_anim as A
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_year_short import CH, CW

SECONDS = 14.0
IVORY = (255, 247, 228)
GOLD = (255, 214, 128)
MINT = (160, 236, 200)
APRICOT = (255, 196, 160)
SOFTBLUE = (182, 212, 230)

ROW_Y, ROW_H = 414, 77                       # first row and row pitch (card units, 1080 x 1920)
NAME_X = 66
GOOD_MID, CARE_MID = 450, 781                # column centres; the right column ends before the Shorts buttons
COL_W = 318
WORD_BOX = (80, 1346, 1000, 1536)
DIYAS = ((236, 1806, 1.0), (548, 1852, 1.18), (846, 1800, 0.92))
LANES = ((70, 0.00, 34), (318, 0.55, 26), (604, 0.21, 22), (866, 0.78, 30), (1018, 0.40, 36))    # x, start offset, petal width
PER_LANE = 3


# ---------------------------------------------------------------- still background
def _background() -> Image.Image:
    ys = np.linspace(0.0, 1.0, CH, dtype=np.float32)
    stops = [0.0, 0.30, 0.62, 0.86, 1.0]
    cols = [(10, 24, 54), (15, 50, 80), (14, 66, 82), (10, 48, 66), (5, 24, 40)]
    grad = np.stack([np.interp(ys, stops, [c[i] for c in cols]) for i in range(3)], axis=1).astype(np.float32)
    g = np.repeat(grad[:, None, :], CW, axis=1)
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)

    def glow(cx, cy, rx, ry, color, k):
        d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        return (np.clip(1 - d, 0, 1) ** 2 * k)[..., None] * np.asarray(color, np.float32)

    g += glow(CW * 0.5, 140, 820, 420, (84, 120, 150), 0.55)                # moonlight behind the heading
    g += glow(108, 96, 260, 260, (150, 150, 130), 0.55)                     # halo of the moon
    g += glow(CW * 0.92, 1120, 640, 700, (40, 116, 120), 0.35)
    g += glow(CW * 0.05, 1560, 620, 520, (120, 74, 120), 0.30)              # a little lotus violet low down
    img = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")

    # crescent moon
    m = Image.new("L", (CW, CH), 0)
    md = ImageDraw.Draw(m)
    md.ellipse([70, 58, 146, 134], fill=255)
    md.ellipse([92, 46, 168, 122], fill=0)
    img.paste(Image.new("RGBA", (CW, CH), (255, 244, 210, 255)), (0, 0), m.filter(ImageFilter.GaussianBlur(1.2)))

    # far hills and the water
    lay = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for base_y, amp, phase, col in ((1712, 34, 0.6, (9, 44, 60, 200)), (1742, 24, 2.7, (6, 34, 50, 235))):
        pts = [(x, base_y - amp * math.sin(x / 190.0 + phase) - amp * 0.45 * math.sin(x / 73.0 + phase * 2.0)) for x in range(0, CW + 8, 8)]
        d.polygon(pts + [(CW, CH), (0, CH)], fill=col)
    rnd = random.Random(7)
    for _ in range(120):
        y = rnd.uniform(1752, CH - 30)
        x = rnd.uniform(20, CW - 20)
        w = rnd.uniform(30, 130) * (0.6 + (y - 1750) / 260)
        d.line([(x - w / 2, y), (x + w / 2, y)], fill=(170, 220, 225, rnd.randint(16, 46)), width=2)
    img.alpha_composite(lay)

    # light on the water under each diya (blurred on its own layer so it blends with the water)
    light = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(light)
    for x, y, s in DIYAS:
        w, h = 62 * s, 30 * s
        ld.ellipse([x - w * 1.7, y + h * 0.6, x + w * 1.7, y + h * 1.6], fill=(255, 176, 90, 92))
    img.alpha_composite(light.filter(ImageFilter.GaussianBlur(7)))

    # diya bowls (their flames are drawn frame by frame)
    d = ImageDraw.Draw(img, "RGBA")
    for x, y, s in DIYAS:
        w, h = 62 * s, 30 * s
        d.chord([x - w, y - h, x + w, y + h], 0, 180, fill=(168, 90, 46, 255))
        d.chord([x - w * 0.8, y - h * 0.62, x + w * 0.8, y + h * 0.78], 0, 180, fill=(196, 112, 56, 255))
        d.ellipse([x - w, y - h * 0.22, x + w, y + h * 0.22], fill=(92, 46, 26, 255), outline=(255, 204, 120, 255), width=3)

    # soft white-gold round border
    edge = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    ImageDraw.Draw(edge).rounded_rectangle([18, 18, CW - 19, CH - 19], radius=54, outline=(255, 244, 214, 215), width=7)
    img.alpha_composite(edge.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(img, "RGBA").rounded_rectangle([20, 20, CW - 21, CH - 21], radius=52, outline=(255, 246, 222, 190), width=3)
    return img


# ---------------------------------------------------------------- text
class _Ink:
    """collects strings so their soft shadow is blurred once, then draws them with a thin dark edge"""

    def __init__(self):
        self.items: list[tuple] = []

    def add(self, xy, text, font, fill) -> None:
        self.items.append((xy, text, font, fill))

    def centre(self, d: ImageDraw.ImageDraw, cx: float, y: float, text: str, size: int, fill, weight: str = "Black", width: float = CW - 80) -> None:
        f = _fit(d, text, size, weight, width)
        self.add((cx - d.textlength(text, font=f) / 2, y), text, f, fill)

    def paint(self, base: Image.Image) -> None:
        sh = Image.new("L", base.size, 0)
        sd = ImageDraw.Draw(sh)
        for (x, y), text, f, _fill in self.items:
            sd.text((x + 2, y + 4), text, font=f, fill=180, stroke_width=2, stroke_fill=180)
        black = Image.new("RGBA", base.size, (2, 10, 22, 0))
        black.putalpha(sh.filter(ImageFilter.GaussianBlur(3.6)))
        base.alpha_composite(black)
        d = ImageDraw.Draw(base)
        for (x, y), text, f, fill in self.items:
            d.text((x, y), text, font=f, fill=tuple(fill) + (255,), stroke_width=1, stroke_fill=(6, 22, 38, 255))


def _fit(d: ImageDraw.ImageDraw, text: str, size: int, weight: str, width: float):
    while size > 22 and d.textlength(text, font=tf(size, weight)) > width:
        size -= 1
    return tf(size, weight)


def month_size(d: ImageDraw.ImageDraw, rows: list[dict]) -> int:
    """the largest size at which every month cell fits its column, so all cells look the same"""
    texts = [T.month_text(r[k]) for r in rows for k in ("good", "care")]
    size = 44
    while size > 30 and max(d.textlength(t, font=tf(size, "Bold")) for t in texts) > COL_W:
        size -= 1
    return size


def _petal_mark(d: ImageDraw.ImageDraw, x: float, y: float, s: float, fill) -> None:
    """a tiny three-petal flower used beside the good-word heading (no emoji fonts in the renderer)"""
    for ang in (-48, 0, 48):
        a = math.radians(ang)
        tip = (x + math.sin(a) * s * 1.5, y - math.cos(a) * s * 1.5)
        side = (math.cos(a) * s * 0.52, math.sin(a) * s * 0.52)
        mid = (x + math.sin(a) * s * 0.75, y - math.cos(a) * s * 0.75)
        d.polygon([(x, y), (mid[0] - side[0], mid[1] - side[1]), tip, (mid[0] + side[0], mid[1] + side[1])], fill=fill)


def text_layer() -> Image.Image:
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    probe = ImageDraw.Draw(Image.new("L", (8, 8)))
    ink = _Ink()
    rows = T.table()

    # panels first
    d.rounded_rectangle([104, 246, CW - 104, 316], radius=35, fill=(255, 214, 128, 30), outline=(255, 214, 128, 150), width=2)
    d.rounded_rectangle([44, 332, CW - 44, 402], radius=20, fill=(2, 16, 32, 120))
    for i in range(12):
        y = ROW_Y + i * ROW_H
        d.rounded_rectangle([44, y, CW - 44, y + ROW_H - 8], radius=20, fill=(255, 250, 236, 30 if i % 2 == 0 else 15))
        d.rounded_rectangle([44, y + 14, 51, y + ROW_H - 22], radius=3, fill=GOLD + (210,))
    d.rounded_rectangle(list(WORD_BOX), radius=34, fill=(255, 212, 138, 34), outline=(255, 220, 150, 190), width=3)

    ink.centre(probe, CW / 2, 56, T.HEAD_SMALL, 54, GOLD)
    ink.centre(probe, CW / 2, 134, T.HEAD, 80, IVORY, width=CW - 76)
    ink.centre(probe, CW / 2, 257, T.lead_line(), 36, GOLD, "Bold", width=CW - 250)

    f = tf(38, "Black")
    ink.add((NAME_X, 340), T.COL_RASHI, f, SOFTBLUE)
    ink.centre(probe, GOOD_MID, 340, T.COL_GOOD, 40, MINT, width=COL_W)
    ink.centre(probe, CARE_MID, 340, T.COL_CARE, 40, APRICOT, width=COL_W)

    cell = month_size(probe, rows)
    for i, r in enumerate(rows):
        y = ROW_Y + i * ROW_H
        ink.add((NAME_X + 6, y + 3), r["name"], _fit(probe, r["name"], 48, "Black", 212), IVORY)
        ink.centre(probe, GOOD_MID, y + 8, T.month_text(r["good"]), cell, MINT, "Bold", COL_W)
        ink.centre(probe, CARE_MID, y + 8, T.month_text(r["care"]), cell, APRICOT, "Bold", COL_W)

    x0, y0, x1, _y1 = WORD_BOX
    cx = (x0 + x1) / 2
    ink.centre(probe, cx, y0 + 10, T.WORD_HEAD, 36, GOLD)
    half = probe.textlength(T.WORD_HEAD, font=tf(36, "Black")) / 2
    for sx in (cx - half - 36, cx + half + 36):
        _petal_mark(d, sx, y0 + 50, 13, (255, 168, 190, 235))
    ink.centre(probe, cx, y0 + 60, T.WORD[0], 46, IVORY, width=x1 - x0 - 60)
    ink.centre(probe, cx, y0 + 120, T.WORD[1], 46, IVORY, width=x1 - x0 - 60)

    l1, l2 = lines_for("rashi_business")
    ink.centre(probe, CW / 2, 1550, l1, 40, IVORY, width=CW - 200)
    ink.centre(probe, CW / 2, 1606, l2, 40, GOLD, width=CW - 200)
    ink.centre(probe, CW / 2, 1672, T.NOTE, 27, SOFTBLUE, "Medium", width=CW - 140)
    ink.paint(img)
    return img


# ---------------------------------------------------------------- moving things
def _petal_sprite(width: int) -> np.ndarray:
    """one lotus petal (RGBA, pointed tip up), drawn large and scaled down so its edge is soft"""
    s = 4
    w, h = width * s, int(width * 1.55) * s
    pad = 6 * s
    steps = 60
    right = [(pad + w / 2 + (w / 2) * math.sin(math.pi * u) ** 0.85 * (0.55 + 0.45 * u), pad + h * u) for u in (i / steps for i in range(steps + 1))]
    left = [(2 * (pad + w / 2) - x, y) for x, y in reversed(right)]
    mask = Image.new("L", (w + 2 * pad, h + 2 * pad), 0)
    ImageDraw.Draw(mask).polygon(right + left, fill=255)
    v = np.clip((np.arange(mask.height) - pad) / h, 0, 1)[:, None]
    tip, base = np.array((236, 122, 164), np.float32), np.array((255, 228, 232), np.float32)
    rgb = np.broadcast_to((tip * (1 - v) + base * v)[:, None, :], (mask.height, mask.width, 3)).astype(np.uint8)
    pet = Image.fromarray(np.ascontiguousarray(rgb)).convert("RGBA")
    ImageDraw.Draw(pet, "RGBA").line([(pad + w / 2, pad + h * 0.16), (pad + w / 2, pad + h * 0.9)], fill=(255, 240, 242, 150), width=s)
    pet.putalpha(mask.filter(ImageFilter.GaussianBlur(s * 0.7)))
    return np.asarray(pet.resize((mask.width // s, mask.height // s), Image.LANCZOS)).copy()


def _paste(arr: np.ndarray, sprite: np.ndarray, cx: float, cy: float, angle: float, scale: float, opacity: float) -> None:
    h, w = sprite.shape[:2]
    side = int(math.hypot(w, h) * scale) + 4
    m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, scale)
    m[0, 2] += side / 2 - w / 2 + (cx - side / 2) % 1.0
    m[1, 2] += side / 2 - h / 2 + (cy - side / 2) % 1.0
    patch = cv2.warpAffine(sprite, m, (side, side), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    x0, y0 = int(math.floor(cx - side / 2)), int(math.floor(cy - side / 2))
    ax0, ay0 = max(0, x0), max(0, y0)
    ax1, ay1 = min(arr.shape[1], x0 + side), min(arr.shape[0], y0 + side)
    if ax1 <= ax0 or ay1 <= ay0:
        return
    part = patch[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0].astype(np.float32)
    a = part[..., 3:4] / 255.0 * opacity
    roi = arr[ay0:ay1, ax0:ax1].astype(np.float32)
    arr[ay0:ay1, ax0:ax1] = np.clip(roi * (1 - a) + part[..., :3] * a, 0, 255).astype(np.uint8)


class TableScene:
    """the interface rashi_business_anim.render/thumbnail expects: seconds, sfx, frame_arr(t), frame(t)"""
    sfx: list = []

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.seconds = SECONDS
        size = (A.W, A.H)
        self.bg = np.asarray(_background().resize(size, Image.LANCZOS).convert("RGB")).copy()
        txt = np.asarray(text_layer().convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")).astype(np.float32)      # premultiplied resize: no fringes
        a = txt[..., 3:4] / 255.0
        self.prem = np.clip(txt[..., :3] * a, 0, 255).astype(np.uint8)
        self.keep = np.ascontiguousarray(np.repeat(np.clip(255.0 - txt[..., 3:4], 0, 255).astype(np.uint8), 3, axis=2))
        self.petals = {w: _petal_sprite(max(8, round(w * A.SC))) for _x, _o, w in LANES}
        rnd = random.Random(23)
        self.stars = [(rnd.uniform(20, CW - 20), rnd.uniform(30, 1660), rnd.randint(2, 6), rnd.uniform(0, 6.28), rnd.uniform(2.0, 3.6)) for _ in range(46)]

    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.bg.copy()
        u_t = t / self.seconds
        w = 2 * math.pi * u_t
        for lane, (lx, off, pw) in enumerate(LANES):                       # petals move one third of their path per loop, so the loop has no seam
            for i in range(PER_LANE):
                u = ((i + u_t) / PER_LANE + off) % 1.0
                y = -130 + u * (CH + 260)
                x = lx + 40 * math.sin(2 * math.pi * (2 * u) + lane * 1.9)
                angle = 360 * u + 40 * math.sin(2 * math.pi * 3 * u + lane) + lane * 71
                _paste(arr, self.petals[pw], x * A.SC, y * A.SC, angle, 1.0, 0.72)
        glow = np.zeros_like(arr)
        for x, y, n, ph, r in self.stars:
            a = max(0.0, math.sin(n * w + ph)) ** 3
            if a > 0.04:
                A._stamp(glow, x * A.SC, y * A.SC, r * A.SC * 1.5, (255, 244, 214), 0.8 * a)          # noqa: SLF001
        for k, (x, y, s) in enumerate(DIYAS):
            flick = 1.0 + 0.10 * math.sin(9 * w + k * 2.1) + 0.06 * math.sin(23 * w + k)
            fx, fy = x * A.SC, (y - 10 * s) * A.SC
            A._stamp(glow, fx, fy - 26 * s * A.SC, 62 * s * A.SC * flick, (255, 168, 72), 0.42 * flick)    # noqa: SLF001
        arr = cv2.add(arr, glow)
        for k, (x, y, s) in enumerate(DIYAS):
            flick = 1.0 + 0.10 * math.sin(9 * w + k * 2.1) + 0.06 * math.sin(23 * w + k)
            lean = 2.2 * math.sin(3 * w + k * 1.3)
            fx, fy = x * A.SC, (y - 8 * s) * A.SC
            for hw, hh, col in ((12.0, 34.0, (255, 150, 40)), (7.5, 23.0, (255, 214, 90)), (3.6, 12.0, (255, 250, 220))):
                _flame(arr, fx, fy, hw * s * A.SC, hh * s * A.SC * flick, lean * s * A.SC, col)
        return cv2.add(cv2.multiply(arr, self.keep, scale=1 / 255.0), self.prem)

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))


def _flame(arr: np.ndarray, x: float, y: float, half_w: float, height: float, lean: float, colour) -> None:
    pts = []
    for i in range(25):
        u = i / 24.0                                                      # 0 at the wick end, 1 at the tip
        pts.append((x + half_w * math.sin(math.pi * u) ** 0.8 * (1 - 0.35 * u) + lean * u * u, y - height * u))
    for i in range(24, -1, -1):
        u = i / 24.0
        pts.append((x - half_w * math.sin(math.pi * u) ** 0.8 * (1 - 0.35 * u) + lean * u * u, y - height * u))
    cv2.fillPoly(arr, [np.round(np.array(pts) * 16).astype(np.int32)], colour, lineType=cv2.LINE_AA, shift=4)


def render(out: Path, **kw) -> Path:
    return A.render(0, out, cls=TableScene, **kw)


def thumbnail(out: Path, width: int = 1080) -> Path:
    return A.thumbnail(0, out, width=width, cls=TableScene)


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
