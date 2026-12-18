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
from mahanavi.video.rashi_year_short import CH, CW, _star

SOFT = (255, 235, 170)
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


def draw_row(d, c: dict, i: int, stars: bool = True) -> None:
    """a month row with bigger text than the business card (owner 2026-12-18: "current looking is so small"); the row grid is the same"""
    m = c["months"][i]
    yy = one.Y0 + i * one.ROWH
    if i % 2 == 0:
        d.rounded_rectangle([40, yy - 3, CW - 40, yy + one.ROWH - 8], radius=14, fill=(255, 255, 255, 14))
    d.text((56, yy - 1), m["month_te"], font=tf(40, "Black"), fill=WHITE)
    if stars:
        for s in range(5):
            _star(d, 300 + s * 46, yy + 25, 18, s < m["stars"])
    d.text((540, yy + 4), m["phrase"], font=base._fit(d, m["phrase"], 33, "Bold", 500), fill=(255, 235, 170) if m["stars"] >= 4 else WHITE)


def card(rashi: int, rows: bool = True, theme: str = "love") -> Image.Image:
    c = rl.build(rashi)
    img = one.background(theme)
    d = ImageDraw.Draw(img, "RGBA")
    z = emoji(ZOD[rashi], 80)
    t1 = f"{c['disp']} రాశి వారి ప్రేమ జీవితం"
    size1 = 62
    while size1 > 40 and d.textlength(t1, font=tf(size1, "Black")) + (z.width + 18 if z else 0) > CW - 50:
        size1 -= 1                                                              # the longest rashi names (కర్కాటక, వృశ్చిక) need a slightly smaller heading
    f1 = tf(size1, "Black")
    w1 = d.textlength(t1, font=f1) + (z.width + 18 if z else 0)
    x = int((CW - w1) / 2)
    if z:
        img.paste(z, (x, 62), z)
        x += z.width + 18
    d.text((x, 60), t1, font=f1, fill=GOLD)
    t2 = "2027 లో ఎలా ఉంటుంది?"
    d.text(((CW - d.textlength(t2, font=f1)) / 2, 148), t2, font=f1, fill=WHITE)
    d.text((60, 222), "ఈ ఏడాది ముఖ్యాంశాలు", font=tf(42, "Black"), fill=GOLD)
    fl = tf(36, "Bold")
    tl = f"ప్రేమ కారకుడు: {c['love_lord']}"
    d.text((CW - 60 - d.textlength(tl, font=fl), 226), tl, font=fl, fill=SOFT)
    for k, t in enumerate(c["facts"]):
        d.text((84, 276 + k * 46), "•  " + t, font=base._fit(d, "•  " + t, 36, "Black", CW - 130), fill=WHITE)
    d.text((60, one.Y0 - 56), "నెలవారీ ప్రేమ ఫలితం", font=tf(42, "Black"), fill=GOLD)
    for i in range(12 if rows else 0):
        draw_row(d, c, i)
    y = one.Y0 + 12 * one.ROWH + 14
    d.text((60, y), "ప్రేమలో జాగ్రత్తలు", font=tf(42, "Black"), fill=one.AMBER)
    for t in c["tips"]:
        y += 48
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 34, "Bold", CW - 130), fill=WHITE)
    y += 54
    d.text((60, y), "బంధం బలపడటానికి", font=tf(42, "Black"), fill=one.AMBER)
    for t in c["remedy"]:
        y += 48
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 34, "Bold", CW - 130), fill=WHITE)
    l1, l2 = lines_for("rashi_business")
    size = 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1428 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(26, "Medium")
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

    def __init__(self, rashi: int, theme: str = "love", reverse: bool = False):
        super().__init__(rashi, theme, reverse)
        self.turn = A.STEP * max(1, round(0.9 * self.seconds / A.STEP)) / self.seconds        # about 0.9 rad/s, a whole number of steps per video
        self.rings, self.bursts = [], []            # no landing rings or sparks and no finale: the stars are already placed
        self.t_final = math.inf
        self.row_land = {i: -10.0 for i in range(12)}      # the empty star slots are there from the start too

    def _events(self, rnd) -> None:
        super()._events(rnd)
        self.rings = self.rings[1:]         # no ring at the symbol: there is no star symbol any more

    def _home(self, st, t: float) -> float:
        return 0.0                          # no glow behind a formed symbol

    def _lines(self, D, t: float) -> None:
        return                              # no lines between symbol stars

    def _state(self, st, t: float):
        """owner 2026-12-18: every rating star is in its place from the first frame and only turns there (no flying, no appearing one by one).
        All stars turn together by a whole number of 72 degree steps per loop, so they are upright at the start and at the end (the thumbnail)."""
        return st["p1"][0], st["p1"][1], 21.0, 1.0, self.turn * t, "land"

    def _content(self, rashi: int) -> dict:
        return rl.build(rashi)

    def _order(self, months: list, best: int) -> list[int]:
        """owner 2026-12-18: the stars go to the months in a line from January; the best month still comes last, with the finale"""
        return [i for i in range(12) if i != best] + [best]

    HOP_MIN, HOP_MAX = 0.32, 0.6           # seconds a shooting star takes from one heart to the next
    SLOW = 1.9                             # seconds per heartbeat once a heart has been touched: a slow-motion lub-dub
    FINAL_HEART = (815.0, 1745.0, 7.0)     # the big heart beside the couple where the two stars meet
    HOLD_END = 3.0                         # the finished picture (dark pink heart) stays this long at the end
    DARK = np.array((178, 14, 88), np.float32)

    @classmethod
    def _slow(cls, ph: float) -> float:
        """one slow-motion lub-dub, ph seconds into the beat (0 to 1)"""
        return math.exp(-((ph - 0.08) / 0.17) ** 2) + 0.6 * math.exp(-((ph - 0.58) / 0.17) ** 2)

    def _beat_of(self, i: int, t: float) -> float:
        """how much heart i is swelling at time t: from the moment it is first touched it beats slowly, for the rest of the video"""
        t0 = self.first.get(i)
        if t0 is None or t < t0:
            return 0.0
        return self._slow((t - t0) % self.SLOW)

    def _hpos(self, i: int, t: float) -> tuple[float, float]:
        """centre of heart i at time t in card units: it sways very slowly, as if floating"""
        cx, cy = self._hs[i][0], self._hs[i][1]
        return cx + 12 * math.sin(0.55 * t + i * 1.9), cy + 9 * math.sin(0.40 * t + i * 2.7)

    def _plan(self) -> None:
        """owner 2026-12-18: two shooting stars with tails fly from heart to heart; a heart beats in slow motion from the moment a star touches it, and
        goes on beating. At the end both stars hit the same big heart together; it turns dark pink and the picture ends there."""
        fx, fy, fk = self.FINAL_HEART
        self._hs = [h for h in one.heart_specs() if math.dist((h[0], h[1]), (fx, fy)) > 210] + [(fx, fy, fk, 0.34, 0.0)]
        tt = np.linspace(0, 2 * np.pi, 60)
        self._hx, self._hy = 16 * np.sin(tt) ** 3, -(13 * np.cos(tt) - 5 * np.cos(2 * tt) - 2 * np.cos(3 * tt) - np.cos(4 * tt))
        n = len(self._hs)
        self.F = n - 1
        self.t_end = self.seconds - self.HOLD_END                              # both stars arrive at the big heart at this moment
        starts = [(CW + 80.0, -60.0), (-80.0, 260.0)]                         # one star from the top right, one from the left
        pos = [starts[0], starts[1]]
        clock = [0.0, 0.25]
        cur = [None, None]
        left = list(range(n - 1))
        self.legs, self.first, self.touches = [[], []], {}, {i: [] for i in range(n)}
        done = [False, False]
        while not all(done):
            sidx = min((k for k in (0, 1) if not done[k]), key=lambda k: clock[k])
            if not left:
                left = list(range(n - 1))                                      # every heart touched: a second round
            here = self._hs[cur[sidx]][:2] if cur[sidx] is not None else pos[sidx]
            nxt = min(left, key=lambda i: math.dist(self._hs[i][:2], here))
            dist = math.dist(self._hs[nxt][:2], here)
            dur = min(self.HOP_MAX, max(self.HOP_MIN, dist / 1300.0)) if cur[sidx] is not None else 0.7
            back = math.dist(self._hs[nxt][:2], (fx, fy))
            if clock[sidx] + dur + max(0.55, min(1.1, back / 1100.0)) > self.t_end:
                t1 = self.t_end                                                # the last leg: to the big heart, both stars arrive together
                self.legs[sidx].append((clock[sidx], t1, pos[sidx], self._hpos(self.F, t1), 1 if sidx else -1))
                done[sidx] = True
                continue
            t1 = clock[sidx] + dur
            p1 = self._hpos(nxt, t1)
            self.legs[sidx].append((clock[sidx], t1, pos[sidx], p1, 1 if len(self.legs[sidx]) % 2 else -1))
            self.touches[nxt].append(t1)
            self.first[nxt] = min(self.first.get(nxt, 1e9), t1)
            left.remove(nxt)
            pos[sidx], cur[sidx], clock[sidx] = p1, nxt, t1
        self.first[self.F] = self.t_end
        self.touches[self.F].append(self.t_end)

    def _star_at(self, t: float, sidx: int = 0):
        """position of shooting star sidx at time t, or None"""
        for ts, te, p0, p1, sg in self.legs[sidx]:
            if ts <= t < te:
                u = A._ease((t - ts) / (te - ts))
                dx, dy = p1[0] - p0[0], p1[1] - p0[1]
                ln = math.hypot(dx, dy) or 1.0
                bend = 0.16 * ln * sg                                           # a gentle arc, alternating sides
                mx, my = (p0[0] + p1[0]) / 2 - dy / ln * bend, (p0[1] + p1[1]) / 2 + dx / ln * bend
                return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * mx + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * my + u * u * p1[1])
        return None

    DUST_STEP, DUST_LIFE = 0.03, 1.0

    def _dust(self, G, t: float, r: float, sidx: int) -> None:
        """each star sheds pink dust: tiny glittering specks are left along its path, drift slowly and fade away"""
        first = int(max(0.0, t - self.DUST_LIFE) / self.DUST_STEP) + 1
        for n in range(first, int(t / self.DUST_STEP) + 1):
            tb = n * self.DUST_STEP
            q = self._star_at(tb, sidx)
            if q is None:
                continue
            rnd = random.Random(n * 7919 + 13 + sidx * 104729)
            age = t - tb
            u = age / self.DUST_LIFE
            ang, spd = rnd.uniform(0, 2 * math.pi), rnd.uniform(6, 26)
            x = q[0] + math.cos(ang) * spd * age + rnd.uniform(-5, 5)
            y = q[1] + math.sin(ang) * spd * age + 18 * age * age                  # a little drift, then a slow fall
            tw = 0.55 + 0.45 * math.sin(age * rnd.uniform(14, 26) + rnd.uniform(0, 6.28))      # glitter
            col = (255, 170, 205) if rnd.random() < 0.65 else (255, 220, 235)
            A._stamp(G, x * A.SC, y * A.SC, rnd.uniform(2.2, 4.6) * r, col, 0.8 * (1 - u) ** 1.3 * tw)

    def _sky(self, G, t: float) -> None:
        super()._sky(G, t)
        if not hasattr(self, "legs"):
            return
        r = A.SC / 0.667
        for sidx in (0, 1):
            head = self._star_at(t, sidx)
            self._dust(G, t, r, sidx)
            if head is None:
                continue
            for j in range(14, 0, -1):                                          # the tail: soft pink and white, fading behind the star
                q = self._star_at(t - j * 0.02, sidx)
                if q is not None:
                    A._stamp(G, q[0] * A.SC, q[1] * A.SC, (9.5 - j * 0.5) * r, (255, 215, 232) if j > 6 else (255, 245, 250), 0.75 * (1 - j / 15) ** 1.4)
            A._stamp(G, head[0] * A.SC, head[1] * A.SC, 34 * r, (255, 150, 190), 0.55)         # glow
            A._stamp(G, head[0] * A.SC, head[1] * A.SC, 11 * r, (255, 255, 255), 1.0)          # bright head
        dt = t - self.t_end                                                     # the two stars meet: a burst of pink sparks over the big heart
        if 0 <= dt < 1.2:
            hx, hy = self._hpos(self.F, t)
            u = dt / 1.2
            A._stamp(G, hx * A.SC, hy * A.SC, 120 * r, (255, 120, 170), 0.9 * (1 - u) ** 1.5)
            rnd = random.Random(99)
            for _ in range(36):
                ang, v = rnd.uniform(0, 2 * math.pi), rnd.uniform(90, 300)
                d = v * (1 - math.exp(-3.2 * dt)) / 3.2
                A._stamp(G, (hx + math.cos(ang) * d) * A.SC, (hy + math.sin(ang) * d) * A.SC, rnd.uniform(3, 6) * r,
                         (255, 200, 225) if rnd.random() < 0.6 else (255, 255, 255), 0.9 * (1 - u) ** 1.2)

    def _hearts(self, arr: np.ndarray, t: float) -> None:
        """the soft hearts between the background and the text; a heart beats slowly from the moment a shooting star touches it; the big heart turns
        dark pink when both stars hit it; none over the planet or the couple"""
        if not hasattr(self, "_pm"):
            self._plan()
            x0, y0, x1, y1 = self.planet.box
            self._pm = np.ones((A.H, A.W), np.float32)
            self._pm[y0:y1, x0:x1] = 1.0 - np.clip(self.planet.render(0.0)[..., 3] * 4.0, 0, 1)
            sil = one.couple_silhouette()                              # no hearts over the couple
            sx, sy = one.silhouette_origin(sil)
            full = Image.new("L", (CW, CH), 0)
            full.paste(sil.getchannel("A"), (sx, sy))
            self._pm *= 1.0 - np.asarray(full.resize((A.W, A.H), Image.LANCZOS), np.float32) / 255.0
        tints = (np.array((255, 150, 190), np.float32), np.array((255, 190, 210), np.float32), np.array((255, 120, 170), np.float32))
        for i, (cx, cy, k, a, _dl) in enumerate(self._hs):
            b = self._beat_of(i, t)
            touched = i in self.first and t >= self.first[i]
            flash = sum(math.exp(-((t - tv) / 0.12) ** 2) for tv in self.touches[i] if abs(t - tv) < 0.5)      # a bright flash at every touch
            c = A._ease((t - self.t_end) / 0.7) if i == self.F else 0.0                                          # 1 = dark pink
            sc = k * (1.0 + 0.26 * b) * A.SC                       # the heart swells with its beat
            r = 17 * sc
            hx, hy = self._hpos(i, t)
            x, y = hx * A.SC, hy * A.SC
            xa, xb, ya, yb = int(max(x - r - 40, 0)), int(min(x + r + 40, A.W)), int(max(y - r - 40, 0)), int(min(y + r + 40, A.H))
            if xb <= xa or yb <= ya:
                continue
            m = np.zeros((yb - ya, xb - xa), np.uint8)
            pts = np.stack([x - xa + self._hx * sc, y - ya + self._hy * sc], 1)
            cv2.fillPoly(m, [np.round(pts * 8).astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=3)
            mf = m.astype(np.float32) / 255.0
            core = cv2.GaussianBlur(mf, (0, 0), 2.2 * A.SC / 0.667)
            halo = cv2.GaussianBlur(mf, (0, 0), 12 * A.SC / 0.667)       # a soft glow around the heart that flares with each beat
            base = a * (1.45 if touched else 1.0)                        # a touched heart stays a little brighter
            op = min(base * (1.0 + 1.0 * b + 1.5 * flash), 0.75) * (1 - c) + 0.9 * c
            gl = (0.32 * b + 0.5 * flash) * (1 - c) + 0.45 * c * (0.6 + 0.4 * b)
            al = ((core * op + halo * gl) * self._pm[ya:yb, xa:xb] * (1.0 - self.ta[ya:yb, xa:xb]))[..., None]
            col = tints[i % 3] * (1 - c) + self.DARK * c
            roi = arr[ya:yb, xa:xb].astype(np.float32)
            arr[ya:yb, xa:xb] = np.clip(roi * (1 - al) + col * al, 0, 255).astype(np.uint8)

    def _backdrop(self, arr: np.ndarray, t: float) -> None:
        self._hearts(arr, t)
        super()._backdrop(arr, t)

    def _base_card(self, rashi: int, theme: str):
        return card(rashi, rows=False, theme=theme)

    def _draw_row(self, d, i: int) -> None:
        draw_row(d, self.c, i, stars=False)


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
