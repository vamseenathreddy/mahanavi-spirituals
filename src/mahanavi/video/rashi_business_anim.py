"""Animated 2027 business Short for ONE rashi (owner 2026-12-18). Built for watch-through: only the stars move, all text is static.

Story (about 13.7 s):
  0.0-1.2  hook: the glowing symbol of the rashi is already formed (Mesha = the ram's horns ♈, Vrushabha = ♉ and so on); a ring pulses out
  1.2-7.2  countdown reveal: the symbol breaks up and its stars fly (comet trails, spin, sparks) to the months in RANK order,
           the weakest month first, so the viewer waits for the best one
  7.2-9.2  suspense beat (the last five stars throb), then the best month: spiral flight, shock rings, light rays, sparks
  9.2-11.9 finale: rings, rays and sparks, then a shimmer wave runs down the ratings once
  11.9-13.7 calm: every star sits upright in its rating and STAYS THERE until the video ends

A star that has been placed never moves again (no spin, no breathing, no glints); only the faint background dust still drifts.
`thumbnail()` writes the matching cover image: the finished card with every star placed.

reverse=True (--reverse) rebuilds the older loop version: after a hold the stars drift slowly back into the symbol (best month
first) and the last frame equals the first. The owner dropped that on 2026-12-18 ("stars once placed as rating, let it be stable
till the video end"), so it is off by default.

Sound (owner 2026-12-18): ONLY the Mahanavi channel's own music (assets/music/alert_bgm.mp3, the bed every Mahanavi Short uses),
looped without a seam, so when the Short replays the music carries on. The synthesized cue track (dings, whooshes, riser) is
still here but off unless --sfx is given.

    python -m mahanavi.video.rashi_business_anim --rashi 0 --out out/b.mp4 [--frame 5.0 --still out/f.png] [--sfx] [--reverse]
    python -m mahanavi.video.rashi_business_anim --rashi 0 --thumb out/thumb.jpg"""
from __future__ import annotations

import argparse
import contextlib
import math
import random
import subprocess
import sys
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_business as rb
from mahanavi.video import rashi_business_one as one
from mahanavi.video import zodiac_glyphs as zg
from mahanavi.video.lakshmi_name_short import FPS, H, W
from mahanavi.video.rashi_month_short import STAR_GOLD
from mahanavi.video.rashi_year_short import CH, CW

SR = 44100
SC = W / CW                      # 1080 canvas -> video scale
SPR = 128                        # star sprite size

# ---- timeline (seconds) ----
T_PULSE = 0.05                   # the symbol pulses as the video (and every loop) begins
T0, GAP, FLY, STAG = 1.25, 0.5, 1.0, 0.07    # first row launches at T0, one row every GAP s
PAUSE = 0.5                      # beat of suspense before the best month
FLY_F, STAG_F = 1.5, 0.12        # the best month flies slower, star by star
RISER = 0.9
TF = T0 + 10 * GAP + GAP + PAUSE             # launch of the best month (11 other rows come first)
CALM = 2.7                       # every finale effect (rings, rays, sparks, glow, shimmer wave) is over this long after the best month lands
END_HOLD = 4.5                   # the video ends this long after the best month lands; from CALM on the card does not change at all
STEP = 2 * math.pi / 5           # a star looks the same every 72 degrees
HOLD = 2.0                       # (reverse version only) all ratings on screen before the reverse starts
RGAP, RFLY, RSTAG = 0.3, 1.6, 0.05           # slow reverse: one row every RGAP s, each flight lasts RFLY s
RFLY_F, RSTAG_F = 1.9, 0.09
SETTLE = 0.5                     # the re-formed symbol shimmers for this long before the loop restarts
SHOOT = [(2.6, (1040, 230), (640, 560)), (5.2, (1060, 760), (780, 1040)), (13.2, (70, 1340), (520, 1660))]   # canvas coords

GOLD, WARM, WHITE = (255, 214, 120), (255, 170, 60), (255, 246, 215)
SCALE = [523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.66, 1318.51, 1567.98, 1760.0, 2093.0, 2349.32]   # C major pentatonic


# ---------------------------------------------------------------- sprites and drawing helpers

def _poly(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def _sprites(outline=(92, 88, 130)):
    def make(kind):
        big = Image.new("RGBA", (SPR * 4, SPR * 4), (0, 0, 0, 0))
        d = ImageDraw.Draw(big)
        pts = _poly(SPR * 2, SPR * 2, SPR * 1.7)
        if kind == "fill":
            d.polygon(pts, fill=STAR_GOLD + (255,))
            d.polygon(_poly(SPR * 2, SPR * 2, SPR * 0.8), fill=(255, 238, 170, 255))     # paler core, a little depth
        else:
            d.polygon(pts, outline=tuple(outline) + (255,), fill=(255, 255, 255, 30), width=10)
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
    c = (s - 1) / 2                                              # pixel-centre convention: the star sits at the sprite's centre
    M = cv2.getRotationMatrix2D((c, c), math.degrees(rot), px / s)
    M[0, 2] += (x - x0 - 0.5) - c
    M[1, 2] += (y - y0 - 0.5) - c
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


def _glyph(n: int, rnd: random.Random, cx: float, cy: float, sx: float, sy: float, rashi: int = 0) -> list[tuple[float, float, int]]:
    """n points in PATH ORDER along the rashi's own sign, canvas coords, plus the stroke id.
    Mesha keeps the approved original (two curled horns, then the stem); every other rashi uses its sign from zodiac_glyphs
    (owner 2026-12-18 review: the ram's horns were showing on all twelve cards)."""
    if rashi not in zg.DRAWN:
        strokes = []
        for sgn in (-1, 1):
            r = 0.42
            strokes.append([(sgn * r * (1 - math.cos(math.radians(t))), -r * math.sin(math.radians(t))) for t in range(0, 205, 5)])
        strokes.append([(0.0, 0.95 * k / 20) for k in range(21)])
    else:
        strokes = [list(st) for st in zg.strokes(rashi)]       # px offsets from the centre of the symbol box
        cx, cy, sx, sy = GX, GBOX_Y, 1.0, 1.0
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
GBOX_Y = GY + 0.265 * GSY                          # centre of the symbol box (the other rashis' signs are fitted around it)


class Scene:
    SIGN: int | None = None      # which symbol the stars form at the start: None = the rashi's own sign (the Shani card sets zodiac_glyphs.SATURN)

    def __init__(self, rashi: int, theme: str = one.THEME, reverse: bool = False):
        self.c = self._content(rashi)
        self.reverse = reverse
        months = self.c["months"]
        self.th = one.THEMES[theme]
        self.static = self._static(rashi, theme)
        self.fill, self.empty = (_pyr(s) for s in _sprites(self.th["outline"]))
        rnd = random.Random(7 + rashi)
        n_stars = [m["stars"] for m in months]
        self.best = sorted(range(12), key=lambda i: (months[i]["score"], i))[-1]
        self.order = self._order(months, self.best)     # weakest month first, best month last (a card can change the order of the others)
        glyph = _glyph(sum(n_stars), rnd, GX, GY, GSX, GSY, rashi if self.SIGN is None else self.SIGN)
        # forward schedule: the symbol breaks up, rows launch in rank order
        self.stars, self.row_land, k = [], {}, 0
        for rank, i in enumerate(self.order):
            fin = i == self.best
            t_row = TF if fin else T0 + rank * GAP
            fly, stag = (FLY_F, STAG_F) if fin else (FLY, STAG)
            for s in range(n_stars[i]):
                gx, gy, sid = glyph[k]
                self.stars.append({
                    "k": k, "sid": sid, "row": i, "slot": s, "n": n_stars[i], "rank": rank, "fin": fin,
                    "p0": (gx, gy), "p1": one.slot_xy(i, s), "t0": t_row + s * stag, "fly": fly,
                    "ph": rnd.uniform(0, 6.28), "bend": rnd.uniform(-170, 170)})
                k += 1
            self.row_land[i] = t_row + (n_stars[i] - 1) * stag + fly
        self.t_final = self.row_land[self.best]
        self.t_calm = self.t_final + CALM                         # the finale is over: from here on nothing but the faint dust moves
        self.row_rs, self.row_ra = {}, {}
        if reverse:
            # reverse schedule: slowly back into the symbol, best month first, weakest last (the mirror of the reveal)
            self.t_r0 = self.t_final + HOLD
            for j, i in enumerate(reversed(self.order)):
                fin = i == self.best
                rfly, rstag = (RFLY_F, RSTAG_F) if fin else (RFLY, RSTAG)
                row = [st for st in self.stars if st["row"] == i]
                for st in row:
                    st["trs"] = self.t_r0 + j * RGAP + st["slot"] * rstag
                    st["rfly"] = rfly
                    st["tra"] = st["trs"] + rfly
                self.row_rs[i] = min(st["trs"] for st in row)
                self.row_ra[i] = max(st["tra"] for st in row)
            self.seconds = math.ceil((max(self.row_ra.values()) + SETTLE) * FPS) / FPS      # whole frames, so the loop is exact
        else:
            # owner 2026-12-18: once placed, the stars stay in their ratings until the video ends
            self.t_r0 = math.inf
            for st in self.stars:
                st["trs"] = st["tra"] = math.inf
                st["rfly"] = RFLY
            for i in range(12):
                self.row_rs[i] = self.row_ra[i] = math.inf
            self.seconds = math.ceil((self.t_final + END_HOLD) * FPS) / FPS
        self.shoot = [x for x in SHOOT if x[0] + 0.65 < self.seconds - 0.3]      # no shooting star in the last moments
        # every time-driven wobble fits a whole number of cycles in one loop, so frame(seconds) == frame(0)
        self.ww1, self.ww2, self.wn, self.wg = (self._w(x) for x in (1.3, 1.1, 2.2, 2.3))
        self.wr = 2 * math.pi * max(1, round(0.3 * 5 * self.seconds / (2 * math.pi))) / (5 * self.seconds)   # a star repeats every 72 degrees
        by_k = sorted(self.stars, key=lambda s: s["k"])
        self.pairs = [(a, b) for a, b in zip(by_k, by_k[1:]) if a["sid"] == b["sid"]]
        # ambient layers (all periodic in one loop)
        self.dust = [(rnd.uniform(0, W), rnd.uniform(70, H - 70), rnd.uniform(8, 26), rnd.uniform(30, 70), rnd.uniform(0, 6.28), rnd.uniform(1.6, 3.0)) for _ in range(34)]
        self.twk = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.randint(4, 12), rnd.uniform(0, 6.28)) for _ in range(60)]
        self.sym_c = (GX * SC, (GY + 0.265 * GSY) * SC)
        self.neb = self._nebula(330 * SC, self.th["neb"])
        self._events(rnd)

    # ---- hooks: another card (the Shani transit card) can reuse the whole animation by changing only these three
    def _content(self, rashi: int) -> dict:
        """{"months": [12 rows with "stars" and "score"]}: row i lands on grid row i of the card"""
        return rb.one(rashi)

    def _order(self, months: list, best: int) -> list[int]:
        """launch order of the twelve rows; the best month must stay last (it gets the finale). Default: weakest first."""
        return sorted(range(12), key=lambda i: (months[i]["score"], i))

    def _base_card(self, rashi: int, theme: str) -> Image.Image:
        """the static card without the twelve rows"""
        return one.card(rashi, rows=False, theme=theme)

    def _draw_row(self, d, i: int) -> None:
        """text of grid row i, no stars"""
        one.draw_row(d, self.c, i, stars=False)

    def _backdrop(self, arr: np.ndarray, t: float) -> None:
        """draw something BEHIND the text of the card, into the frame at time t (the Shani card puts a slowly turning Saturn here); nothing by default"""

    def _w(self, rad_per_s: float) -> float:
        """nearest angular frequency to rad_per_s that fits a whole number of cycles in one loop"""
        return 2 * math.pi * max(1, round(rad_per_s * self.seconds / (2 * math.pi))) / self.seconds

    # ---------------------------------------------------------------- static card and schedule
    def _static(self, rashi: int, theme: str = one.THEME) -> np.ndarray:
        """card with every month row, text and band, fully visible from the first frame (no stars on it)"""
        base = self._base_card(rashi, theme).convert("RGBA")
        for i in range(12):
            sheet = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
            self._draw_row(ImageDraw.Draw(sheet, "RGBA"), i)
            y0 = one.Y0 + i * one.ROWH - 6
            crop = sheet.crop((0, y0, CW, y0 + one.ROWH)).resize((W, round(one.ROWH * SC)), Image.LANCZOS)
            base.alpha_composite(crop, (0, round(y0 * SC)))
        return np.asarray(base.convert("RGB"), dtype=np.uint8).copy()

    @staticmethod
    def _nebula(r: float, color) -> np.ndarray:
        d = int(r * 2) | 1
        g = cv2.resize(_GLOW, (d, d), interpolation=cv2.INTER_LINEAR) ** 0.8
        return g[..., None] * np.asarray(color, np.float32)

    def _events(self, rnd: random.Random) -> None:
        """rings, spark bursts (visual) and sound cues, all from the same schedule"""
        self.rings, self.bursts, self.sfx = [], [], []
        sx, sy = self.sym_c[0] / SC, self.sym_c[1] / SC
        self.rings.append((T_PULSE, sx, sy, 20, 300, 0.9, 0.5, 2))
        self.sfx += [(0.0, "sweep"), (T_PULSE, "chime")]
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
        if self.reverse:         # a soft falling whoosh as each row sets off, and a descending line of notes as the rows arrive home
            self.sfx.append((self.t_r0 - 0.05, "rewind"))
            for rank, i in enumerate(self.order):
                self.sfx.append((self.row_rs[i], "whoosh_down"))
                self.sfx.append((self.row_ra[i], "rbell", SCALE[min(rank // 2 + 2, len(SCALE) - 1)], 0.2))
        for ts, _p, _q in self.shoot:
            self.sfx.append((ts, "zip"))
        self.sfx.sort(key=lambda e: e[0])

    @staticmethod
    def _burst(rnd, t, x, y, n, v0, v1, life, g, a, cone, r):
        return {"t": t, "x": x, "y": y, "life": life, "g": g, "a": a, "r": r,
                "ang": [rnd.uniform(*cone) for _ in range(n)], "v": [rnd.uniform(v0, v1) for _ in range(n)]}

    # ---------------------------------------------------------------- one star at time t
    def _flight_xy(self, st, p: float) -> tuple[float, float]:
        """position along the symbol <-> month path, p = 0 at the symbol and 1 at the month (used forwards and in reverse)"""
        e = _ease(p)
        (x0, y0), (x1, y1) = st["p0"], st["p1"]
        mx, my = (x0 + x1) / 2 + st["bend"], (y0 + y1) / 2 - abs(st["bend"]) * 0.4
        x = (1 - e) ** 2 * x0 + 2 * (1 - e) * e * mx + e * e * x1
        y = (1 - e) ** 2 * y0 + 2 * (1 - e) * e * my + e * e * y1
        if st["fin"]:                                            # the best month spirals
            dx, dy = x1 - x0, y1 - y0
            ln = math.hypot(dx, dy) or 1.0
            off = 90 * math.sin(math.pi * e) * math.sin(e * 9 + st["ph"])
            x += -dy / ln * off
            y += dx / ln * off
        return x, y

    @staticmethod
    def _flight_size(st, p: float) -> float:
        e = _ease(p)
        return 14 + 7 * e + (9 * math.sin(math.pi * e) if st["fin"] else 0)

    def _wob(self, st, t: float) -> tuple[float, float]:
        return 2.5 * math.sin(t * self.ww1 + st["ph"]), 2.5 * math.cos(t * self.ww2 + st["ph"])

    def _rev_xy(self, st, t: float) -> tuple[float, float]:
        tau = (t - st["trs"]) / st["rfly"]
        x, y = self._flight_xy(st, 1.0 - tau)
        wx, wy = self._wob(st, t)
        e = _ease(tau)
        return x + wx * e, y + wy * e

    def _state(self, st, t: float):
        """(x, y, size, alpha, rot, mode) on the 1080 canvas"""
        p0, p1, ph, t0, fly = st["p0"], st["p1"], st["ph"], st["t0"], st["fly"]
        spin0 = ph + self.wr * t0
        rot_end = math.ceil((spin0 + 7.5) / STEP) * STEP         # a star spins in flight and lands exactly upright
        if t < t0:                                               # home: the formed symbol, which is also where every loop starts
            wx, wy = self._wob(st, t)
            x, y, size = p0[0] + wx, p0[1] + wy, 14.0
            if t >= T_PULSE:
                size *= 1 + 0.4 * math.exp(-(t - T_PULSE) * 6)
            if t > t0 - 0.2:                                     # telegraph the launch with a little tremble
                k = (t - (t0 - 0.2)) / 0.2
                x += 3.0 * k * math.sin(t * 95 + ph)
                y += 3.0 * k * math.cos(t * 83 + ph)
            if st["fin"] and t > TF - RISER:                     # the last five stars throb while the riser builds
                kk = min(1.0, (t - (TF - RISER)) / RISER)
                size *= 1 + (0.15 + 0.35 * kk) * (0.5 + 0.5 * math.sin(t * (8 + 14 * kk) + ph))
            return x, y, size, 1.0, ph + self.wr * t, "sym"
        p = (t - t0) / fly
        if p < 1.0:                                              # out to the month
            x, y = self._flight_xy(st, p)
            rot = spin0 + (rot_end - spin0) * (1 - (1 - _ease(p)) ** 3)
            return x, y, self._flight_size(st, p), 1.0, rot, "fly"
        if t < st["trs"]:                                        # landed: a steady rating star, it stays put until the video ends
            dt = t - (t0 + fly)
            pop = 1 + (0.6 if st["fin"] else 0.4) * math.exp(-dt / 0.1)
            size = 21 * pop
            tw0, tw1 = self.t_final + 0.35, self.t_final + 2.0    # shimmer wave runs down the ratings once, right after the finale
            if tw0 < t < tw1:
                yw = one.Y0 - 40 + (t - tw0) / 1.3 * (12 * one.ROWH + 80)
                size *= 1 + 0.32 * math.exp(-((p1[1] - yw) / 75) ** 2) * min(1.0, (tw1 - t) / 0.4)
            return p1[0], p1[1], size, 1.0, rot_end, "land"
        tau = (t - st["trs"]) / st["rfly"]                       # (reverse version only)
        if tau < 1.0:                                            # slowly back to the symbol
            e = _ease(tau)
            x, y = self._rev_xy(st, t)
            size = self._flight_size(st, 1.0 - tau)
            rot = rot_end + (ph + self.wr * st["tra"] - rot_end) * e + 3 * math.sin(math.pi * e)
            return x, y, size, 1.0, rot, "rev"
        wx, wy = self._wob(st, t)                                # home again, ready for the loop
        return p0[0] + wx, p0[1] + wy, 14.0 * (1 + 0.25 * math.exp(-(t - st["tra"]) / 0.12)), 1.0, ph + self.wr * t, "sym"

    def _home(self, st, t: float) -> float:
        """how much of the symbol this star currently makes up (0 away, 1 at home), smoothed"""
        if t < st["t0"]:
            return 1.0
        if t < st["t0"] + 0.4:
            return 1 - _ease((t - st["t0"]) / 0.4)
        return _ease((t - (st["tra"] - 0.4)) / 0.4) if t >= st["trs"] else 0.0

    # ---------------------------------------------------------------- frame
    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.static.copy()
        self._backdrop(arr, t)
        G, D = np.zeros_like(arr), np.zeros_like(arr)
        self._sky(G, t)
        S = [(st, self._state(st, t)) for st in self.stars]
        self._lines(D, t)
        self._fx(G, D, t)
        for st, (x, y, size, a, rot, mode) in S:
            if mode == "hidden":                                 # (love card) the star has not appeared yet
                continue
            X, Y, r = x * SC, y * SC, size * SC
            if mode == "sym":
                _stamp(G, X, Y, r * 3.4, GOLD, 0.5 * a)
            elif mode == "fly":
                for j in range(1, 10):                           # comet trail behind the star
                    tj = t - j * 0.03
                    if tj < st["t0"]:
                        break
                    tx, ty = self._flight_xy(st, (tj - st["t0"]) / st["fly"])
                    _stamp(G, tx * SC, ty * SC, r * (1.9 - j * 0.11), WARM, 0.6 * (1 - j / 10) ** 1.3)
                _stamp(G, X, Y, r * 3.8, GOLD, 0.7)
            elif mode == "rev":                                  # softer trail on the way home
                for j in range(1, 10):
                    tj = t - j * 0.03
                    if tj < st["trs"]:
                        break
                    tx, ty = self._rev_xy(st, tj)
                    _stamp(G, tx * SC, ty * SC, r * (1.7 - j * 0.1), WARM, 0.42 * (1 - j / 10) ** 1.3)
                _stamp(G, X, Y, r * 3.2, GOLD, 0.55)
            else:                                                # placed: a steady glow, no breathing
                _stamp(G, X, Y, r * 2.5, GOLD, 0.2 + 0.09 * st["n"] + (0.25 if st["fin"] else 0))
            gl = max(0.0, math.sin(t * self.wg + st["ph"] * 3.1)) ** 14 if mode != "land" else 0.0     # glint: never on a placed star
            if gl > 0.06:
                ln = r * (1.15 + 0.9 * gl)
                _line(D, (X - ln, Y), (X + ln, Y), WHITE, gl)
                _line(D, (X, Y - ln), (X, Y + ln), WHITE, gl)
        arr = cv2.add(cv2.add(arr, G), D)
        for i in range(12):                                      # empty slots appear once a row has landed, and go when it leaves
            a = _ease((t - self.row_land[i]) / 0.45) * (1 - _ease((t - self.row_rs[i]) / 0.4))
            if a > 0:
                for s in range(self.c["months"][i]["stars"], 5):
                    x, y = one.slot_xy(i, s)
                    _blit(arr, self.empty, x * SC, y * SC, 21, a)
        for st, (x, y, size, a, rot, mode) in S:
            if mode == "hidden":
                continue
            _blit(arr, self.fill, x * SC, y * SC, size, a, rot)
        return arr

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))

    # ---------------------------------------------------------------- layers
    def _sky(self, G, t: float) -> None:
        k = sum(self._home(st, t) for st in self.stars) / len(self.stars) * (0.55 + 0.2 * math.sin(t * self.wn))
        if k > 0.01:                                             # soft glow in the theme colour behind the symbol, strongest while it is formed
            h = self.neb.shape[0] // 2
            cx, cy = int(self.sym_c[0]), int(self.sym_c[1])
            x0, y0 = cx - h, cy - h
            X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + 2 * h + 1, W), min(y0 + 2 * h + 1, H)
            roi = G[Y0:Y1, X0:X1]
            roi[...] = np.minimum(roi + self.neb[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * k, 255).astype(np.uint8)
        if self.t_final < t:                                     # warm glow behind the best month: bright at the finale, then a steady soft spotlight
            k = (max(0.0, 1 - (t - self.t_final) / 2.6) * 0.35 + 0.08) * (1 - _ease((t - self.t_r0) / 0.8))
            bx, by = one.slot_xy(self.best, 2)
            _stamp(G, bx * SC, by * SC, 230 * SC, WARM, k)
        w = 2 * math.pi / self.seconds
        for x, y, ax, ay, ph, r in self.dust:                    # slow golden dust floating up and down
            _stamp(G, x + ax * math.sin(2 * w * t + ph * 1.7), y + ay * math.sin(w * t + ph), r, GOLD, 0.2 + 0.15 * math.sin(3 * w * t + ph))
        for x, y, n, ph in self.twk:                             # blinking background stars
            a = max(0.0, math.sin(n * w * t + ph)) ** 3
            if a > 0.05:
                _stamp(G, x, y, 2.6, self.th["tw"], 0.85 * a)
        for ts, p, q in self.shoot:
            dt = t - ts
            if 0 <= dt < 0.55:
                u = dt / 0.55
                for j in range(14):
                    uu = max(0.0, _ease(u) - j * 0.016)
                    x = (p[0] + (q[0] - p[0]) * uu) * SC
                    y = (p[1] + (q[1] - p[1]) * uu) * SC
                    _stamp(G, x, y, 5.0 - j * 0.28, (255, 240, 220), 0.85 * (1 - j / 14) ** 1.4 * (1 - u ** 3))

    def _lines(self, D, t: float) -> None:
        for a, b in self.pairs:
            f = min(1.0, max(0.0, (min(a["t0"], b["t0"]) - 0.06 - t) / 0.2))          # fade out as the first of the pair launches
            g = _ease((t - (max(a["tra"], b["tra"]) - 0.1)) / 0.4)                    # draw in again once both are home
            al = max(f, g)
            if al > 0:
                _line(D, (a["p0"][0] * SC, a["p0"][1] * SC), (b["p0"][0] * SC, b["p0"][1] * SC), GOLD, 0.55 * al)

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


def _whoosh(dur: float = 0.5, vel: float = 0.2, seed: int = 3, down: bool = False) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    sweep = (1200 * t - 900 * t * t / (2 * dur)) if down else (300 * t + 900 * t * t / (2 * dur))      # falling for the reverse, rising otherwise
    return ((_noise(n, seed, 41) * 0.8 + np.sin(2 * np.pi * sweep) * 0.18) * env * vel).astype(np.float32)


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
    """mono cue track; sounds that ring past the end wrap onto the start, so the loop has no gap or cut"""
    n = int(SR * seconds)
    buf = np.zeros(n + 3 * SR, np.float32)

    def put(t, y):
        i = max(0, int(t * SR))
        buf[i:i + len(y)] += y[:max(0, len(buf) - i)]

    for ev in events:
        t, kind = ev[0], ev[1]
        if kind == "ding":
            put(t, _bell(ev[2], ev[3]))
        elif kind == "rbell":
            put(t, _bell(ev[2], ev[3], 1.4))
        elif kind == "whoosh":
            put(t, _whoosh(seed=int(t * 100) % 97))
        elif kind == "whoosh_down":
            put(t, _whoosh(0.45, 0.09, int(t * 100) % 89, down=True))
        elif kind == "rewind":
            put(t, _whoosh(0.8, 0.16, 11, down=True))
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
    tail = buf[n:].copy()
    buf[:len(tail)] += tail
    return buf[:n]


def _music(path: Path, seconds: float) -> np.ndarray:
    """the bed, looped with a crossfade at its own seam, then folded so the end of this clip flows into its start"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)
    xf = int(0.6 * SR)
    P = len(m) - xf
    u = m[:P].copy()
    ramp = np.linspace(0, math.pi / 2, xf)
    u[:xf] = m[:xf] * np.sin(ramp)[:, None] + m[P:P + xf] * np.cos(ramp)[:, None]
    n = int(SR * seconds)
    long = np.tile(u, (int(math.ceil((n + xf) / P)) + 1, 1))[:n + xf]
    out = long[:n].copy()
    out[:xf] = long[:xf] * np.sin(ramp)[:, None] + long[n:n + xf] * np.cos(ramp)[:, None]
    return out


def _mix(events, music: Path, seconds: float, sfx: bool = False) -> np.ndarray:
    """Mahanavi music bed only (at the level the other Mahanavi Shorts use, a hair lower for AAC headroom);
    with sfx=True the synthesized cue track is mixed in as well"""
    bed = _music(music, seconds)
    if not sfx:
        return (bed * 0.9).astype(np.float32)
    mix = (bed * 0.5 + _sfx(events, seconds)[:, None]) * 1.5
    return (0.68 * np.tanh(mix / 0.68)).astype(np.float32)           # soft ceiling at about -3 dB so the AAC encode cannot clip


def _write_wav(path: Path, x: np.ndarray) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


# ---------------------------------------------------------------- render

@contextlib.contextmanager
def _at_width(width: int):
    """draw at another output width (the thumbnail is 1080x1920): everything in this module reads W, H and SC when it draws"""
    global W, H, SC
    old = W, H, SC, one.W, one.H
    W, H = width, round(width * 16 / 9)
    SC = W / CW
    one.W, one.H = W, H
    try:
        yield
    finally:
        W, H, SC = old[:3]
        one.W, one.H = old[3:]


def _make_scene(rashi: int, theme: str, reverse: bool = False, cls: type | None = None) -> "Scene":
    """cls if given; otherwise the rashi's ruling-planet scene (rashi_business_planet) when it is switched on for this rashi, else the plain Scene.
    The planet is decoration: if it cannot be imported or built the Short is rendered without it instead of failing."""
    if cls is not None:
        return cls(rashi, theme, reverse)
    pick: type = Scene
    try:
        from mahanavi.video import rashi_business_planet as bp
        pick = bp.scene_class(rashi)
    except Exception as exc:  # noqa: BLE001
        print(f"WARNING: the planet background is unavailable ({type(exc).__name__}: {str(exc)[:160]}); rendering without it", file=sys.stderr)
    if pick is Scene:
        return Scene(rashi, theme, reverse)
    try:
        sc = pick(rashi, theme, reverse)
    except Exception as exc:  # noqa: BLE001
        print(f"WARNING: the planet background failed ({type(exc).__name__}: {str(exc)[:160]}); rendering without it", file=sys.stderr)
        return Scene(rashi, theme, reverse)
    print(f"Planet background: {sc.kind} (rashi {rashi}, ruling planet {rb.LORD[rashi]})")
    return sc


def thumbnail(rashi: int, out: Path, theme: str = one.THEME, width: int = 1080, cls: type | None = None) -> Path:
    """cover image for the Short (owner 2026-12-18): the finished card with every star placed in its rating, 1080x1920.
    JPEG, full colour resolution, far below YouTube's 2 MB limit for thumbnails."""
    with _at_width(width):
        sc = _make_scene(rashi, theme, False, cls)
        img = sc.frame(sc.seconds - 0.05).convert("RGB")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=93, subsampling=0, optimize=True)
    return out


def render(rashi: int, out: Path, music: Path | None = None, still_t: float | None = None, still: Path | None = None, sfx: bool = False,
           theme: str = one.THEME, reverse: bool = False, cls: type | None = None) -> Path:
    sc = _make_scene(rashi, theme, reverse, cls)
    if still is not None:
        sc.frame(still_t or 0.0).save(still)
        return still
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    _write_wav(wav, _mix(sc.sfx, music, sc.seconds, sfx))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav), "-map", "0:v", "-map", "1:a", "-t", f"{sc.seconds:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(round(sc.seconds * FPS))):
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
    ap.add_argument("--sfx", action="store_true", help="also mix the synthesized dings and whooshes (off by default: music only)")
    ap.add_argument("--theme", choices=sorted(one.THEMES), default=one.THEME, help="background colours")
    ap.add_argument("--reverse", action="store_true", help="the older loop version: after the hold the stars drift back into the symbol")
    ap.add_argument("--thumb", type=Path, default=None, help="write the 1080x1920 thumbnail (every star placed) instead of the video")
    ap.add_argument("--planet", action="store_true", help="force the ruling-planet background (the default for rashis 1 to 11)")
    ap.add_argument("--no-planet", action="store_true", help="force the plain card without a planet")
    a = ap.parse_args(argv)
    cls = None
    if a.planet or a.no_planet:
        from mahanavi.video import rashi_business_planet as bp
        cls = bp.PlanetScene if a.planet else Scene
    if a.thumb:
        print(thumbnail(a.rashi, a.thumb, a.theme, cls=cls))
        return
    print(render(a.rashi, a.out, still_t=a.frame, still=a.still, sfx=a.sfx, theme=a.theme, reverse=a.reverse, cls=cls))


if __name__ == "__main__":
    # `python -m` would load this file a second time, as __main__, and the planet scene (which imports this module by its package name) would then
    # subclass and patch another copy of Scene, W, H and SC: the 1080-wide thumbnail came out with the rows and the planet at video size.
    # Running through the importable module keeps a single copy.
    from mahanavi.video import rashi_business_anim as _canonical
    _canonical.main()
