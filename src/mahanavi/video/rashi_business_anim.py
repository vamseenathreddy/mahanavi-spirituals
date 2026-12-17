"""Animated 2027 business Short for ONE rashi (owner 2026-12-18). Built for watch-through: only the stars move, all text is static.

Story (14 s):
  0.0-1.5  hook: glowing stars rush together into the rashi symbol (Mesha = the ram's horns, written ♈), constellation lines
           draw in, a ring pulses out with a chime
  2.0-8.6  countdown reveal: the symbol breaks up and its stars fly (comet trails, spin, sparks, a ding per star, rising notes)
           to the months in RANK order, the weakest month first, so the viewer waits for the best one
  8.6-10.6 suspense beat (riser, the last five stars throb), then the best month: spiral flight, shock rings, light rays,
           a shower of sparks
  10.6-14  hold: every star twinkles and rotates slowly, a shimmer wave runs down the ratings, shooting stars cross the sky

    python -m mahanavi.video.rashi_business_anim --rashi 0 --out out/b.mp4 [--frame 5.0 --still out/f.png]"""
from __future__ import annotations

import argparse
import math
import random
import subprocess
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_business as rb
from mahanavi.video import rashi_business_one as one
from mahanavi.video.lakshmi_name_short import FPS, H, W
from mahanavi.video.rashi_month_short import STAR_GOLD
from mahanavi.video.rashi_year_short import CH, CW

SECONDS = 14.0
SR = 44100
SC = W / CW                      # 1080 canvas -> video scale
SPR = 128                        # star sprite size

# ---- timeline (seconds) ----
CONV = 0.9                       # each star's trip from the scatter into the symbol
T_LINES = (0.8, 1.5)             # constellation lines fade in
T_PULSE = 1.5                    # symbol complete: ring and chime
T0, GAP, FLY, STAG = 2.0, 0.55, 1.0, 0.07    # first row launches at T0, one row every GAP s
PAUSE = 0.55                     # beat of suspense before the best month
FLY_F, STAG_F = 1.5, 0.12        # the best month flies slower, star by star
RISER = 0.9
TF = T0 + 10 * GAP + GAP + PAUSE             # launch of the best month (11 other rows come first)
T_WAVE = TF + FLY_F + 4 * STAG_F + 0.6      # shimmer wave starts running down the ratings once the best month has landed
SHOOT = [(3.3, (1040, 230), (640, 560)), (5.9, (1060, 760), (780, 1040)), (12.2, (70, 1340), (520, 1660))]   # canvas coords

GOLD, WARM, WHITE, NEB = (255, 214, 120), (255, 170, 60), (255, 246, 215), (80, 55, 170)
SCALE = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.66, 1318.51, 1567.98, 1760.0, 2093.0, 2349.32]   # C major pentatonic


# ---------------------------------------------------------------- sprites and drawing helpers

def _poly(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def _sprites():
    def make(kind):
        big = Image.new("RGBA", (SPR * 4, SPR * 4), (0, 0, 0, 0))
        d = ImageDraw.Draw(big)
        pts = _poly(SPR * 2, SPR * 2, SPR * 1.7)
        if kind == "fill":
            d.polygon(pts, fill=STAR_GOLD + (255,))
            d.polygon(_poly(SPR * 2, SPR * 2, SPR * 0.8), fill=(255, 238, 170, 255))     # paler core, a little depth
        else:
            d.polygon(pts, outline=(92, 88, 130, 255), fill=(255, 255, 255, 30), width=10)
        return big.resize((SPR, SPR), Image.LANCZOS)
    return make("fill"), make("empty")


def _pyr(im: Image.Image) -> list[np.ndarray]:
    """premultiplied RGBA float sprites at 128, 64 and 32 px (so down-scaling stays smooth)"""
    a = np.asarray(im, dtype=np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return [a] + [cv2.resize(a, (n, n), interpolation=cv2.INTER_AREA) for n in (64, 32)]


def _glow_base() -> np.ndarray:
    yy, xx = np.mgrid[-1:1:128j, -1:1:128j]
    return (np.clip(1 - np.sqrt(xx * xx + yy * yy), 0, 1) ** 2.1).astype(np.float32)


_GLOW = _glow_base()


def _ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def _eo(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def _blit(arr, pyr, x, y, size, alpha=1.0, rot=0.0) -> None:
    """alpha-composite a premultiplied star sprite at video px (x, y); size is in canvas units (radius about 0.85 x size)"""
    px = size * SC * 2.0
    if px < 3 or alpha <= 0.01:
        return
    lvl = pyr[0]
    for cand in pyr:
        if cand.shape[0] >= px:
            lvl = cand
    s = lvl.shape[0]
    d = int(math.ceil(px * 0.9)) + 4
    x0, y0 = int(math.floor(x - d / 2)), int(math.floor(y - d / 2))
    M = cv2.getRotationMatrix2D((s / 2, s / 2), math.degrees(rot), px / s)
    M[0, 2] += (x - x0) - s / 2
    M[1, 2] += (y - y0) - s / 2
    out = cv2.warpAffine(lvl, M, (d, d), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + d, W), min(y0 + d, H)
    if X0 >= X1 or Y0 >= Y1:
        return
    o = out[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    roi = arr[Y0:Y1, X0:X1].astype(np.float32)
    a = o[..., 3:4] * alpha
    arr[Y0:Y1, X0:X1] = np.clip(o[..., :3] * (255.0 * alpha) + roi * (1.0 - a), 0, 255).astype(np.uint8)


def _stamp(G, x, y, r, color, a) -> None:
    """additive soft glow of radius r (video px) centred at video px (x, y)"""
    if a <= 0.01 or r < 1.0:
        return
    d = int(r * 2) | 1
    g = cv2.resize(_GLOW, (d, d), interpolation=cv2.INTER_LINEAR)
    cx, cy, h = int(round(x)), int(round(y)), d // 2
    x0, y0 = cx - h, cy - h
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + d, W), min(y0 + d, H)
    if X0 >= X1 or Y0 >= Y1:
        return
    add = g[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * (np.asarray(color, np.float32) * a)
    roi = G[Y0:Y1, X0:X1]
    roi[...] = np.minimum(roi + add, 255).astype(np.uint8)


def _line(D, p, q, color, a, th=1) -> None:
    if a <= 0.01:
        return
    col = tuple(int(c * min(a, 1.0)) for c in color)
    cv2.line(D, (int(p[0] * 16), int(p[1] * 16)), (int(q[0] * 16), int(q[1] * 16)), col, th, cv2.LINE_AA, 4)


def _ring(D, x, y, r, color, a, th=2) -> None:
    if a <= 0.01:
        return
    col = tuple(int(c * min(a, 1.0)) for c in color)
    cv2.circle(D, (int(x * 16), int(y * 16)), max(1, int(r * 16)), col, th, cv2.LINE_AA, 4)


def _rays(G, cx, cy, since, a) -> None:
    """slow rotating light rays from (cx, cy) video px, drawn at quarter size and blurred"""
    q, n = 4, 14
    R = np.zeros((H // q, W // q, 3), np.uint8)
    col = tuple(int(c * min(a, 1.0)) for c in GOLD)
    grow = 0.55 + 0.45 * min(1.0, since / 0.4)
    for k in range(n):
        ang = k * 2 * math.pi / n + 0.45 * since
        ln = (430 if k % 2 else 300) * SC / q * grow
        w = 0.05
        pts = np.array([[cx / q, cy / q],
                        [cx / q + ln * math.cos(ang - w), cy / q + ln * math.sin(ang - w)],
                        [cx / q + ln * math.cos(ang + w), cy / q + ln * math.sin(ang + w)]], np.float32)
        cv2.fillConvexPoly(R, (pts * 16).astype(np.int32), col, cv2.LINE_AA, 4)
    R = cv2.GaussianBlur(R, (0, 0), 1.7)
    cv2.add(G, cv2.resize(R, (W, H), interpolation=cv2.INTER_LINEAR), dst=G)


def _glyph(n: int, rnd: random.Random, cx: float, cy: float, sx: float, sy: float) -> list[tuple[float, float, int]]:
    """n points in PATH ORDER along the Aries glyph (two curled horns, then the stem), canvas coords, plus the stroke id"""
    strokes = []
    for sgn in (-1, 1):
        r = 0.42
        strokes.append([(sgn * r * (1 - math.cos(math.radians(t))), -r * math.sin(math.radians(t))) for t in range(0, 205, 5)])
    strokes.append([(0.0, 0.95 * k / 20) for k in range(21)])
    segs, lens = [], []
    for sid, st in enumerate(strokes):
        for a, b in zip(st, st[1:]):
            segs.append((sid, a, b))
            lens.append(math.dist(a, b))
    tot = sum(lens)
    out = []
    for k in range(n):
        u = (k + rnd.random() * 0.8) / n * tot
        acc, x, y, sid = 0.0, 0.0, 0.0, 0
        for (sid, a, b), ln in zip(segs, lens):
            if acc + ln >= u:
                f = (u - acc) / ln
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                break
            acc += ln
        out.append((cx + x * sx + rnd.uniform(-4, 4), cy + y * sy + rnd.uniform(-4, 4), sid))
    return out


GX, GSX, GSY = 362.0, 196.0, 333.0
GY = one.Y0 + 6 * one.ROWH - 0.265 * GSY          # symbol sits in the empty star column, between month names and lines


class Scene:
    def __init__(self, rashi: int):
        self.c = rb.one(rashi)
        months = self.c["months"]
        self.static = self._static(rashi)
        self.fill, self.empty = (_pyr(s) for s in _sprites())
        rnd = random.Random(7 + rashi)
        n_stars = [m["stars"] for m in months]
        self.order = sorted(range(12), key=lambda i: (months[i]["score"], i))     # weakest month first, best month last
        self.best = self.order[-1]
        glyph = _glyph(sum(n_stars), rnd, GX, GY, GSX, GSY)
        lo, hi = one.Y0 - 20, one.Y0 + 12 * one.ROWH
        self.stars, self.row_land, k = [], {}, 0
        for rank, i in enumerate(self.order):
            fin = i == self.best
            t_row = TF if fin else T0 + rank * GAP
            fly, stag = (FLY_F, STAG_F) if fin else (FLY, STAG)
            for s in range(n_stars[i]):
                gx, gy, sid = glyph[k]
                self.stars.append({
                    "k": k, "sid": sid, "row": i, "slot": s, "n": n_stars[i], "rank": rank, "fin": fin,
                    "p0": (gx, gy), "pc": (min(1000, max(90, gx + rnd.gauss(0, 120))), min(hi, max(lo, gy + rnd.gauss(0, 120)))),
                    "p1": one.slot_xy(i, s), "t0": t_row + s * stag, "fly": fly, "tc": rnd.uniform(0, 0.25),
                    "ph": rnd.uniform(0, 6.28), "bend": rnd.uniform(-170, 170)})
                k += 1
            self.row_land[i] = t_row + (n_stars[i] - 1) * stag + fly
        self.t_final = self.row_land[self.best]
        by_k = sorted(self.stars, key=lambda s: s["k"])
        self.pairs = [(a, b) for a, b in zip(by_k, by_k[1:]) if a["sid"] == b["sid"]]
        # ambient layers
        self.dust = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(-34, -14), rnd.uniform(0, 6.28), rnd.uniform(1.6, 3.0)) for _ in range(34)]
        self.twk = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.4, 4.0), rnd.uniform(0, 6.28)) for _ in range(60)]
        self.sym_c = (GX * SC, (GY + 0.265 * GSY) * SC)
        self.neb = self._nebula(330 * SC)
        self._events(rnd)

    # ---------------------------------------------------------------- static card and schedule
    def _static(self, rashi: int) -> np.ndarray:
        """card with every month row, text and band, fully visible from the first frame (no stars on it)"""
        base = one.card(rashi, rows=False).convert("RGBA")
        for i in range(12):
            sheet = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
            one.draw_row(ImageDraw.Draw(sheet, "RGBA"), self.c, i, stars=False)
            y0 = one.Y0 + i * one.ROWH - 6
            crop = sheet.crop((0, y0, CW, y0 + one.ROWH)).resize((W, round(one.ROWH * SC)), Image.LANCZOS)
            base.alpha_composite(crop, (0, round(y0 * SC)))
        return np.asarray(base.convert("RGB"), dtype=np.uint8).copy()

    @staticmethod
    def _nebula(r: float) -> np.ndarray:
        d = int(r * 2) | 1
        g = cv2.resize(_GLOW, (d, d), interpolation=cv2.INTER_LINEAR) ** 0.8
        return g[..., None] * np.asarray(NEB, np.float32)

    def _events(self, rnd: random.Random) -> None:
        """rings, spark bursts (visual) and sound cues, all from the same schedule"""
        self.rings, self.bursts, self.sfx = [], [], []
        sx, sy = self.sym_c[0] / SC, self.sym_c[1] / SC
        self.rings.append((T_PULSE, sx, sy, 20, 300, 0.9, 0.5, 2))
        self.sfx += [(0.05, "sweep"), (T_PULSE, "chime")]
        for st in self.stars:
            tl = st["t0"] + st["fly"]
            x, y = st["p1"]
            big = st["fin"]
            self.rings.append((tl, x, y, 8, 58 if big else 44, 0.5 if big else 0.42, 0.7 if big else 0.5, 2))
            self.bursts.append(self._burst(rnd, tl, x, y, 9 if big else 5, 60, 190, 0.6, 140, 0.9, (0, 2 * math.pi), 2.2))
            deg = min(st["rank"] // 2 + st["slot"], len(SCALE) - 1)
            self.sfx.append((tl, "ding", SCALE[deg], 0.4 + 0.1 * st["n"]))
        for rank in range(11):
            self.sfx.append((T0 + rank * GAP - 0.05, "whoosh"))
        bx, by = one.slot_xy(self.best, 2)
        tf = self.t_final
        self.sfx += [(TF - RISER, "riser"), (tf, "impact")]
        self.rings += [(tf, bx, by, 30, 820, 1.25, 0.55, 3), (tf + 0.15, bx, by, 20, 560, 1.0, 0.4, 2)]
        self.bursts.append(self._burst(rnd, tf, bx, by, 64, 140, 420, 2.7, 330, 1.0, (-math.pi * 0.95, -math.pi * 0.05), 2.8))
        self.bursts.append(self._burst(rnd, tf + 0.05, bx, by, 26, 60, 220, 1.2, 60, 0.9, (0, 2 * math.pi), 2.2))
        for ts, _p, _q in SHOOT:
            self.sfx.append((ts, "zip"))
        self.sfx.sort(key=lambda e: e[0])

    @staticmethod
    def _burst(rnd, t, x, y, n, v0, v1, life, g, a, cone, r):
        return {"t": t, "x": x, "y": y, "life": life, "g": g, "a": a, "r": r,
                "ang": [rnd.uniform(*cone) for _ in range(n)], "v": [rnd.uniform(v0, v1) for _ in range(n)]}

    # ---------------------------------------------------------------- one star at time t
    def _flight_xy(self, st, p: float) -> tuple[float, float]:
        e = _ease(p)
        (x0, y0), (x1, y1) = st["p0"], st["p1"]
        mx, my = (x0 + x1) / 2 + st["bend"], (y0 + y1) / 2 - abs(st["bend"]) * 0.4
        x = (1 - e) ** 2 * x0 + 2 * (1 - e) * e * mx + e * e * x1
        y = (1 - e) ** 2 * y0 + 2 * (1 - e) * e * my + e * e * y1
        if st["fin"]:                                            # the best month spirals in
            dx, dy = x1 - x0, y1 - y0
            ln = math.hypot(dx, dy) or 1.0
            off = 90 * (1 - e) * math.sin(e * 9 + st["ph"])
            x += -dy / ln * off
            y += dx / ln * off
        return x, y

    def _state(self, st, t: float):
        """(x, y, size, alpha, rot, mode) on the 1080 canvas"""
        p0, p1, pc, ph, t0, fly = st["p0"], st["p1"], st["pc"], st["ph"], st["t0"], st["fly"]
        if t < t0:                                               # rushing into, then holding in the symbol
            u = _eo((t - st["tc"]) / CONV)
            x = pc[0] + (p0[0] - pc[0]) * u + 2.5 * math.sin(t * 1.3 + ph) * u
            y = pc[1] + (p0[1] - pc[1]) * u + 2.5 * math.cos(t * 1.1 + ph) * u
            size, a = 9 + 5 * u, 0.55 + 0.45 * u
            if t >= T_PULSE:
                size *= 1 + 0.4 * math.exp(-(t - T_PULSE) * 6)
            if t > t0 - 0.2:                                     # telegraph the launch with a little tremble
                k = (t - (t0 - 0.2)) / 0.2
                x += 3.0 * k * math.sin(t * 95 + ph)
                y += 3.0 * k * math.cos(t * 83 + ph)
            if st["fin"] and t > TF - RISER:                     # the last five stars throb while the riser builds
                kk = min(1.0, (t - (TF - RISER)) / RISER)
                size *= 1 + (0.15 + 0.35 * kk) * (0.5 + 0.5 * math.sin(t * (8 + 14 * kk) + ph))
            return x, y, size, a, ph + 0.3 * t, "sym"
        p = (t - t0) / fly
        if p < 1.0:
            e = _ease(p)
            x, y = self._flight_xy(st, p)
            size = 14 + 7 * e + (9 * math.sin(math.pi * e) if st["fin"] else 0)
            return x, y, size, 1.0, ph + 0.3 * t0 + 0.55 * (t - t0) + 7 * (1 - (1 - e) ** 3), "fly"
        dt = t - (t0 + fly)
        pop = 1 + (0.6 if st["fin"] else 0.4) * math.exp(-dt / 0.1)
        size = 21 * pop * (1 + 0.05 * math.sin(t * 3.0 + ph))
        if t > T_WAVE:                                           # shimmer wave runs down the ratings
            ph_w = ((t - T_WAVE) % 3.2) / 2.4
            yw = one.Y0 - 40 + ph_w * (12 * one.ROWH + 80)
            size *= 1 + 0.32 * math.exp(-((p1[1] - yw) / 75) ** 2) * (ph_w <= 1.0)
        return p1[0], p1[1], size, 1.0, ph + 0.3 * t0 + 0.55 * (t - t0) + 7, "land"

    # ---------------------------------------------------------------- frame
    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.static.copy()
        G, D = np.zeros_like(arr), np.zeros_like(arr)
        self._sky(G, t)
        S = [(st, self._state(st, t)) for st in self.stars]
        self._lines(D, t)
        self._fx(G, D, t)
        for st, (x, y, size, a, rot, mode) in S:
            X, Y, r = x * SC, y * SC, size * SC
            if mode == "sym":
                _stamp(G, X, Y, r * 3.4, GOLD, 0.5 * a)
            elif mode == "fly":
                for j in range(1, 10):                           # comet trail
                    tj = t - j * 0.03
                    if tj < st["t0"]:
                        break
                    tx, ty = self._flight_xy(st, (tj - st["t0"]) / st["fly"])
                    _stamp(G, tx * SC, ty * SC, r * (1.9 - j * 0.11), WARM, 0.6 * (1 - j / 10) ** 1.3)
                _stamp(G, X, Y, r * 3.8, GOLD, 0.7)
            else:
                lift = 0.09 * st["n"] + (0.25 if st["fin"] else 0) + 0.12 * math.sin(t * 2.4 + st["ph"])
                _stamp(G, X, Y, r * 2.5, GOLD, max(0.0, 0.2 + lift))
            gl = max(0.0, math.sin(t * 2.3 + st["ph"] * 3.1)) ** 14      # glint: a cross flare now and then
            if gl > 0.06:
                ln = r * (1.15 + 0.9 * gl)
                _line(D, (X - ln, Y), (X + ln, Y), WHITE, gl)
                _line(D, (X, Y - ln), (X, Y + ln), WHITE, gl)
        arr = cv2.add(cv2.add(arr, G), D)
        for i in range(12):                                      # empty slots appear once a row's stars have landed
            a = _ease((t - self.row_land[i]) / 0.45)
            if a > 0:
                for s in range(self.c["months"][i]["stars"], 5):
                    x, y = one.slot_xy(i, s)
                    _blit(arr, self.empty, x * SC, y * SC, 21, a)
        for st, (x, y, size, a, rot, mode) in S:
            _blit(arr, self.fill, x * SC, y * SC, size, a, rot)
        return arr

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))

    # ---------------------------------------------------------------- layers
    def _sky(self, G, t: float) -> None:
        alive = sum(1 for st in self.stars if t < st["t0"]) / len(self.stars)
        k = min(1.0, t / 0.8) * alive * (0.55 + 0.2 * math.sin(t * 2.2))
        if k > 0.01:                                             # soft purple glow behind the symbol
            h = self.neb.shape[0] // 2
            cx, cy = int(self.sym_c[0]), int(self.sym_c[1])
            x0, y0 = cx - h, cy - h
            X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + 2 * h + 1, W), min(y0 + 2 * h + 1, H)
            roi = G[Y0:Y1, X0:X1]
            roi[...] = np.minimum(roi + self.neb[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * k, 255).astype(np.uint8)
        if t > self.t_final:                                     # warm glow behind the best month
            k = max(0.0, 1 - (t - self.t_final) / 2.6) * 0.35 + 0.1 * (1 + math.sin(t * 2.0)) * 0.5
            bx, by = one.slot_xy(self.best, 2)
            _stamp(G, bx * SC, by * SC, 230 * SC, WARM, k)
        for x, y, vy, ph, r in self.dust:                        # slow golden dust drifting up
            _stamp(G, x, (y + vy * t) % H, r, GOLD, 0.2 + 0.15 * math.sin(t * 1.3 + ph))
        for x, y, per, ph in self.twk:                           # blinking background stars
            a = max(0.0, math.sin(t * 2 * math.pi / per + ph)) ** 3
            if a > 0.05:
                _stamp(G, x, y, 2.6, (200, 220, 255), 0.85 * a)
        for ts, p, q in SHOOT:
            dt = t - ts
            if 0 <= dt < 0.55:
                u = dt / 0.55
                for j in range(14):
                    uu = max(0.0, _ease(u) - j * 0.016)
                    x = (p[0] + (q[0] - p[0]) * uu) * SC
                    y = (p[1] + (q[1] - p[1]) * uu) * SC
                    _stamp(G, x, y, 5.0 - j * 0.28, (255, 240, 220), 0.85 * (1 - j / 14) ** 1.4 * (1 - u ** 3))

    def _lines(self, D, t: float) -> None:
        ka = _ease((t - T_LINES[0]) / (T_LINES[1] - T_LINES[0]))
        if ka <= 0:
            return
        for a, b in self.pairs:
            f = min(1.0, max(0.0, (min(a["t0"], b["t0"]) - 0.06 - t) / 0.2))
            if f > 0:
                _line(D, (a["p0"][0] * SC, a["p0"][1] * SC), (b["p0"][0] * SC, b["p0"][1] * SC), GOLD, 0.55 * ka * f)

    def _fx(self, G, D, t: float) -> None:
        for tr, x, y, r0, r1, dur, a, th in self.rings:
            dt = t - tr
            if 0 <= dt < dur:
                u = dt / dur
                _ring(D, x * SC, y * SC, (r0 + (r1 - r0) * (1 - (1 - u) ** 2.2)) * SC, GOLD, a * (1 - u) ** 1.3, th)
        for b in self.bursts:
            dt = t - b["t"]
            if 0 <= dt < b["life"]:
                f = (1 - dt / b["life"]) ** 1.5 * b["a"]
                for ang, v in zip(b["ang"], b["v"]):
                    dist = v * (1 - math.exp(-3.5 * dt)) / 3.5
                    x = b["x"] + math.cos(ang) * dist
                    y = b["y"] + math.sin(ang) * dist + 0.5 * b["g"] * dt * dt
                    _stamp(G, x * SC, y * SC, b["r"] + 1.2, WHITE if v > 250 else GOLD, f)
        since = t - self.t_final
        if 0 <= since < 1.7:
            bx, by = one.slot_xy(self.best, 2)
            _rays(G, bx * SC, by * SC, since, 0.42 * (1 - since / 1.7) ** 1.2)


# ---------------------------------------------------------------- sound

def _bell(f: float, vel: float, dur: float = 1.2) -> np.ndarray:
    t = np.arange(int(SR * dur)) / SR
    y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / tau) for m, a, tau in ((1, 1.0, 0.32), (2.0, 0.45, 0.2), (3.0, 0.22, 0.12), (4.16, 0.1, 0.07)))
    return (y * np.minimum(1, t / 0.004) * vel * 0.2 * min(1.0, (880.0 / f) ** 0.4)).astype(np.float32)


def _noise(n: int, seed: int, smooth: int = 33) -> np.ndarray:
    z = np.random.default_rng(seed).standard_normal(n)
    k = np.hanning(smooth)
    z = np.convolve(z, k / k.sum(), "same")
    return (z / (np.abs(z).max() + 1e-9)).astype(np.float32)


def _whoosh(dur: float = 0.5, vel: float = 0.2, seed: int = 3) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return ((_noise(n, seed, 41) * 0.8 + np.sin(2 * np.pi * (300 * t + 900 * t * t / (2 * dur))) * 0.18) * env * vel).astype(np.float32)


def _riser(dur: float, vel: float = 0.3) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = (t / dur) ** 2 * np.minimum(1, (dur - t) / 0.02)
    hiss = np.diff(_noise(n, 9, 9), prepend=0)
    chirp = np.sin(2 * np.pi * (300 * t + 2100 * t * t / (2 * dur)))
    return ((hiss / (np.abs(hiss).max() + 1e-9) * 0.6 + chirp * 0.35) * env * vel).astype(np.float32)


def _impact(vel: float = 0.8) -> np.ndarray:
    n = int(SR * 1.6)
    t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (52 + 28 * np.exp(-t * 7)) * t) * np.exp(-t / 0.45) * 0.55
    air = np.diff(_noise(n, 5, 7), prepend=0)
    air = air / (np.abs(air).max() + 1e-9) * np.exp(-t / 0.5) * 0.3
    return ((boom + air) * vel).astype(np.float32)


def _zip(vel: float = 0.14) -> np.ndarray:
    n = int(SR * 0.3)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (3200 * t - 3000 * t * t)) * np.exp(-t / 0.09) * vel * np.minimum(1, t / 0.01)).astype(np.float32)


def _sweep(dur: float = 1.3, vel: float = 0.16) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return ((np.sin(2 * np.pi * (500 * t + 1900 * t * t / (2 * dur))) * 0.6 + _noise(n, 4, 15) * 0.4) * env * vel).astype(np.float32)


def _sfx(events, seconds: float) -> np.ndarray:
    buf = np.zeros(int(SR * (seconds + 2.0)), np.float32)

    def put(t, y):
        i = max(0, int(t * SR))
        buf[i:i + len(y)] += y[:max(0, len(buf) - i)]

    for ev in events:
        t, kind = ev[0], ev[1]
        if kind == "ding":
            put(t, _bell(ev[2], ev[3]))
        elif kind == "whoosh":
            put(t, _whoosh(seed=int(t * 100) % 97))
        elif kind == "chime":
            for f, v in ((1046.5, 0.5), (1567.98, 0.4), (2093.0, 0.3)):
                put(t, _bell(f, v, 1.6))
        elif kind == "riser":
            put(t, _riser(RISER))
        elif kind == "impact":
            put(t, _impact())
            for k, f in enumerate((1046.5, 1318.51, 1567.98, 2093.0, 2637.0, 3135.96)):     # sparkle run
                put(t + 0.06 * k, _bell(f, 0.55, 1.6))
        elif kind == "zip":
            put(t, _zip())
        elif kind == "sweep":
            put(t, _sweep())
    return buf[:int(SR * seconds)]


def _music(path: Path, seconds: float) -> np.ndarray:
    """the bed, looped with a crossfade so the seam never clicks"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)
    xf = int(0.6 * SR)
    P = len(m) - xf
    u = m[:P].copy()
    ramp = np.linspace(0, math.pi / 2, xf)
    u[:xf] = m[:xf] * np.sin(ramp)[:, None] + m[P:P + xf] * np.cos(ramp)[:, None]
    n = int(SR * seconds)
    return np.tile(u, (int(math.ceil(n / P)) + 1, 1))[:n]


def _mix(events, music: Path, seconds: float = SECONDS) -> np.ndarray:
    n = int(SR * seconds)
    t = np.arange(n) / SR
    bed = _music(music, seconds) * 0.5
    bed *= (np.minimum(1, t / 0.5) * np.minimum(1, (seconds - t) / 1.0))[:, None]
    mix = bed + _sfx(events, seconds)[:, None]
    return (0.75 * np.tanh(mix / 0.75)).astype(np.float32)           # soft ceiling at -2.5 dB so the AAC encode cannot clip


def _write_wav(path: Path, x: np.ndarray) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


# ---------------------------------------------------------------- render

def render(rashi: int, out: Path, music: Path | None = None, still_t: float | None = None, still: Path | None = None) -> Path:
    sc = Scene(rashi)
    if still is not None:
        sc.frame(still_t or 0.0).save(still)
        return still
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    _write_wav(wav, _mix(sc.sfx, music))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav), "-map", "0:v", "-map", "1:a", "-t", str(SECONDS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(SECONDS * FPS)):
        p.stdin.write(sc.frame_arr(n / FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    ap.add_argument("--out", type=Path, default=Path("out/rashi_business_anim.mp4"))
    ap.add_argument("--frame", type=float, default=None, help="render one still at this time (s) instead of the video")
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.rashi, a.out, still_t=a.frame, still=a.still))


if __name__ == "__main__":
    main()
