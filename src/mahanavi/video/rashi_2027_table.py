"""The calm 2027 table card: a moonlit night, soft pink lotus petals drifting slowly, diyas on the water, twelve rashi rows with their good and careful
months, and a good word at the end (owner 23 Dec 2026: "visually soothing and add a good word"). The text is complete and still from the first frame so it can
be paused and read; every moving thing repeats exactly once per loop, so the Short replays without a seam. Mahanavi music only.

    python -m mahanavi.video.rashi_2027_table --out out/table.mp4 --thumb out/table.jpg
"""
from __future__ import annotations

import argparse
import functools
import math
import random
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from mahanavi.config import PROJECT_ROOT
from channels.engine.reels import ASK
from mahanavi.content import rashi_2027_table as T
from mahanavi.video import rashi_business_anim as A
from mahanavi.video.rashi_year_short import CH, CW

SECONDS = 14.0
IVORY = (255, 247, 228)
GOLD = (255, 214, 128)
MINT = (160, 236, 200)
APRICOT = (255, 196, 160)
SOFTBLUE = (182, 212, 230)

ROW_Y, ROW_H = 328, 89                       # first row and row pitch (card units, 1080 x 1920)
NAME_X, RIGHT = 58, 940                      # text stays between these: the Shorts buttons sit to the right of RIGHT
WIDTH_AXIS = 87                              # slightly narrow Noto Sans Telugu, so the letters can be taller
WORD_BOX = (60, 1402, 1020, 1568)
CTA_Y = 1586                                 # the last line; the Shorts title bar begins below about 1640
SHORT_MONTH = {"ఫిబ్రవరి": "ఫిబ్ర", "సెప్టెంబర్": "సెప్టెం", "అక్టోబర్": "అక్టో", "నవంబర్": "నవం", "డిసెంబర్": "డిసెం"}    # calendar short forms, so the rows can be big
CTA = "సబ్\u200cస్క్రైబ్ చేసి బెల్ ఐకాన్ నొక్కండి"
DIYAS = ((236, 1806, 1.0), (548, 1852, 1.18), (846, 1800, 0.92))
LANES = ((70, 0.00, 34), (318, 0.55, 26), (604, 0.21, 22), (866, 0.78, 30), (1018, 0.40, 36))    # x, start offset, petal width
PER_LANE = 3


@dataclass(frozen=True)
class Layout:
    """where the words sit, in card units (1080 x 1920)"""
    head_small: tuple              # centre y, size
    head: tuple                    # centre y, size, widest
    bar: tuple                     # top and bottom of the column titles
    col_size: tuple                # size of the three column titles: rashi, good, careful
    row_y: int
    row_h: int
    month_cap: int                 # the largest month size allowed
    word_box: tuple
    word_size: int
    word_lines: tuple              # the two lines, measured from the middle of the box
    cta_y: int                     # the last line: top of it
    cta: str                       # subscribe (YouTube) or like, share, comment, follow (Instagram, Facebook)
    cta_size: int
    cta_width: int


SHORTS = Layout((74, 70), (176, 100, CW - 70), (242, 320), (52, 56, 56), ROW_Y, ROW_H, 72, WORD_BOX, 56, (-37, 39),
                CTA_Y, CTA, 50, CW - 210)
# Instagram and Facebook Reels: inside channels.engine.reels' clear area, with their own last line
REELS = Layout((322, 58), (404, 88, 950), (456, 516), (44, 46, 46), 522, 65, 48, (130, 1308, 950, 1420), 42, (-27, 27),
               1438, ASK, 44, 820)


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
    g += glow(88, 78, 240, 240, (150, 150, 130), 0.55)                       # halo of the moon
    g += glow(CW * 0.92, 1120, 640, 700, (40, 116, 120), 0.35)
    g += glow(CW * 0.05, 1560, 620, 520, (120, 74, 120), 0.30)              # a little lotus violet low down
    img = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")

    # crescent moon
    m = Image.new("L", (CW, CH), 0)
    md = ImageDraw.Draw(m)
    md.ellipse([54, 44, 120, 110], fill=255)
    md.ellipse([74, 34, 140, 100], fill=0)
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

    def add(self, xy, text, face, fill, anchor: str = "la") -> None:
        self.items.append((xy, text, face, fill, anchor))

    def centre(self, cx: float, y: float, text: str, size: int, fill, weight: int = 900, width: float = CW - 70, anchor: str = "ma") -> None:
        self.add((cx, y), text, fit(text, size, weight, width), fill, anchor)

    def paint(self, base: Image.Image) -> None:
        sh = Image.new("L", base.size, 0)
        sd = ImageDraw.Draw(sh)
        for (x, y), text, f, _fill, anchor in self.items:
            sd.text((x + 2, y + 4), text, font=f, fill=180, anchor=anchor, stroke_width=2, stroke_fill=180)
        black = Image.new("RGBA", base.size, (2, 10, 22, 0))
        black.putalpha(sh.filter(ImageFilter.GaussianBlur(3.6)))
        base.alpha_composite(black)
        d = ImageDraw.Draw(base)
        for (x, y), text, f, fill, anchor in self.items:
            d.text((x, y), text, font=f, fill=tuple(fill) + (255,), anchor=anchor, stroke_width=1, stroke_fill=(6, 22, 38, 255))


@functools.lru_cache(maxsize=256)
def font(size: int, weight: int = 900, width: int = WIDTH_AXIS) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(PROJECT_ROOT / "assets" / "fonts" / "NotoSansTelugu-Variable.ttf"), size)
    f.set_variation_by_axes([weight, width])
    return f


def text_width(text: str, size: int, weight: int = 900) -> float:
    return font(size, weight).getlength(text)


def fit(text: str, size: int, weight: int, width: float) -> ImageFont.FreeTypeFont:
    while size > 22 and text_width(text, size, weight) > width:
        size -= 1
    return font(size, weight)


def cell_text(months: list[str]) -> str:
    return ", ".join(SHORT_MONTH.get(m, m) for m in months)


def columns(rows: list[dict], cap: int = SHORTS.month_cap) -> dict:
    """the largest month size at which the name column and the two month columns fit between NAME_X and RIGHT, and where each column sits"""
    for size in range(cap, 30, -1):
        name = max(text_width(r["name"], size + 4) for r in rows)
        good = max(text_width(cell_text(r["good"]), size, 800) for r in rows)
        care = max(text_width(cell_text(r["care"]), size, 800) for r in rows)
        if NAME_X + name + 16 + good + 24 + care <= RIGHT:
            break
    spare = RIGHT - (NAME_X + name + 16 + good + 24 + care)
    return {"size": size, "good": NAME_X + name + 16 + spare / 2 + good / 2, "care": RIGHT - care / 2}


def _petal_mark(d: ImageDraw.ImageDraw, x: float, y: float, s: float, fill) -> None:
    """a tiny three-petal flower at each side of the good word (no emoji fonts in the renderer)"""
    for ang in (-48, 0, 48):
        a = math.radians(ang)
        tip = (x + math.sin(a) * s * 1.5, y - math.cos(a) * s * 1.5)
        side = (math.cos(a) * s * 0.52, math.sin(a) * s * 0.52)
        mid = (x + math.sin(a) * s * 0.75, y - math.cos(a) * s * 0.75)
        d.polygon([(x, y), (mid[0] - side[0], mid[1] - side[1]), tip, (mid[0] + side[0], mid[1] + side[1])], fill=fill)


def text_layer(lay: Layout = SHORTS) -> Image.Image:
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    ink = _Ink()
    rows = T.table()
    col = columns(rows, lay.month_cap)
    top, bottom = lay.bar
    bar_mid = (top + bottom) / 2

    # panels first
    d.rounded_rectangle([40, top, CW - 40, bottom], radius=24, fill=(2, 16, 32, 140))
    for i in range(12):
        y = lay.row_y + i * lay.row_h
        d.rounded_rectangle([40, y + 2, CW - 40, y + lay.row_h - 4], radius=22, fill=(255, 250, 236, 32 if i % 2 == 0 else 15))
        d.rounded_rectangle([40, y + 18, 47, y + lay.row_h - 20], radius=3, fill=GOLD + (215,))
    d.rounded_rectangle(list(lay.word_box), radius=36, fill=(255, 212, 138, 34), outline=(255, 220, 150, 190), width=3)

    ink.centre(CW / 2, lay.head_small[0], T.HEAD_SMALL, lay.head_small[1], GOLD, anchor="mm")
    ink.centre(CW / 2, lay.head[0], T.HEAD, lay.head[1], IVORY, width=lay.head[2], anchor="mm")

    ink.add((NAME_X, bar_mid), T.COL_RASHI, font(lay.col_size[0], 900), SOFTBLUE, "lm")
    ink.centre(col["good"], bar_mid, T.COL_GOOD, lay.col_size[1], MINT, width=330, anchor="mm")
    ink.centre(col["care"], bar_mid, T.COL_CARE, lay.col_size[2], APRICOT, width=2 * (RIGHT + 10 - col["care"]), anchor="mm")

    for i, r in enumerate(rows):
        mid = lay.row_y + i * lay.row_h + lay.row_h / 2 - 1
        ink.add((NAME_X, mid), r["name"], font(col["size"] + 4, 900), IVORY, "lm")
        ink.add((col["good"], mid), cell_text(r["good"]), font(col["size"], 800), MINT, "mm")
        ink.add((col["care"], mid), cell_text(r["care"]), font(col["size"], 800), APRICOT, "mm")

    x0, y0, x1, y1 = lay.word_box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for line, dy in zip(T.WORD, lay.word_lines):
        ink.centre(cx, cy + dy, line, lay.word_size, IVORY, width=x1 - x0 - 70, anchor="mm")
    for sx in (x0 + 74, x1 - 74):
        _petal_mark(d, sx, cy - 16, 17, (255, 168, 190, 235))

    ink.centre(CW / 2, lay.cta_y + 26, lay.cta, lay.cta_size, GOLD, width=lay.cta_width, anchor="mm")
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


def reels_words() -> Image.Image:
    """the words as laid out for Instagram and Facebook, for the check before posting"""
    return text_layer(REELS)


class TableScene:
    """the interface rashi_business_anim.render/thumbnail expects: seconds, sfx, frame_arr(t), frame(t)"""
    sfx: list = []
    layout = SHORTS

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.seconds = SECONDS
        size = (A.W, A.H)
        self.bg = np.asarray(_background().resize(size, Image.LANCZOS).convert("RGB")).copy()
        txt = np.asarray(text_layer(self.layout).convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")).astype(np.float32)      # premultiplied resize: no fringes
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


class ReelScene(TableScene):
    """the same card laid out for Instagram and Facebook"""
    layout = REELS


def render(out: Path, reels: bool = False, **kw) -> Path:
    return A.render(0, out, cls=ReelScene if reels else TableScene, **kw)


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
