"""2027 love life Short (Telugu) for ONE rashi. SAMPLE for the owner's review: nothing here posts or schedules anything.

Same engine and look as the 2027 business Short: the rashi's sign made of stars breaks up, the 12 months fly in as stars (weakest first, best last),
once a star is placed it stays, Mahanavi music only, no fade-out. Differences: the content (content/rashi_love.py), the card text, and Venus, the planet
of love, turning slowly behind the text for every rashi.

    python -m mahanavi.video.rashi_love_anim --rashi 0 --out out/love0.mp4 --thumb out/love0.jpg"""
from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.content import rashi_love as rl
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_planet as bp
from mahanavi.video import planet_bg as pb
from mahanavi.video import rashi_business_short as base
from mahanavi.video.lakshmi_name_short import GOLD, WHITE
from mahanavi.video.rashi_month_short import ZOD, emoji, tf
from mahanavi.video.rashi_year_short import CH, CW

SOFT = (255, 235, 170)
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


def card(rashi: int, rows: bool = True, theme: str = "love") -> Image.Image:
    c = rl.build(rashi)
    img = one.background(theme)
    d = ImageDraw.Draw(img, "RGBA")
    z = emoji(ZOD[rashi], 80)
    t1 = f"{c['disp']} రాశి వారి ప్రేమ జీవితం"
    f1 = tf(62, "Black")
    w1 = d.textlength(t1, font=f1) + (z.width + 18 if z else 0)
    x = int((CW - w1) / 2)
    if z:
        img.paste(z, (x, 62), z)
        x += z.width + 18
    d.text((x, 60), t1, font=f1, fill=GOLD)
    t2 = "2027 లో ఎలా ఉంటుంది?"
    d.text(((CW - d.textlength(t2, font=f1)) / 2, 148), t2, font=f1, fill=WHITE)
    d.text((60, 226), "ఈ ఏడాది ముఖ్యాంశాలు", font=tf(36, "Black"), fill=GOLD)
    fl = tf(34, "Bold")
    tl = f"ప్రేమ కారకుడు: {c['love_lord']}"
    d.text((CW - 60 - d.textlength(tl, font=fl), 228), tl, font=fl, fill=SOFT)
    for k, t in enumerate(c["facts"]):
        d.text((84, 276 + k * 42), "•  " + t, font=base._fit(d, "•  " + t, 31, "Bold", CW - 140), fill=WHITE)
    d.text((60, one.Y0 - 50), "నెలవారీ ప్రేమ ఫలితం", font=tf(36, "Black"), fill=GOLD)
    for i in range(12 if rows else 0):
        one.draw_row(d, c, i)
    y = one.Y0 + 12 * one.ROWH + 14
    d.text((60, y), "ప్రేమలో జాగ్రత్తలు", font=tf(36, "Black"), fill=one.AMBER)
    for t in c["tips"]:
        y += 44
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 29, "Medium", CW - 140), fill=WHITE)
    y += 50
    d.text((60, y), "బంధం బలపడటానికి", font=tf(36, "Black"), fill=one.AMBER)
    for t in c["remedy"]:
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
    d.text(((CW - d.textlength(DISCLAIMER, font=fd)) / 2, 1572), DISCLAIMER, font=fd, fill=one.THEMES[theme]["note"])
    return img.resize((one.W, one.H), Image.LANCZOS)


def venus_marks(tex: np.ndarray) -> np.ndarray:
    """dark storms and bright cream patches on the Venus texture, so the turning of the planet can be seen (the plain cloud streaks run along the
    direction of the turn and hide it)"""
    xx, yy, _ = pb._grid()
    tex = tex.copy()
    dark, cream = (104, 56, 44), (255, 252, 240)
    for lat, u, rx, ry, col, amp in ((22, 0.05, 70, 24, dark, 0.95), (-20, 0.30, 78, 26, dark, 0.92), (28, 0.52, 60, 20, cream, 0.95),
                                     (-26, 0.74, 70, 22, dark, 0.92), (4, 0.90, 52, 17, cream, 0.95), (-6, 0.18, 46, 15, cream, 0.90),
                                     (10, 0.63, 62, 21, dark, 0.90), (-34, 0.45, 56, 18, cream, 0.90)):
        pb._oval(tex, xx, yy, lat, u, rx, ry, col, amp)
    return tex


class LoveScene(bp.PlanetScene):
    KIND = "venus"
    LOOK_EXTRA = dict(spin_deg_per_s=22.0, tex_post=venus_marks)        # owner 2026-12-18: "rotate planet is not noticeable"
    SIGN_K = 2.0                    # the rashi's sign drawn faintly in the sky, times its size on the business cards

    def __init__(self, rashi: int, theme: str = "love", reverse: bool = False):
        super().__init__(rashi, theme, reverse)

    BEAT = 0.9               # seconds per heartbeat

    def __init__(self, rashi: int, theme: str = "love", reverse: bool = False):
        self.rashi_no = rashi
        super().__init__(rashi, theme, reverse)

    def _events(self, rnd) -> None:
        super()._events(rnd)
        self.rings = self.rings[1:]         # no ring at the symbol: there is no star symbol any more

    def _home(self, st, t: float) -> float:
        return 0.0                          # no glow behind a formed symbol

    def _lines(self, D, t: float) -> None:
        return                              # no lines between symbol stars

    def _state(self, st, t: float):
        """owner 2026-12-18: the stars do not fly in from a symbol; each appears in its own place in its month's row, spins there and settles"""
        t0, fly, p1, ph = st["t0"], st["fly"], st["p1"], st["ph"]
        if t < t0:
            return p1[0], p1[1], 0.0, 0.0, 0.0, "hidden"
        p = (t - t0) / fly
        if p >= 1.0:
            return super()._state(st, t)
        spin0 = ph + self.wr * t0
        rot_end = math.ceil((spin0 + 7.5) / A.STEP) * A.STEP
        e = A._ease(p)
        size = 21 * min(1.0, p * 2.2) * (1 + 0.45 * math.sin(math.pi * p))
        return p1[0], p1[1], size, 1.0, spin0 + (rot_end - spin0) * (1 - (1 - e) ** 3), "spin"

    def _sign(self, arr: np.ndarray, t: float) -> None:
        """the rashi's own sign, a faint twinkling constellation in the sky behind the text"""
        if not hasattr(self, "_sg"):
            pts = A._glyph(46, random.Random(3), A.GX, A.GBOX_Y, A.GSX, A.GSY, self.rashi_no)
            k = self.SIGN_K
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            self._sg = [(540 + (x - mx) * k, 800 + (y - my) * k, sid) for x, y, sid in pts]
        w = 2 * math.pi / self.seconds
        G, D = np.zeros_like(arr), np.zeros_like(arr)
        pink = (255, 205, 225)
        for (x, y, sid), (x2, y2, sid2) in zip(self._sg, self._sg[1:]):
            if sid == sid2:
                A._line(D, (x * A.SC, y * A.SC), (x2 * A.SC, y2 * A.SC), pink, 0.42, 2)
        for i, (x, y, _sid) in enumerate(self._sg):
            A._stamp(G, x * A.SC, y * A.SC, 9.0 * A.SC / 0.667, pink, 0.70 + 0.28 * math.sin(2 * w * t + i * 1.7))
        lay = cv2.add(G, D).astype(np.float32) * (1.0 - self.ta[..., None]) * self._pm[..., None]       # not over the text, not over the planet
        arr[...] = np.clip(arr + lay, 0, 255).astype(np.uint8)

    def _content(self, rashi: int) -> dict:
        return rl.build(rashi)

    def _order(self, months: list, best: int) -> list[int]:
        """owner 2026-12-18: the stars go to the months in a line from January; the best month still comes last, with the finale"""
        return [i for i in range(12) if i != best] + [best]

    @staticmethod
    def _beat(t: float, period: float) -> float:
        """lub-dub: a strong beat, a short pause, a softer beat, then rest (0 to 1)"""
        ph = t % period
        return math.exp(-(ph / 0.07) ** 2) + 0.6 * math.exp(-((ph - 0.24) / 0.07) ** 2)

    def _hearts(self, arr: np.ndarray, t: float) -> None:
        """the soft hearts between the background and the text, swelling and brightening with the heartbeat; none over the planet"""
        if not hasattr(self, "_hs"):
            self._hs = one.heart_specs()
            tt = np.linspace(0, 2 * np.pi, 60)
            self._hx, self._hy = 16 * np.sin(tt) ** 3, -(13 * np.cos(tt) - 5 * np.cos(2 * tt) - 2 * np.cos(3 * tt) - np.cos(4 * tt))
            x0, y0, x1, y1 = self.planet.box
            self._pm = np.ones((A.H, A.W), np.float32)
            self._pm[y0:y1, x0:x1] = 1.0 - np.clip(self.planet.render(0.0)[..., 3] * 4.0, 0, 1)
        pink = np.array((255, 150, 190), np.float32)
        for cx, cy, k, a, dl in self._hs:
            b = self._beat(t - dl, self.BEAT)
            sc = k * (1.0 + 0.18 * b) * A.SC                       # the heart swells with the beat
            r = 17 * sc
            x, y = cx * A.SC, cy * A.SC
            xa, xb, ya, yb = int(max(x - r - 8, 0)), int(min(x + r + 8, A.W)), int(max(y - r - 8, 0)), int(min(y + r + 8, A.H))
            if xb <= xa or yb <= ya:
                continue
            m = np.zeros((yb - ya, xb - xa), np.uint8)
            pts = np.stack([x - xa + self._hx * sc, y - ya + self._hy * sc], 1)
            cv2.fillPoly(m, [np.round(pts * 8).astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=3)
            m = cv2.GaussianBlur(m, (0, 0), 2.2 * A.SC / 0.667).astype(np.float32) / 255.0
            al = (m * min(a * (1.0 + 0.7 * b), 0.6) * self._pm[ya:yb, xa:xb] * (1.0 - self.ta[ya:yb, xa:xb]))[..., None]
            roi = arr[ya:yb, xa:xb].astype(np.float32)
            arr[ya:yb, xa:xb] = np.clip(roi * (1 - al) + pink * al, 0, 255).astype(np.uint8)

    def _backdrop(self, arr: np.ndarray, t: float) -> None:
        self._hearts(arr, t)
        self._sign(arr, t)
        super()._backdrop(arr, t)

    def _base_card(self, rashi: int, theme: str):
        return card(rashi, rows=False, theme=theme)

    def _draw_row(self, d, i: int) -> None:
        one.draw_row(d, self.c, i, stars=False)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    ap.add_argument("--out", type=Path, default=Path("out/rashi_love.mp4"))
    ap.add_argument("--thumb", type=Path, default=None)
    ap.add_argument("--frame", type=float, default=None)
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.thumb:
        print(A.thumbnail(a.rashi, a.thumb, theme="love", cls=LoveScene))
        return
    print(A.render(a.rashi, a.out, still_t=a.frame, still=a.still, theme="love", cls=LoveScene))


if __name__ == "__main__":
    from mahanavi.video import rashi_love_anim as _canonical     # a single module copy, as in rashi_business_anim
    _canonical.main()
