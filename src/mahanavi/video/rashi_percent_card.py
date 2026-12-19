"""One Short per rashi: 2027 love, money and health as a percentage out of 100 (a viewer's request, 19 Dec 2026). SAMPLE for the owner's review; nothing here posts.

Background (owner 2026-12-19 22:56): black space with a faint nebula, two galaxies, a star field, twinkling stars and four comets with tails drifting slowly.
Look: three glass tubes that fill with glossy liquid. Owner 2026-12-19 22:35 "make it more satisfying", 22:37 "don't add other sounds": so the sound stays the Mahanavi music
bed alone, and the satisfaction is in the motion, timed to that music:
  * the three bars land on three consecutive beats of the bed (DONE); the glows breathe with its beats afterwards (BEATS, measured on the 11 s mix; a test checks them)
  * every bar is a spring (starts gently, overshoots about 5 %, settles); the number counts exactly with the bar
  * a landing "pops": the number slams to 128 % and settles, a star flare, a ripple and a spray of sparkles at the head, the glass rim and the liquid flash,
    and the word for the level (అద్భుతం, బాగుంది ...) appears only then, so the result is not given away before the bar has moved
  * while filling: a glowing leading edge and a trail of sparkles; bubbles rise in the finished liquid; a shine wave runs over the three bars (twice)
  * the blocks slide in on the beat, the months and the foot line rise in on later beats, twinkling stars and slow comets drift in the background
30 frames a second. Black space (galaxies, comets), no planet, nothing readable near the Shorts buttons.

    python -m mahanavi.video.rashi_percent_card --rashi 0 --out out/pct_mesha.mp4 --thumb out/pct_mesha.jpg
    python -m mahanavi.video.rashi_percent_card --rashi 0 --thumb out/f.jpg --at 2.1       (a still of any moment)
    python -m mahanavi.video.rashi_percent_card --all-thumbs out/pct       (twelve cover images)
"""
from __future__ import annotations

import argparse
import math
import random
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_percent as RP
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_short as base
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_wheel_card import _premul_resize
from mahanavi.video.rashi_year_short import CH, CW

THEME = "blue"                      # only its note colour is used now (the background is space)
FPS = 30
SECONDS = 11.0
GOLD, WHITE = (255, 214, 92), (255, 255, 255)
COLORS = {"love": (255, 112, 164), "money": (255, 206, 70), "health": (98, 226, 148)}
BLOCK_Y = (330, 640, 950)            # top of the love, money and health blocks (card units, 1080 x 1920)
BAR_X0, BAR_X1, BAR_H = 70, 940, 74  # the tube stays left of the Shorts buttons
BAR_DY = 140                         # tube top below the block top
FILL_IN = 6                          # the liquid sits this far inside the glass
LEVEL_DY = 232
TEXT_W = 2 * (BAR_X1 - CW // 2)      # widest centred line: its right end stays at x 940, clear of the buttons (right side, below y 1000)
RIGHT_ZONE_X, RIGHT_ZONE_Y = 940, 1000

# --- timing, all in seconds of the clip. BEATS: the attacks of the Mahanavi bed (assets/music/alert_bgm.mp3) in the clip's own 11 s mix, measured with beats_in()
BEATS = (1.355, 1.985, 2.616, 3.257, 3.878, 4.505, 5.037, 5.509, 5.979, 6.301, 6.930, 7.562, 8.203, 8.824, 9.451)
T_CROSS = 1.10                       # a bar needs this long from its start to first reach its percentage
DONE = BEATS[1:4]                    # the three bars land on three consecutive beats
START = tuple(d - T_CROSS for d in DONE)
LAND = (0.563, 1.051, BEATS[0])      # the blocks reach their place on attacks of the music
SLIDE = 0.42
T_MONTHS, T_FOOT = BEATS[4], BEATS[5]
WAVES = (BEATS[4], BEATS[12])        # a shine wave runs over the bars (3.878 and 8.203 s)
WAVE_LAG, WAVE_LEN = 0.14, 0.95
THUMB_T = 6.0
STATIC = True        # owner 2026-12-19 23:29: one still card (bars full, exact values), the video is that card held for the whole clip

ZETA = 0.70                          # the bar: a spring with this damping (overshoot about 4.6 %); the first crossing of 1 is always at x = 1
X_END = 2.8


def _smooth(v):
    v = np.clip(v, 0.0, 1.0)
    return v * v * (3.0 - 2.0 * v)


def _s(v: float) -> float:
    v = min(1.0, max(0.0, v))
    return v * v * (3.0 - 2.0 * v)


def _spring_raw(x: float, zeta: float = ZETA) -> float:
    wd = math.pi - math.acos(zeta)
    wn = wd / math.sqrt(1 - zeta ** 2)
    k = zeta / math.sqrt(1 - zeta ** 2)
    return 1.0 - math.exp(-zeta * wn * x) * (math.cos(wd * x) + k * math.sin(wd * x))




def spring(x: float, zeta: float = ZETA) -> float:
    """0 -> 1 like a spring let go: starts gently, first reaches 1 at x = 1, overshoots a little, settles for good by X_END"""
    if x <= 0.0:
        return 0.0
    if x >= X_END:
        return 1.0
    return _spring_raw(x, zeta) + (1.0 - _spring_raw(X_END, zeta)) * _s((x - 1.6) / (X_END - 1.6))


def pop(since: float) -> float:
    """scale of the number around its landing: slams to 1.28 on the beat, undershoots, settles"""
    if since < -0.05:
        return 1.0
    if since < 0.0:
        return 1.0 + 0.28 * _s((since + 0.05) / 0.05)
    return 1.0 + 0.28 * math.exp(-since / 0.12) * math.cos(2 * math.pi * since / 0.32)


def beats_in(audio: np.ndarray, sr: int) -> list[float]:
    """attack times (s) in a mono signal: the steepest rise of a short, high-passed energy envelope near each onset (used for BEATS and its test)"""
    y = np.diff(audio.astype(np.float64), n=2)
    win = max(1, int(0.004 * sr))
    env = np.sqrt(np.convolve(y * y, np.ones(win) / win, mode="same"))
    env = np.convolve(env, np.ones(win) / win, mode="same")
    d = np.diff(env, prepend=env[0])
    thr = np.percentile(d, 99.0)
    span = int(0.05 * sr)
    out: list[float] = []
    for i in range(int(0.05 * sr), len(d) - 1):
        if d[i] > thr * 0.55 and d[i] == d[max(0, i - span):i + span].max():
            t = i / sr
            if not out or t - out[-1] > 0.2:
                out.append(round(t, 3))
    return out


# ------------------------------------------------------------------ black space with galaxies and slow comets (owner 2026-12-19 22:56)
BACKGROUND = "space"


def _fbm(rng, h: int, w: int, octaves=(6, 12, 24, 48), weights=(0.5, 0.3, 0.15, 0.08)) -> np.ndarray:
    """smooth cloud noise 0..1 of shape (h, w)"""
    out = np.zeros((h, w), np.float32)
    for k, wt in zip(octaves, weights):
        n = rng.random((max(2, h // k), max(2, w // k))).astype(np.float32)
        out += wt * cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)
    out -= out.min()
    return out / max(out.max(), 1e-6)


def _galaxy(rng, S: int, tilt: float, squash: float, arms: float = 2.0, twist: float = 6.5) -> np.ndarray:
    """an S x S spiral galaxy (float RGB 0..1): warm bulge, blue-violet arms, clumps and a sprinkle of stars"""
    ys, xs = np.mgrid[0:S, 0:S].astype(np.float32)
    x, y = (xs - S / 2) / (S / 2), (ys - S / 2) / (S / 2)
    c, sn = math.cos(tilt), math.sin(tilt)
    xr, yr = x * c + y * sn, (-x * sn + y * c) / squash
    r = np.sqrt(xr * xr + yr * yr) + 1e-4
    th = np.arctan2(yr, xr)
    arm = 0.5 + 0.5 * np.cos(arms * (th - twist * np.log(r + 0.08)))
    disc = np.exp(-r / 0.30) * (0.25 + 1.1 * arm ** 2)
    bulge = 1.6 * np.exp(-((r / 0.10) ** 2)) + 0.5 * np.exp(-((r / 0.22) ** 2))
    clump = 0.55 + 0.9 * _fbm(rng, S, S, (4, 8, 16), (0.5, 0.3, 0.2))
    dens = (disc * clump + bulge) * np.clip(1.15 - r, 0, 1)
    warm = np.clip(bulge / (bulge + disc + 1e-4), 0, 1)[..., None]
    cool = np.array([0.42, 0.52, 1.0], np.float32)
    hot = np.array([1.0, 0.86, 0.62], np.float32)
    col = cool * (1 - warm) + hot * warm
    img = col * dens[..., None]
    pts = rng.random((S, S)) < (dens * 0.012)                                   # stars inside the galaxy
    img += cv2.GaussianBlur(pts.astype(np.float32), (0, 0), 0.8)[..., None] * 9.0
    return np.clip(img, 0, 1.6)


def space_background(W: int, H: int) -> Image.Image:
    """black space: a faint nebula, two galaxies (the big one low on the left, a small one top right), a field of stars; deterministic"""
    rng = np.random.default_rng(2027)
    img = np.zeros((H, W, 3), np.float32)
    n1, n2 = _fbm(rng, H, W), _fbm(rng, H, W)
    neb = np.clip(n1 - 0.52, 0, 1) ** 1.6
    img += neb[..., None] * np.array([0.30, 0.10, 0.50], np.float32) * 0.9
    img += (np.clip(n2 - 0.58, 0, 1) ** 1.8)[..., None] * np.array([0.05, 0.22, 0.42], np.float32) * 0.9

    def put(g: np.ndarray, cx: float, cy: float, gain: float) -> None:
        S = g.shape[0]
        x0, y0 = int(cx - S / 2), int(cy - S / 2)
        a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0 + S), min(H, y0 + S)
        if a1 > a0 and b1 > b0:
            img[b0:b1, a0:a1] += g[b0 - y0:b1 - y0, a0 - x0:a1 - x0] * gain

    put(_galaxy(rng, int(1.05 * W), -0.45, 0.42), 0.30 * W, 0.865 * H, 0.50)
    put(_galaxy(rng, int(0.46 * W), 0.6, 0.55, arms=2.0, twist=5.5), 0.86 * W, 0.115 * H, 0.46)
    n = int(W * H / 1500)                                                          # the star field: many faint, a few bright
    xs, ys = rng.integers(0, W, n), rng.integers(0, H, n)
    br = rng.random(n) ** 5.0
    st = np.zeros((H, W, 3), np.float32)
    tint = rng.random(n)
    for k in range(3):
        st[ys, xs, k] = br * (0.45 + 0.55 * np.where(tint < 0.2, [1.0, 0.8, 0.6][k], np.where(tint > 0.8, [0.7, 0.85, 1.0][k], 1.0)))
    img += cv2.GaussianBlur(st, (0, 0), 0.9) * 3.2
    big = br > 0.8
    bs = np.zeros((H, W, 3), np.float32)
    bs[ys[big], xs[big]] = 1.0
    img += cv2.GaussianBlur(bs, (0, 0), 1.6) * 5.0
    return Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), "RGB").convert("RGBA")


def comet_sprite(L: float, r: float, dirx: float, diry: float) -> tuple[np.ndarray, int, int]:
    """a comet whose head is at the sprite's anchor and whose tail trails opposite to (dirx, diry): float RGB 0..1, plus the anchor (ax, ay) inside the sprite"""
    pad = int(8.0 * r) + 4
    ex, ey = -dirx * L, -diry * L
    x0, x1 = int(min(0, ex) - pad), int(max(0, ex) + pad)
    y0, y1 = int(min(0, ey) - pad), int(max(0, ey) + pad)
    xs = np.arange(x0, x1, dtype=np.float32)[None, :]
    ys = np.arange(y0, y1, dtype=np.float32)[:, None]
    s = -(xs * dirx + ys * diry)                                                  # distance back along the tail
    d = xs * (-diry) + ys * dirx                                                  # distance across it
    u = np.clip(s / L, 0, 1)
    wid = r * 1.5 * (1.0 - 0.80 * u) + 1.2
    dust = np.exp(-(s / (L * 0.38))) * np.exp(-((d / wid) ** 2)) * (s > 0)
    curve = 0.10 * L * u * u                                                      # the bluish ion tail bends a little
    ion = np.exp(-(s / (L * 0.55))) * np.exp(-(((d - curve) / (wid * 0.55)) ** 2)) * (s > 0) * 0.8
    dist = np.sqrt(xs * xs + ys * ys)
    head = np.exp(-((dist / r) ** 2)) + 0.35 * np.exp(-((dist / (3.2 * r)) ** 2))
    warm, blue = np.array([1.0, 0.93, 0.78], np.float32), np.array([0.45, 0.68, 1.0], np.float32)
    col = (dust[..., None] * (warm * (1 - u[..., None]) + blue * u[..., None]) * 0.95 + ion[..., None] * blue
           + head[..., None] * np.array([1.0, 0.98, 0.95], np.float32) * 1.1)
    return np.clip(col, 0, 1.4).astype(np.float32), -x0, -y0


# (start x, start y) in card units, direction, speed in card units per second, tail length, head radius: slow motion across the whole clip
COMETS = (((960, 330), (-0.86, 0.51), 62, 470, 7.5), ((60, 1130), (0.95, -0.31), 54, 400, 6.0),
          ((900, 1560), (-0.72, -0.69), 48, 340, 5.0), ((250, 120), (0.42, 0.91), 70, 420, 6.5))


def capsule(h: int, w: int, inset: float = 0.0) -> np.ndarray:
    """anti-aliased pill mask (h, w), 0..1; `inset` shrinks it evenly"""
    r = h / 2.0
    ys = (np.arange(h, dtype=np.float32) + 0.5)[:, None]
    xs = (np.arange(w, dtype=np.float32) + 0.5)[None, :]
    cx = np.clip(xs, r, max(r, w - r))
    d = np.sqrt((xs - cx) ** 2 + (ys - r) ** 2)
    return np.clip(r - inset - d + 0.5, 0.0, 1.0)


def glass_track(w: int, h: int) -> Image.Image:
    """the empty glass tube (card units): dark inner shadow on top, light at the bottom, a bright rim and a soft reflection line"""
    ss = 3
    W, H = w * ss, h * ss
    m = capsule(H, W)
    inner = capsule(H, W, inset=2.6 * ss)
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
    xs = (np.arange(W, dtype=np.float32) + 0.5)[None, :, None]
    top = np.array([4, 14, 70, 170], np.float32)
    bot = np.array([175, 205, 255, 70], np.float32)
    px = top[None, None, :] + (bot - top)[None, None, :] * yy ** 1.5
    px = np.repeat(px, W, axis=1)
    rim = (m - inner)[..., None]
    rim_a = (150.0 - 70.0 * yy)
    px[..., :3] = px[..., :3] * (1 - rim) + 255.0 * rim
    px[..., 3:] = px[..., 3:] * (1 - rim) + rim_a * rim
    r = H / 2.0
    fade = _smooth((xs - 0.9 * r) / (1.0 * r)) * _smooth(((W - 0.9 * r) - xs) / (1.0 * r))
    line = 0.42 * np.exp(-(((yy - 0.20) / 0.05) ** 2)) * fade
    px[..., :3] = px[..., :3] + (255.0 - px[..., :3]) * line
    px[..., 3:] = np.maximum(px[..., 3:], 255.0 * line * 0.9)
    px[..., 3] = px[..., 3] * m
    return Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), "RGBA").convert("RGBa").resize((w, h), Image.LANCZOS).convert("RGBA")


def _canvas(w: int, h: int):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img, "RGBA")


def layers(d: dict) -> dict:
    """everything the card is made of, in card units (1080 x 1920): {name: (x, y, RGBA image)}; lists for the three blocks"""
    out: dict = {}
    img, g = _canvas(CW, CH)
    for line, col, mx, y in ((f"{d['disp']} రాశి {d['year']}", GOLD, 84, 56), (RP.CARD_HEAD, WHITE, 58, 152)):
        size = mx
        while size > 36 and g.textlength(line, font=tf(size, "Black")) > CW - 90:
            size -= 1
        g.text(((CW - g.textlength(line, font=tf(size, "Black"))) / 2, y), line, font=tf(size, "Black"), fill=col)
    l1, l2 = lines_for("rashi_business")
    size = 52
    while size > 30 and max(g.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        g.text(((CW - g.textlength(ln, font=fr)) / 2, 1462 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(26, "Medium")
    g.text(((CW - g.textlength(RP.DISCLAIMER_CARD, font=fd)) / 2, 1612), RP.DISCLAIMER_CARD, font=fd, fill=one.THEMES[THEME]["note"])
    out["base"] = (0, 0, img)
    img, g = _canvas(CW, 90)
    size = 52
    while size > 36 and g.textlength(RP.CARD_ASK, font=tf(size, "Black")) > CW - 90:
        size -= 1
    g.text(((CW - g.textlength(RP.CARD_ASK, font=tf(size, "Black"))) / 2, 0), RP.CARD_ASK, font=tf(size, "Black"), fill=GOLD)
    out["ask"] = (0, 236, img)
    track = glass_track(BAR_X1 - BAR_X0, BAR_H)
    out["tube"] = [(BAR_X0, y + BAR_DY, track) for y in BLOCK_Y]
    out["label"], out["level"] = [], []
    for row, y in zip(d["rows"], BLOCK_Y):
        img, g = _canvas(430, 130)
        g.text((0, 0), row["te"], font=tf(76, "Black"), fill=WHITE)
        out["label"].append((BAR_X0, y, img))
        img, g = _canvas(700, 70)
        lv = row["level"]
        g.text((6, 0), lv, font=base._fit(g, lv, 44, "Bold", 640), fill=COLORS[row["area"]])           # noqa: SLF001
        out["level"].append((BAR_X0, y + LEVEL_DY, img))
    img, g = _canvas(CW, 100)
    m = f"మంచి నెలలు: {d['months_te']}"
    fm = base._fit(g, m, 58, "Black", TEXT_W)                                                        # noqa: SLF001
    g.text(((CW - g.textlength(m, font=fm)) / 2, 0), m, font=fm, fill=GOLD)
    out["months"] = (0, 1278, img)
    img, g = _canvas(CW, 120)
    f = d["foot"]
    ff = base._fit(g, f, 76, "Black", TEXT_W)                                                        # noqa: SLF001
    g.text(((CW - g.textlength(f, font=ff)) / 2, 0), f, font=ff, fill=WHITE)
    out["foot"] = (0, 1352, img)
    return out


def add_dot(arr: np.ndarray, x: float, y: float, r: float, rgb, a: float) -> None:
    """soft round light added onto arr (uint8 RGB) in place"""
    if a <= 0.003 or r <= 0.2:
        return
    R = int(math.ceil(2.4 * r)) + 1
    xi, yi = int(x), int(y)
    cx0, cy0 = max(0, xi - R), max(0, yi - R)
    cx1, cy1 = min(arr.shape[1], xi + R + 1), min(arr.shape[0], yi + R + 1)
    if cx1 <= cx0 or cy1 <= cy0:
        return
    xs = np.arange(cx0, cx1, dtype=np.float32)[None, :] - x
    ys = np.arange(cy0, cy1, dtype=np.float32)[:, None] - y
    g = np.exp(-(xs * xs + ys * ys) / (r * r)) * a
    roi = arr[cy0:cy1, cx0:cx1].astype(np.float32) + g[..., None] * np.asarray(rgb, np.float32)
    arr[cy0:cy1, cx0:cx1] = np.clip(roi, 0, 255).astype(np.uint8)


def add_flare(arr: np.ndarray, cx: float, cy: float, L: float, V: float, th: float, k: float, rgb) -> None:
    """a four-point star: a long horizontal and a shorter vertical streak with a bright core"""
    if k <= 0.003:
        return
    x0, y0 = max(0, int(cx - L)), max(0, int(cy - V))
    x1, y1 = min(arr.shape[1], int(cx + L) + 1), min(arr.shape[0], int(cy + V) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    xs = np.arange(x0, x1, dtype=np.float32)[None, :] - cx
    ys = np.arange(y0, y1, dtype=np.float32)[:, None] - cy
    horiz = np.exp(-((ys / th) ** 2)) * np.exp(-np.abs(xs) / (L * 0.33))
    vert = np.exp(-((xs / th) ** 2)) * np.exp(-np.abs(ys) / (V * 0.33))
    core = np.exp(-((xs * xs + ys * ys) / ((3.2 * th) ** 2)))
    f = np.clip(0.95 * horiz + 0.75 * vert + 1.0 * core, 0, 1.3) * k
    roi = arr[y0:y1, x0:x1].astype(np.float32) + f[..., None] * np.asarray(rgb, np.float32)
    arr[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)


def add_ring(arr: np.ndarray, cx: float, cy: float, r: float, th: float, a: float, rgb=(255, 255, 255)) -> None:
    """a thin ring of light (the ripple that leaves a landing)"""
    if a <= 0.003:
        return
    R = r + 3 * th + 2
    x0, y0 = max(0, int(cx - R)), max(0, int(cy - R))
    x1, y1 = min(arr.shape[1], int(cx + R) + 1), min(arr.shape[0], int(cy + R) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    xs = np.arange(x0, x1, dtype=np.float32)[None, :] - cx
    ys = np.arange(y0, y1, dtype=np.float32)[:, None] - cy
    dist = np.sqrt(xs * xs + ys * ys)
    g = np.exp(-(((dist - r) / th) ** 2)) * a
    roi = arr[y0:y1, x0:x1].astype(np.float32) + g[..., None] * np.asarray(rgb, np.float32)
    arr[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)


def draw_bar(arr: np.ndarray, x0: int, y0: int, h: int, w: int, col, sc: float, head: float = 0.0, glint: float | None = None,
             flash: float = 0.0, glow: float = 1.0, bubbles: list | None = None) -> None:
    """glossy liquid of width w and height h with its left end at (x0, y0), composited into arr (uint8 RGB) in place.
    head: strength (0..1) of the glow at the leading edge; glint: x position (px from the bar's left) of a light glint, or None;
    flash: 0..1 brightening of the whole liquid; glow: gain of the coloured halo; bubbles: [(x, y, r, a)] in the liquid's own pixels"""
    if w < 6:
        return
    H, Wf = arr.shape[:2]
    c = np.array(col, np.float32)
    white = np.float32(255.0)
    R = 1.1 * h
    pad = int(round(max(30 * sc, 2.5 * R)))
    gx0, gy0 = max(0, x0 - pad), max(0, y0 - pad)
    gx1, gy1 = min(Wf, x0 + w + pad), min(H, y0 + h + pad)
    reg = arr[gy0:gy1, gx0:gx1].astype(np.float32)
    ox, oy = x0 - gx0, y0 - gy0
    outer = capsule(h, w)
    inner = capsule(h, w, inset=max(1.2, 2.2 * sc))
    m = np.zeros(reg.shape[:2], np.float32)
    m[oy:oy + h, ox:ox + w] = outer
    halo = cv2.GaussianBlur(m, (0, 0), 9.0 * sc)
    reg += c * (0.55 * glow * halo)[..., None]
    yy = ((np.arange(h, dtype=np.float32) + 0.5) / h)[:, None, None]
    xs = (np.arange(w, dtype=np.float32) + 0.5)[None, :, None]
    top = c + (white - c) * 0.34
    bot = c * 0.76
    body = np.where(yy < 0.5, top + (c - top) * (yy / 0.5), c + (bot - c) * ((yy - 0.5) / 0.5))
    body = body + (white - body) * ((np.clip((yy - 0.80) / 0.20, 0, 1) ** 2) * 0.35)
    body = body * (0.90 + 0.10 * np.clip(xs / w, 0, 1))
    r = h / 2.0
    fade = _smooth((xs - 0.8 * r) / (0.9 * r)) * _smooth(((w - 0.8 * r) - xs) / (0.9 * r))
    img = body + (white - body) * (0.70 * np.exp(-(((yy - 0.25) / 0.09) ** 2)) * fade)
    if bubbles:
        bm = np.zeros((h, w), np.float32)
        for bx, by, br, ba in bubbles:
            if bx - br < 3 or bx + br > w - 3 or ba <= 0.01:
                continue
            xa, xb = int(bx - br - 3), int(bx + br + 4)
            ya, yb = max(0, int(by - br - 3)), min(h, int(by + br + 4))
            if yb <= ya:
                continue
            gx = np.arange(xa, xb, dtype=np.float32)[None, :]
            gy = np.arange(ya, yb, dtype=np.float32)[:, None]
            dd = np.sqrt((gx - bx) ** 2 + (gy - by) ** 2)
            spec = np.exp(-(((gx - bx + 0.38 * br) ** 2 + (gy - by + 0.38 * br) ** 2) / ((0.36 * br) ** 2))) * 0.8
            val = np.exp(-(((dd - br) / 0.8) ** 2)) * 0.55 + (dd < br) * 0.10 + spec
            bm[ya:yb, xa:xb] = np.maximum(bm[ya:yb, xa:xb], np.clip(val, 0, 1) * ba)
        img = img + (white - img) * bm[..., None]
    if glint is not None:
        rows = (np.arange(h, dtype=np.float32) - h / 2)[:, None, None]
        dx = xs - glint - 0.9 * rows
        img = img + (white - img) * (0.42 * np.exp(-((dx / (24 * sc)) ** 2)))
    if flash > 0.0:
        img = img + (white - img) * (0.36 * flash)
    edge = c * 0.45
    rgb = edge * (outer - inner)[..., None] + img * inner[..., None]
    a = (outer * 0.96)[..., None]
    sub = reg[oy:oy + h, ox:ox + w]
    reg[oy:oy + h, ox:ox + w] = sub * (1.0 - a) + rgb * 0.96
    if head > 0.0:
        yg, xg = np.mgrid[0:reg.shape[0], 0:reg.shape[1]].astype(np.float32)
        g = np.exp(-(((xg - (ox + w - r)) ** 2 + (yg - (oy + r)) ** 2) / (R * R)))
        reg += (c + (white - c) * 0.6) * (0.50 * head * g)[..., None]
    arr[gy0:gy1, gx0:gx1] = np.clip(reg, 0, 255).astype(np.uint8)


class PercentScene:
    """one rashi card; same constructor as the other card scenes"""
    sfx: list = []                                           # music only: no sound effects (owner 2026-12-19 22:37)

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.theme = THEME
        self.d = RP.build(rashi)
        self.seconds = SECONDS
        sc = A.SC
        self.sc = sc
        self.W, self.H = A.W, A.H
        size = (self.W, self.H)
        self.L = layers(self.d)
        bg = space_background(self.W, self.H)
        bg.alpha_composite(_premul_resize(self.L["base"][2], size))
        self.static = np.asarray(bg.convert("RGB")).copy()

        def patch(item):
            x, y, im = item
            w, h = max(1, round(im.width * sc)), max(1, round(im.height * sc))
            return round(x * sc), round(y * sc), np.asarray(_premul_resize(im, (w, h)))

        self.ask = patch(self.L["ask"])
        self.tube = [patch(i) for i in self.L["tube"]]
        self.label = [patch(i) for i in self.L["label"]]
        self.level = [patch(i) for i in self.L["level"]]
        self.months = patch(self.L["months"])
        self.foot = patch(self.L["foot"])
        self.h = max(4, round((BAR_H - 2 * FILL_IN) * sc))
        self.x0 = round((BAR_X0 + FILL_IN) * sc)
        self.max_w = round((BAR_X1 - BAR_X0 - 2 * FILL_IN) * sc)
        self.y0 = [round((y + BAR_DY + FILL_IN) * sc) for y in BLOCK_Y]
        tw, th = self.tube[0][2].shape[1], self.tube[0][2].shape[0]
        self.rim = np.clip(capsule(th, tw) - capsule(th, tw, inset=max(2.0, 3.4 * sc)), 0, 1)       # the glass rim, lit when a bar lands
        self.fnt_pc = tf(max(8, round(70 * sc)), "Black")
        self.num_size = max(8, round(132 * sc))
        self.num_base = [round((y - 18) * sc) + tf(self.num_size, "Black").getmetrics()[0] for y in BLOCK_Y]
        self.pc_base = [round((y + 62) * sc) + self.fnt_pc.getmetrics()[0] for y in BLOCK_Y]
        self.right = round(BAR_X1 * sc)
        self.best = max(range(3), key=lambda k: (self.d["rows"][k]["pct"], -k))            # the strongest area lands with a bigger flare and spray
        self.pc_w = ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength("%", font=self.fnt_pc)
        # deterministic particles, bubbles and dust (the same frame twice is the same picture)
        self.trail, self.burst, self.bub = [], [], []
        for i in range(3):
            rng = random.Random(7000 + 31 * rashi + i)
            self.trail.append([(0.06 + 0.92 * rng.random(), 0.12 + 0.76 * rng.random(), rng.uniform(-34, 10), rng.uniform(-70, 22), rng.uniform(0.35, 0.8),
                                rng.uniform(2.2, 4.6), rng.random()) for _ in range(38)])
            self.burst.append([(rng.uniform(0, 2 * math.pi), rng.uniform(180, 520), rng.uniform(0.55, 1.0), rng.uniform(2.8, 5.8), rng.random()) for _ in range(26)])
            self.bub.append([(0.05 + 0.9 * rng.random(), rng.random(), rng.uniform(0.2, 0.46), rng.uniform(1.7, 3.5), rng.uniform(0.6, 2.2), rng.uniform(0.7, 2.0),
                              rng.random() * 6.3) for _ in range(11)])
        rng = random.Random(4242)
        self.twinkle = [(rng.random(), rng.random(), rng.uniform(1.0, 2.2), rng.uniform(0.35, 0.8), rng.random() * 6.3, rng.uniform(0.8, 2.2)) for _ in range(34)]
        self.comets = []
        for (x, y), (dx, dy), spd, L, rr in COMETS:
            n = math.hypot(dx, dy)
            spr, ax, ay = comet_sprite(L * sc, rr * sc, dx / n, dy / n)
            self.comets.append((x * sc, y * sc, dx / n * spd * sc, dy / n * spd * sc, spr, ax, ay))
        if STATIC:
            self.comets, self.twinkle = [], []

    # ----- timing helpers (public so the tests can see them)
    def start(self, i: int) -> float:
        return START[i]

    def y_of(self, i: int, t: float) -> float:
        """spring position of bar i, 0 .. about 1.046 .. 1"""
        return spring((t - START[i]) / T_CROSS)

    def progress(self, i: int, t: float) -> float:
        """how much of the percentage has been counted (0..1): the number follows the bar exactly"""
        return min(1.0, self.y_of(i, t))

    def bar_w(self, i: int, t: float) -> int:
        return min(self.max_w, round(self.max_w * self.d["rows"][i]["pct"] / 100.0 * self.y_of(i, t)))

    @staticmethod
    def beat_pulse(t: float) -> float:
        """1 on a beat of the music, fading away in about 0.25 s"""
        last = max((b for b in BEATS if b <= t), default=None)
        return 0.0 if last is None else math.exp(-(t - last) / 0.2)

    # ----- drawing
    def _blit(self, arr: np.ndarray, item, dx: float = 0.0, dy: float = 0.0, k: float = 1.0) -> None:
        x, y, p = item
        x, y = x + round(dx), y + round(dy)
        h, w = p.shape[:2]
        x0, y0, x1, y1 = max(0, x), max(0, y), min(arr.shape[1], x + w), min(arr.shape[0], y + h)
        if x1 <= x0 or y1 <= y0 or k <= 0:
            return
        q = p[y0 - y:y1 - y, x0 - x:x1 - x]
        a = (q[..., 3:4].astype(np.float32) / 255.0) * min(1.0, k)
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi * (1 - a) + q[..., :3].astype(np.float32) * a, 0, 255).astype(np.uint8)

    def frame_arr(self, t: float, still: bool = False) -> np.ndarray:
        sc = self.sc
        arr = self.static.copy()
        pulse = 0.0 if still else self.beat_pulse(t) * _s((t - BEATS[5]) / 0.6)             # the lights breathe with the music once everything has landed
        # slow comets and twinkling stars, behind everything
        for cx, cy, vx, vy, spr, ax, ay in self.comets:
            px, py = int(cx + vx * t) - ax, int(cy + vy * t) - ay
            x0, y0, x1, y1 = max(0, px), max(0, py), min(self.W, px + spr.shape[1]), min(self.H, py + spr.shape[0])
            if x1 > x0 and y1 > y0:
                roi = arr[y0:y1, x0:x1].astype(np.float32) + spr[y0 - py:y1 - py, x0 - px:x1 - px] * 255.0 * (1.0 + 0.25 * pulse)
                arr[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
        for fx, fy, rr, al, ph, sp in self.twinkle:
            add_dot(arr, fx * self.W, fy * self.H, rr * sc, (210, 225, 255), al * (0.15 + 0.85 * (0.5 + 0.5 * math.sin(sp * t + ph))) * (1 + 0.6 * pulse))
        # heading line that pops in, then the three blocks that slide in on the beat
        ay = _s(t / 0.12)
        self._blit(arr, self.ask, 0, 22 * sc * (1 - spring(t / 0.5, 0.8)), ay)
        for i in range(3):
            x = (t - (LAND[i] - SLIDE)) / SLIDE
            e = spring(x, 0.8)
            dx = -80 * sc * (1 - e)
            k = _s(x * 1.6)
            self._blit(arr, self.label[i], dx, 0, k)
            self._blit(arr, self.tube[i], dx * 0.6, 0, k)
        nums = []
        for i, row in enumerate(self.d["rows"]):
            col = COLORS[row["area"]]
            since = t - DONE[i]
            w = self.bar_w(i, t)
            fl = math.exp(-since / 0.14) if since >= 0 else 0.0
            head = 1.0 if since < 0 else math.exp(-since / 0.55)
            glint = None
            if not still:
                for tw in WAVES:
                    p = (t - (tw + WAVE_LAG * i)) / WAVE_LEN
                    if 0.0 <= p <= 1.0:
                        glint = -40 * sc + (w + 80 * sc) * _s(p)
            bub = []
            if t > START[i] + 0.2:
                for xf, ph, spd, br, amp, fq, wph in self.bub[i]:
                    frac = (ph + spd * 1.4 * t) % 1.0
                    r = br * sc
                    bx = xf * self.max_w * row["pct"] / 100.0 + amp * sc * math.sin(fq * t + wph)
                    by = self.h - r - 2 - frac * (self.h - 2 * r - 4)
                    a = _s(frac / 0.12) * (1 - _s((frac - 0.78) / 0.22)) * 0.8
                    bub.append((bx, by, r, a))
            draw_bar(arr, self.x0, self.y0[i], self.h, w, col, sc, head=head if t >= START[i] else 0.0, glint=glint, flash=fl, glow=1.0 + 0.30 * pulse, bubbles=bub)
            tx, ty, tp = self.tube[i]
            if 0.0 <= since < 1.2:                                                                  # the glass rim lights up in the bar's colour
                a = math.exp(-since / 0.3) * 0.9
                x0, y0 = tx, ty
                roi = arr[y0:y0 + tp.shape[0], x0:x0 + tp.shape[1]].astype(np.float32)
                rr = self.rim[:roi.shape[0], :roi.shape[1], None]
                arr[y0:y0 + tp.shape[0], x0:x0 + tp.shape[1]] = np.clip(roi + (np.asarray(col, np.float32) * 0.8 + 50) * rr * a, 0, 255).astype(np.uint8)
            # sparkles trailing the leading edge while it moves
            lead_y = self.y0[i] + self.h / 2
            if START[i] < t < DONE[i] + 1.0:
                for u, yr, vx, vy, life, rad, ph in self.trail[i]:
                    ts = START[i] + u * T_CROSS
                    age = t - ts
                    if 0.0 <= age <= life:
                        hx = self.x0 + min(self.max_w, self.max_w * row["pct"] / 100.0 * spring(u))
                        a = (1 - age / life) ** 1.4 * (0.55 + 0.45 * math.sin(2 * math.pi * (age * 8 + ph)))
                        add_dot(arr, hx + vx * sc * age, self.y0[i] + yr * self.h + vy * sc * age, rad * sc, (255, 255, 255), 1.0 * a)
            # the landing: star flare, ripple, spray
            if 0.0 <= since < 1.0:
                hx = self.x0 + min(self.max_w, self.max_w * row["pct"] / 100.0)
                big = 1.35 if i == self.best else 1.0
                add_flare(arr, hx - self.h * 0.4, lead_y, 9.0 * self.h * big, 3.6 * self.h * big, 0.09 * self.h, math.exp(-since / 0.16) * _s(since / 0.02 + 0.2), (255, 255, 255))
                add_ring(arr, hx - self.h * 0.4, lead_y, 0.6 * self.h + 2.3 * self.h * big * (1 - (1 - min(1.0, since / 0.55)) ** 2), 0.07 * self.h + 1.5,
                         0.55 * (1 - min(1.0, since / 0.55)) ** 1.5, (255, 255, 255))
                for ang, spd, life, rad, ph in self.burst[i][: 26 if i == self.best else 17]:
                    if since <= life:
                        k = 3.0
                        dist = spd * sc * (1 - math.exp(-k * since)) / k
                        a = (1 - since / life) ** 1.3 * (0.6 + 0.4 * math.sin(2 * math.pi * (since * 9 + ph)))
                        add_dot(arr, hx - self.h * 0.4 + math.cos(ang) * dist, lead_y + math.sin(ang) * dist + 70 * sc * since * since, rad * sc, (255, 255, 255), 1.0 * a)
            nums.append((round(row["pct"] * self.progress(i, t)), col, since, i))
        # the word for the level appears when the bar has landed
        for i in range(3):
            since = t - DONE[i]
            if since > 0.05:
                self._blit(arr, self.level[i], 0, 14 * sc * (1 - spring((since - 0.05) / 0.4, 0.8)), _s((since - 0.05) / 0.25))
        for it, tt in ((self.months, T_MONTHS), (self.foot, T_FOOT)):
            x = (t - (tt - 0.5)) / 0.5                                                          # arrives on the beat
            if x > 0:
                self._blit(arr, it, 0, 30 * sc * (1 - spring(x, 0.75)), _s(x * 2.5))
        for val, col, since, i in nums:
            x = (t - (LAND[i] - SLIDE)) / SLIDE
            if x <= 0:
                continue
            f = tf(max(8, round(self.num_size * pop(since))), "Black")
            mix = 0.7 * math.exp(-since / 0.15) if since >= 0 else 0.0
            c = tuple(round(v + (255 - v) * mix) for v in col)
            cw_, ch_ = round(540 * sc), self.pc_base[i] + round(24 * sc) - (self.num_base[i] - round(150 * sc))
            ox, oy = self.right - cw_ + round(30 * sc), self.num_base[i] - round(150 * sc)
            cv = Image.new("RGBA", (cw_, ch_), (0, 0, 0, 0))                                          # the number on its own transparent patch, so it fades in with its block
            dr = ImageDraw.Draw(cv)
            dr.text((self.right - self.pc_w - 4 - ox, self.num_base[i] - oy), f"{val}", font=f, fill=(*c, 255), anchor="rs")
            dr.text((self.right - self.pc_w - ox, self.pc_base[i] - oy), "%", font=self.fnt_pc, fill=(*col, 255), anchor="ls")
            self._blit(arr, (ox, oy, np.asarray(cv)), -80 * sc * (1 - spring(x, 0.8)) * 0.8, 0, _s(x * 1.6))
        img = Image.fromarray(arr)
        return np.asarray(img)

    def frame(self, t: float, still: bool = False) -> Image.Image:
        return Image.fromarray(self.frame_arr(t, still))


def render(rashi: int, out: Path, music: Path | None = None) -> Path:
    sc = PercentScene(rashi)
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix(sc.sfx, music, sc.seconds, False))                                        # noqa: SLF001  music bed only
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{sc.W}x{sc.H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav), "-map", "0:v", "-map", "1:a", "-t", f"{sc.seconds:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    still = sc.frame_arr(THUMB_T, still=True).tobytes() if STATIC else None
    for n in range(int(round(sc.seconds * FPS))):
        p.stdin.write(still if STATIC else sc.frame_arr(n / FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def thumbnail(rashi: int, out: Path, width: int = 1080, at: float | None = None) -> Path:
    with A._at_width(width):                                            # noqa: SLF001
        s = PercentScene(rashi)
        img = s.frame(THUMB_T if at is None else at, still=at is None).convert("RGB")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=93, subsampling=0, optimize=True)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0, help="0 = Mesha .. 11 = Meena")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    ap.add_argument("--all-thumbs", type=Path, default=None, help="directory for the twelve cover images")
    ap.add_argument("--review", type=Path, default=None)
    ap.add_argument("--at", type=float, default=None, help="with --thumb: freeze this moment of the animation (seconds)")
    a = ap.parse_args(argv)
    if a.all_thumbs:
        for r in range(12):
            print(thumbnail(r, a.all_thumbs / f"pct_{r + 1:02d}_{RP.TRANSLIT[r].lower()}.jpg"))
    if a.thumb:
        print(thumbnail(a.rashi, a.thumb, at=a.at))
    if a.out:
        print(render(a.rashi, a.out))
    if a.review:
        a.review.write_text(RP.review_sheet(), encoding="utf-8")
        print(a.review)


if __name__ == "__main__":
    main()
