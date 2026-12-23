"""The nakshatra card: a violet night sky with an arc of 27 stars, the nine stars of the page on screen lit in gold, big rows, diyas at the foot.

Three pages of nine instead of one crowded table, so the letters are large enough to read without pausing. All text stays left of the Shorts buttons and
above the title bar. Every moving thing repeats once per loop and the last page fades back into the first, so the Short replays without a seam.

    python -m mahanavi.video.nakshatra_table --out out/star.mp4 --thumb out/star.jpg
"""
from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mahanavi.content import nakshatra_table as T
from mahanavi.video import rashi_2027_table as R
from mahanavi.video import rashi_business_anim as A
from mahanavi.video.rashi_year_short import CH, CW

PAGE_S, FADE_S = 7.0, 0.5
PAGES = len(T.pages())
SECONDS = PAGE_S * PAGES
NAME_X, RIGHT = R.NAME_X, R.RIGHT
ROW_Y, ROW_H = 350, 130
ASK_Y, CTA_Y = 1556, 1614
DEITY_SIZE = 36
NAME_DY, DEITY_DY = 44, 105                    # middle of the star's name and of its deity, from the top of the row
LANES = ((96, 0.10, 30), (388, 0.62, 22), (700, 0.31, 24), (960, 0.84, 30))      # petals: x, start offset, width


def arc_star(i: int) -> tuple[float, float]:
    """where star i of 27 sits: a shallow arc between the heading and the column names"""
    u = i / 26.0
    return 74 + u * (CW - 148), 254 - 26 * math.sin(math.pi * u)


# ---------------------------------------------------------------- still layers
def _background() -> Image.Image:
    ys = np.linspace(0.0, 1.0, CH, dtype=np.float32)
    stops = [0.0, 0.26, 0.60, 0.86, 1.0]
    cols = [(20, 12, 52), (42, 24, 86), (30, 22, 82), (22, 16, 62), (10, 8, 34)]
    grad = np.stack([np.interp(ys, stops, [c[i] for c in cols]) for i in range(3)], axis=1).astype(np.float32)
    g = np.repeat(grad[:, None, :], CW, axis=1)
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)

    def glow(cx, cy, rx, ry, color, k, turn=0.0):
        c, s = math.cos(turn), math.sin(turn)
        dx, dy = (xx - cx) * c + (yy - cy) * s, -(xx - cx) * s + (yy - cy) * c
        d = np.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
        return (np.clip(1 - d, 0, 1) ** 2 * k)[..., None] * np.asarray(color, np.float32)

    g += glow(CW * 0.5, 190, 760, 360, (150, 96, 150), 0.50)                       # warm dawn of colour behind the heading
    g += glow(CW * 0.55, 960, 1100, 260, (88, 104, 178), 0.42, math.radians(-52))  # a soft band of the milky way
    g += glow(CW * 0.08, 1500, 620, 520, (138, 62, 116), 0.34)
    g += glow(CW * 0.50, CH + 40, 780, 380, (190, 116, 62), 0.46)                  # lamp light rising from the foot
    img = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(27)
    for _ in range(520):                                                          # far stars
        x, y, r = rnd.uniform(24, CW - 24), rnd.uniform(24, 1740), rnd.choice((1, 1, 1, 2))
        d.ellipse([x - r / 2, y - r / 2, x + r / 2 + 1, y + r / 2 + 1], fill=(226, 232, 255, rnd.randint(36, 120)))
    for x, y, s in R.DIYAS:                                                       # diya bowls (flames are drawn frame by frame)
        w, h = 62 * s, 30 * s
        d.chord([x - w, y - h, x + w, y + h], 0, 180, fill=(168, 90, 46, 255))
        d.chord([x - w * 0.8, y - h * 0.62, x + w * 0.8, y + h * 0.78], 0, 180, fill=(196, 112, 56, 255))
        d.ellipse([x - w, y - h * 0.22, x + w, y + h * 0.22], fill=(92, 46, 26, 255), outline=(255, 204, 120, 255), width=3)
    edge = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    ImageDraw.Draw(edge).rounded_rectangle([18, 18, CW - 19, CH - 19], radius=54, outline=(255, 222, 160, 220), width=7)
    img.alpha_composite(edge.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(img, "RGBA").rounded_rectangle([20, 20, CW - 21, CH - 21], radius=52, outline=(255, 230, 180, 190), width=3)
    return img


def columns() -> dict:
    """the largest size at which every star's name, strength and tip fit side by side between NAME_X and RIGHT, and where each column sits"""
    deity = max(R.text_width(r[1], DEITY_SIZE, 700) for r in T.ROWS)
    for size in range(64, 30, -1):
        name = max(deity, max(R.text_width(r[0], size + 4) for r in T.ROWS))
        good = max(R.text_width(r[2], size, 800) for r in T.ROWS)
        grow = max(R.text_width(r[3], size, 800) for r in T.ROWS)
        if NAME_X + name + 26 + good + 30 + grow <= RIGHT:
            break
    spare = RIGHT - (NAME_X + name + 26 + good + 30 + grow)
    return {"size": size, "good": NAME_X + name + 26 + spare / 2 + good / 2, "grow": RIGHT - grow / 2}


def frame_layer() -> Image.Image:
    """what never changes: heading, column names, row panels, the two lines at the foot, the arc of 27 quiet stars"""
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    ink, col = R._Ink(), columns()                                                # noqa: SLF001
    d.rounded_rectangle([40, 274, CW - 40, 342], radius=24, fill=(8, 4, 30, 150))
    for i in range(T.PER_PAGE):
        y = ROW_Y + i * ROW_H
        d.rounded_rectangle([40, y + 3, CW - 40, y + ROW_H - 4], radius=26, fill=(236, 228, 255, 34 if i % 2 == 0 else 18))
        d.rounded_rectangle([40, y + 26, 47, y + ROW_H - 28], radius=3, fill=R.GOLD + (220,))
    pts = [arc_star(i) for i in range(27)]
    d.line(pts, fill=(255, 226, 170, 60), width=2)
    for x, y in pts:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(214, 204, 255, 150))
    ink.centre(CW / 2, 70, T.HEAD_SMALL, 66, R.GOLD, anchor="mm")
    ink.centre(CW / 2, 166, T.HEAD, 98, R.IVORY, width=CW - 80, anchor="mm")
    ink.add((NAME_X, 308), T.COL_NAME, R.fit(T.COL_NAME, 42, 800, col["good"] - NAME_X - 110), R.SOFTBLUE, "lm")
    ink.centre(col["good"], 308, T.COL_STRENGTH, 52, R.MINT, width=260, anchor="mm")
    ink.centre(col["grow"], 308, T.COL_GROW, 52, R.APRICOT, width=260, anchor="mm")
    ink.centre(CW / 2, ASK_Y, T.ASK, 56, R.GOLD, width=CW - 190, anchor="mm")
    ink.centre(CW / 2, CTA_Y, T.CTA, 40, R.SOFTBLUE, width=CW - 250, anchor="mm")
    ink.paint(img)
    return img


def page_layer(page: int) -> Image.Image:
    """the nine rows of one page and its nine lit stars"""
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    ink, col = R._Ink(), columns()                                                # noqa: SLF001
    first = page * T.PER_PAGE
    lit = [arc_star(first + k) for k in range(T.PER_PAGE)]
    d.line(lit, fill=R.GOLD + (230,), width=4)
    for x, y in lit:
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=R.GOLD + (255,))
    for i, (name, deity, good, grow, _lord, _mantra) in enumerate(T.pages()[page]):
        top = ROW_Y + i * ROW_H
        ink.add((NAME_X + 4, top + NAME_DY), name, R.font(col["size"] + 4, 900), R.IVORY, "lm")
        ink.add((NAME_X + 4, top + DEITY_DY), deity, R.font(DEITY_SIZE, 700), R.SOFTBLUE, "lm")
        ink.add((col["good"], top + ROW_H / 2 - 1), good, R.font(col["size"], 800), R.MINT, "mm")
        ink.add((col["grow"], top + ROW_H / 2 - 1), grow, R.font(col["size"], 800), R.APRICOT, "mm")
    ink.paint(img)
    return img


# ---------------------------------------------------------------- the moving picture
def page_mix(t: float) -> tuple[int, int, float]:
    """(page leaving, page arriving, how far 0..1) at time t; each page starts fully shown and fades into the next at its end"""
    t = t % SECONDS
    page = min(int(t // PAGE_S), PAGES - 1)
    into = (t - page * PAGE_S - (PAGE_S - FADE_S)) / FADE_S
    return page, (page + 1) % PAGES, min(1.0, max(0.0, into))


class StarScene:
    """the interface rashi_business_anim.render expects: seconds, sfx, frame_arr(t), frame(t)"""
    sfx: list = []

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.seconds = SECONDS
        size = (A.W, A.H)
        self.bg = np.asarray(_background().resize(size, Image.LANCZOS).convert("RGB")).copy()
        self.still = self._premultiply(frame_layer(), size)
        self.page = [self._premultiply(page_layer(p), size) for p in range(PAGES)]
        self.petals = {w: R._petal_sprite(max(8, round(w * A.SC))) for _x, _o, w in LANES}      # noqa: SLF001
        rnd = random.Random(5)
        self.stars = [(rnd.uniform(24, CW - 24), rnd.uniform(30, 1720), rnd.randint(2, 6), rnd.uniform(0, 6.28), rnd.uniform(2.2, 4.0)) for _ in range(64)]

    @staticmethod
    def _premultiply(layer: Image.Image, size: tuple[int, int]) -> tuple[np.ndarray, np.ndarray]:
        """(colour times alpha, alpha) as floats, resized without fringes"""
        x = np.asarray(layer.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")).astype(np.float32)
        a = x[..., 3:4] / 255.0
        return x[..., :3] * a, a

    @staticmethod
    def _over(arr: np.ndarray, layer: tuple[np.ndarray, np.ndarray], opacity: float = 1.0) -> np.ndarray:
        prem, a = layer
        return arr * (1.0 - a * opacity) + prem * opacity

    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.bg.copy()
        u_t = (t % self.seconds) / self.seconds
        w = 2 * math.pi * u_t
        for lane, (lx, off, pw) in enumerate(LANES):                       # a petal crosses the card once per loop
            u = (u_t + off) % 1.0
            y = -130 + u * (CH + 260)
            x = lx + 40 * math.sin(2 * math.pi * 2 * u + lane * 1.9)
            angle = 360 * u + 40 * math.sin(2 * math.pi * 3 * u + lane) + lane * 71
            R._paste(arr, self.petals[pw], x * A.SC, y * A.SC, angle, 1.0, 0.6)                     # noqa: SLF001
        glow = np.zeros_like(arr)
        for x, y, n, ph, r in self.stars:
            a = max(0.0, math.sin(3 * n * w + ph)) ** 3
            if a > 0.04:
                A._stamp(glow, x * A.SC, y * A.SC, r * A.SC * 1.6, (255, 244, 224), 0.8 * a)          # noqa: SLF001
        leaving, arriving, f = page_mix(t)
        for page, strength in ((leaving, 1.0 - f), (arriving, f)):          # the lit nine breathe softly
            if strength > 0.02:
                for k in range(T.PER_PAGE):
                    x, y = arc_star(page * T.PER_PAGE + k)
                    breathe = 0.5 + 0.5 * math.sin(21 * w - k * 0.7)
                    A._stamp(glow, x * A.SC, y * A.SC, (20 + 10 * breathe) * A.SC, (255, 196, 96), (0.35 + 0.35 * breathe) * strength)      # noqa: SLF001
        for k, (x, y, s) in enumerate(R.DIYAS):
            flick = 1.0 + 0.10 * math.sin(27 * w + k * 2.1) + 0.06 * math.sin(67 * w + k)
            A._stamp(glow, x * A.SC, (y - 36 * s) * A.SC, 62 * s * A.SC * flick, (255, 168, 72), 0.42 * flick)    # noqa: SLF001
        arr = cv2.add(arr, glow)
        for k, (x, y, s) in enumerate(R.DIYAS):
            flick = 1.0 + 0.10 * math.sin(27 * w + k * 2.1) + 0.06 * math.sin(67 * w + k)
            lean = 2.2 * math.sin(9 * w + k * 1.3)
            for hw, hh, colour in ((12.0, 34.0, (255, 150, 40)), (7.5, 23.0, (255, 214, 90)), (3.6, 12.0, (255, 250, 220))):
                R._flame(arr, x * A.SC, (y - 8 * s) * A.SC, hw * s * A.SC, hh * s * A.SC * flick, lean * s * A.SC, colour)   # noqa: SLF001
        out = self._over(arr.astype(np.float32), self.still)
        if f < 0.5:                                                        # one page leaves before the next arrives, so letters never overlap
            out = self._over(out, self.page[leaving], 1.0 - 2.0 * f)
        else:
            out = self._over(out, self.page[arriving], 2.0 * f - 1.0)
        return np.clip(out + 0.5, 0, 255).astype(np.uint8)

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))


def render(out: Path, **kw) -> Path:
    return A.render(0, out, cls=StarScene, **kw)


def thumbnail(out: Path, width: int = 1080, t: float = 1.0) -> Path:
    """the first page, complete, as a 1080x1920 cover"""
    with A._at_width(width):                                                       # noqa: SLF001
        img = StarScene().frame(t).convert("RGB")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=93, subsampling=0, optimize=True)
    return out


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
