"""One still card per rashi: "2027 లో అదృష్టం తలుపు తట్టాలంటే ఏమి చేయాలి?" (owner 2026-12-20 07:14). SAMPLE for the owner's review; nothing here posts.

A black space sky with a faint nebula and a galaxy, a golden gateway with the door ajar and light pouring out (top right, beside the heading), five rows (deity and
day, a habit, the best months, a small daan, lucky colour and number), then the foot line. One colour per kind of text, big, clear of the Shorts buttons (nothing
reaches the right side below y 1000). The card is complete from the first frame, so the first frame is the cover. Mahanavi music only, 10 s, 720 x 1280.

    python -m mahanavi.video.rashi_luck_card --rashi 0 --out out/luck/mesha.mp4 --thumb out/luck/mesha.jpg
    python -m mahanavi.video.rashi_luck_card --all out/luck          (twelve cover images)
"""
from __future__ import annotations

import argparse
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_luck as RL
from mahanavi.content import rashi_percent as RP
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_symbols as SYM
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_percent_card import add_dot, space_background

W, H, FPS, SECONDS = 720, 1280, 30, 10.0
SC = W / 1080
GOLD, WHITE, SOFT = (255, 214, 92), (255, 255, 255), (255, 232, 176)
LEFT, RIGHT = 70, 940                                  # card units: text lives between these, so it never reaches the buttons on the right
HEAD_W = 650                                           # the heading column, left of the gateway
DOOR = dict(cx=890, top=70, w=270, h=370)              # card units


def arch(w: int, h: int, grow: int = 0, ss: int = 4) -> np.ndarray:
    ww, hh = w + 2 * grow, h + 2 * grow
    im = Image.new("L", (ww * ss, hh * ss), 0)
    d = ImageDraw.Draw(im)
    r = ww * ss // 2
    d.rectangle([0, r, ww * ss, hh * ss], fill=255)
    d.ellipse([0, 0, ww * ss - 1, 2 * r], fill=255)
    return np.asarray(im.resize((ww, hh), Image.LANCZOS), np.float32) / 255.0


def treasure(w: int, h: int, ss: int = 3) -> np.ndarray:
    """what lies behind the door: a far temple tower in the light, rays, a golden kalash with mango leaves, gold coins, gems and lotus flowers (RGBA, w x h)"""
    rng = np.random.default_rng(7)
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    S = lambda v: v * ss                                                                              # noqa: E731
    ox, oy = S(w * 0.58), S(h * 0.58)
    for k in range(18):                                                                               # sunburst
        a0 = math.radians(k * 20 + 5)
        d.polygon([(ox, oy), (ox + math.cos(a0) * S(w * 3), oy + math.sin(a0) * S(w * 3)), (ox + math.cos(a0 + 0.17) * S(w * 3), oy + math.sin(a0 + 0.17) * S(w * 3))], fill=(255, 250, 215, 110))
    # a far temple tower (gopuram) glowing in the light
    cx, yb = w * 0.62, h * 0.7
    for tw, th in ((0.42, 0.085), (0.35, 0.08), (0.28, 0.075), (0.22, 0.07), (0.16, 0.065), (0.11, 0.06)):
        d.rectangle([S(cx - tw * w * 0.5), S(yb - th * h), S(cx + tw * w * 0.5), S(yb)], fill=(196, 104, 28, 255), outline=(255, 214, 120, 255), width=ss)
        d.rectangle([S(cx - tw * w * 0.5 - w * 0.012), S(yb - th * h), S(cx + tw * w * 0.5 + w * 0.012), S(yb - th * h * 0.86)], fill=(255, 214, 92, 255))     # gold cornice
        for j in range(3):
            x0_ = cx - tw * w * 0.5 + tw * w * (0.16 + 0.29 * j)
            d.rectangle([S(x0_), S(yb - th * h * 0.72), S(x0_ + tw * w * 0.1), S(yb - th * h * 0.2)], fill=(255, 232, 160, 255))
        yb -= th * h
    d.polygon([(S(cx - w * 0.05), S(yb)), (S(cx + w * 0.05), S(yb)), (S(cx), S(yb - h * 0.07))], fill=(255, 214, 92, 255), outline=(255, 244, 190, 255))      # golden crown
    d.line([(S(cx), S(yb - h * 0.07)), (S(cx), S(yb - h * 0.11))], fill=(255, 240, 180, 255), width=ss)
    # mound of coins
    cw, ch = w * 0.07 * ss, w * 0.028 * ss
    coins = []
    for _ in range(380):
        x = rng.uniform(0.0, 1.05) * w
        topy = h * (0.88 - 0.22 * max(0.0, 1 - ((x - 0.55 * w) / (0.62 * w)) ** 2))
        coins.append((rng.uniform(topy, h * 1.02), x))
    for y, x in sorted(coins):
        px, py = x * ss, y * ss
        shade = 0.82 + 0.18 * rng.random()
        d.ellipse([px - cw, py - ch, px + cw, py + ch * 1.5], fill=(int(176 * shade), int(110 * shade), 14, 255))
        d.ellipse([px - cw, py - ch, px + cw, py + ch], fill=(int(255 * shade), int(208 * shade), int(72 * shade), 255), outline=(130, 78, 8, 255), width=max(1, ss // 2))
    # the kalash: pot, coconut and mango leaves
    kx, ky = w * 0.6, h * 0.8
    for ang, ln in ((-0.9, 0.2), (-0.45, 0.24), (0.0, 0.26), (0.45, 0.24), (0.9, 0.2)):              # leaves
        tipx, tipy = kx + math.sin(ang) * w * ln * 1.0, ky - h * 0.17 - math.cos(ang) * h * ln * 0.55
        d.polygon([(S(kx - w * 0.02), S(ky - h * 0.14)), (S((kx + tipx) / 2 - w * 0.03 * math.cos(ang)), S((ky - h * 0.14 + tipy) / 2)), (S(tipx), S(tipy)), (S((kx + tipx) / 2 + w * 0.03 * math.cos(ang)), S((ky - h * 0.14 + tipy) / 2 + h * 0.01))], fill=(38, 150, 62, 255), outline=(10, 90, 30, 255))
    d.ellipse([S(kx - w * 0.07), S(ky - h * 0.27), S(kx + w * 0.07), S(ky - h * 0.13)], fill=(150, 92, 40, 255), outline=(90, 52, 20, 255), width=ss)      # coconut
    d.ellipse([S(kx - w * 0.14), S(ky - h * 0.13), S(kx + w * 0.14), S(ky + h * 0.1)], fill=(255, 200, 60, 255), outline=(140, 84, 10, 255), width=ss)         # pot body
    d.ellipse([S(kx - w * 0.1), S(ky - h * 0.1), S(kx - w * 0.03), S(ky + h * 0.02)], fill=(255, 238, 160, 255))                                              # highlight
    d.rectangle([S(kx - w * 0.07), S(ky - h * 0.16), S(kx + w * 0.07), S(ky - h * 0.1)], fill=(236, 170, 40, 255), outline=(140, 84, 10, 255), width=ss)      # neck
    d.ellipse([S(kx - w * 0.09), S(ky - h * 0.18), S(kx + w * 0.09), S(ky - h * 0.13)], fill=(255, 214, 92, 255), outline=(140, 84, 10, 255), width=ss)      # rim
    d.rectangle([S(kx - w * 0.07), S(ky - h * 0.115), S(kx + w * 0.07), S(ky - h * 0.1)], fill=(200, 24, 44, 255))                                          # red cloth at the neck
    # gems scattered on the coins
    gem = ((226, 30, 70), (30, 190, 100), (50, 110, 235), (245, 250, 255), (255, 150, 30), (170, 70, 230))
    for gi in range(15):
        gx = rng.uniform(0.05, 0.98) * w
        gy = h * rng.uniform(0.8, 0.97)
        if abs(gx - kx) < w * 0.13 and gy < ky + h * 0.1:
            continue
        r = w * rng.uniform(0.03, 0.05)
        col = gem[gi % 6]
        pts = [(gx, gy - r), (gx + r * 0.9, gy), (gx, gy + r * 1.1), (gx - r * 0.9, gy)]
        d.polygon([(S(x), S(y)) for x, y in pts], fill=col + (255,), outline=(255, 255, 255, 255))
        d.polygon([(S(gx), S(gy - r)), (S(gx + r * 0.9), S(gy)), (S(gx), S(gy - r * 0.1))], fill=tuple(min(255, c + 70) for c in col) + (255,))
    # lotus flowers in front, left and right
    for lx, ly, sc in ((w * 0.12, h * 0.95, 1.0), (w * 0.92, h * 0.97, 0.9)):
        for ang in (-62, -32, 0, 32, 62):
            a1 = math.radians(ang)
            tipx, tipy = lx + math.sin(a1) * w * 0.17 * sc, ly - math.cos(a1) * h * 0.2 * sc
            nx, ny = math.cos(a1), math.sin(a1)
            mx, my = (lx + tipx) / 2, (ly + tipy) / 2
            d.polygon([(S(lx), S(ly)), (S(mx - nx * w * 0.045 * sc), S(my - ny * h * 0.03 * sc)), (S(tipx), S(tipy)), (S(mx + nx * w * 0.045 * sc), S(my + ny * h * 0.03 * sc))], fill=(255, 150, 196, 255), outline=(200, 60, 120, 255), width=ss)
        d.polygon([(S(lx), S(ly)), (S(lx - w * 0.03), S(ly - h * 0.12 * sc)), (S(lx + w * 0.03), S(ly - h * 0.12 * sc))], fill=(255, 222, 236, 255))
    for _ in range(9):                                                                                # four pointed sparkles
        x, y, r = rng.uniform(0.12, 0.95) * w * ss, rng.uniform(0.08, 0.7) * h * ss, rng.uniform(0.025, 0.05) * w * ss
        d.polygon([(x, y - r * 2), (x + r * 0.35, y - r * 0.35), (x + r * 2, y), (x + r * 0.35, y + r * 0.35), (x, y + r * 2), (x - r * 0.35, y + r * 0.35), (x - r * 2, y), (x - r * 0.35, y - r * 0.35)], fill=(255, 250, 220, 255))
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32)


def gateway(arr: np.ndarray) -> np.ndarray:
    """a golden arch, the door ajar, light pouring out"""
    w, h = round(DOOR["w"] * SC), round(DOOR["h"] * SC)
    x0, y0 = round(DOOR["cx"] * SC - w / 2), round(DOOR["top"] * SC)
    m = arch(w, h)[..., None]
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    glow = np.clip(1.15 - np.sqrt(((xs - w * 0.55) / (w * 0.85)) ** 2 + ((ys - h * 0.75) / (h * 0.8)) ** 2), 0, 1)[..., None]
    inner = np.array((255, 244, 200), np.float32) * glow + np.array((255, 168, 60), np.float32) * (1 - glow)
    tr = treasure(w, h)                                                                                # gold and light seen through the open door
    ta = tr[..., 3:4] / 255.0
    inner = inner * (1 - ta) + tr[..., :3] * ta
    # the door leaf: a dark panel hinged on the left, seen at an angle (narrower at the free edge)
    leaf = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(leaf)
    d.polygon([(0, 0), (w * 0.2, h * 0.06), (w * 0.2, h * 0.98), (0, h)], fill=255)
    lm = np.asarray(leaf, np.float32)[..., None] / 255.0
    wood = np.array((196, 132, 34), np.float32) * (0.7 + 0.3 * np.linspace(0, 1, w, dtype=np.float32)[None, :, None])
    for fx0, fy0, fx1, fy1 in ((0.05, 0.14, 0.29, 0.45), (0.05, 0.52, 0.29, 0.9)):                       # raised gold panels on the leaf
        wood[int(h * fy0):int(h * fy1), int(w * fx0):int(w * fx1)] = np.array((255, 212, 96), np.float32) * 0.9
    inner = inner * (1 - lm) + wood * lm
    pad = int(60 * SC)
    big = cv2.GaussianBlur(np.pad(arch(w, h, grow=10), pad), (0, 0), 22 * SC)[..., None]            # light spilling around the frame
    gx, gy = x0 - 10 - pad, y0 - 10 - pad
    g0, g1 = max(0, gx), max(0, gy)
    g2, g3 = min(W, gx + big.shape[1]), min(H, gy + big.shape[0])
    roi = arr[g1:g3, g0:g2].astype(np.float32) + big[g1 - gy:g3 - gy, g0 - gx:g2 - gx] * np.array((255, 190, 80), np.float32) * 0.85
    arr[g1:g3, g0:g2] = np.clip(roi, 0, 255).astype(np.uint8)
    roi = arr[y0:y0 + h, x0:x0 + w].astype(np.float32)
    arr[y0:y0 + h, x0:x0 + w] = (roi * (1 - m) + inner * m).astype(np.uint8)
    for grow, col in ((8, (255, 232, 140)), (15, (232, 170, 50)), (21, (150, 96, 24))):                                    # two golden borders
        outer = arch(w, h, grow=grow)
        ring = np.clip(outer - np.pad(arch(w, h, grow=grow - 6), 6), 0, 1)[..., None]
        fx, fy = x0 - grow, y0 - grow
        hh, ww = ring.shape[:2]
        r0 = arr[fy:fy + hh, fx:fx + ww].astype(np.float32)
        arr[fy:fy + hh, fx:fx + ww] = (r0 * (1 - ring) + np.array(col, np.float32) * ring).astype(np.uint8)
    cx, cy = x0 + w * 0.58, y0 + h * 0.9                                                              # rays on the floor in front of the door
    layer = Image.new("L", (W, H), 0)
    ImageDraw.Draw(layer).polygon([(cx - w * 0.2, cy), (cx + w * 0.2, cy), (cx + w * 0.55, cy + 130 * SC), (cx - w * 0.65, cy + 130 * SC)], fill=70)
    ray = cv2.GaussianBlur(np.asarray(layer, np.float32) / 255.0, (0, 0), 10 * SC)[..., None]
    arr[:] = np.clip(arr.astype(np.float32) + ray * np.array((255, 196, 90), np.float32), 0, 255).astype(np.uint8)
    # the light spreads from the doorway and widens all the way to the bottom of the card
    top, bx = y0 + h * 0.85, x0 + w * 0.55
    cone = Image.new("L", (W, H), 0)
    dc = ImageDraw.Draw(cone)
    dc.polygon([(bx - w * 0.42, top), (bx + w * 0.42, top), (W + 260, H), (-330, H)], fill=255)
    cone_a = cv2.GaussianBlur(np.asarray(cone, np.float32) / 255.0, (0, 0), 28 * SC)
    fall = np.clip(1.0 - (np.arange(H, dtype=np.float32)[:, None] - top) / (H - top), 0, 1) ** 1.25
    cone_a = (cone_a * (0.14 + 0.30 * fall))[..., None]
    glow = cone_a * np.array((255, 205, 110), np.float32)                                              # kept apart so the video can breathe it
    beams = np.zeros((H, W), np.float32)                                                              # a few soft rays fanning down
    for k, ang in enumerate((-0.62, -0.34, -0.12, 0.1, 0.32, 0.6)):
        lay = Image.new("L", (W, H), 0)
        ex = bx + math.tan(ang) * (H - top)
        ImageDraw.Draw(lay).polygon([(bx - 6, top), (bx + 6, top), (ex + 40 + 18 * k, H), (ex - 40 - 18 * k, H)], fill=255)
        beams += np.asarray(lay, np.float32) / 255.0
    beams = cv2.GaussianBlur(beams, (0, 0), 16 * SC) * (0.10 * fall)
    return glow + beams[..., None] * np.array((255, 214, 130), np.float32)


def wrap(d: ImageDraw.ImageDraw, text: str, font, maxw: float) -> list[str]:
    words, lines, cur = text.split(" "), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    return lines + [cur]


def fit(d, text: str, size: float, weight: str, maxw: float):
    s = size
    while s > 16 and d.textlength(text, font=tf(int(s * SC), weight)) > maxw * SC:
        s -= 1
    return tf(int(s * SC), weight)


def stroke(sz: float) -> int:
    return max(2, int(sz * SC / 11))


def draw_text(d, x: float, y: float, text: str, font, col, size: float) -> None:
    d.text((x * SC, y * SC), text, font=font, fill=col + (255,), stroke_width=stroke(size), stroke_fill=(10, 8, 28, 235))


SPARKS = ((60, 450, 5), (690, 380, 6), (640, 700, 5), (40, 880, 4), (380, 1010, 6), (680, 1090, 5), (120, 1170, 5), (560, 1200, 4))
WM_X, WM_Y, WM_N, WM_A = 60, 560, 600, 0.2
_LAYERS: dict[int, dict] = {}


def layers(r: int) -> dict:
    if r in _LAYERS:
        return _LAYERS[r]
    c = RL.build(r)
    bg = space_background(W, H).convert("RGB")
    arr = np.asarray(bg, np.uint8).copy()
    arr = (arr.astype(np.float32) * 0.85).astype(np.uint8)
    glow = gateway(arr)
    wm = SYM.mask(r, WM_N)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # heading, left of the gateway: the rashi name big in gold, the rest one colour and one size
    y = 40.0
    t = f"{c['disp']} రాశి వారు"
    f = fit(d, t, 112, "Black", HEAD_W)
    draw_text(d, LEFT, y, t, f, GOLD, 112)
    y += 134
    for text in RL.CARD_LINES:
        f = tf(int(64 * SC), "Black")
        draw_text(d, LEFT, y, text, f, WHITE, 64)
        y += 64 * 1.24
    y = max(y + 6, 440)
    # the five rows
    for label, value in c["rows"]:
        fl = tf(int(42 * SC), "Bold")
        draw_text(d, LEFT, y, label, fl, GOLD, 42)
        y += 54
        fv = tf(int(54 * SC), "Black")
        lines = wrap(d, value, fv, (RIGHT - LEFT) * SC)
        size = 54
        if len(lines) > 2:
            size = 50
            fv = tf(int(size * SC), "Black")
            lines = wrap(d, value, fv, (RIGHT - LEFT) * SC)
        for ln in lines:
            draw_text(d, LEFT, y, ln, fv, WHITE, size)
            y += size * 1.22
        y += 16
    y += 4
    ff = tf(int(58 * SC), "Black")
    for ln in wrap(d, c["foot"], ff, (RIGHT - LEFT) * SC):
        draw_text(d, LEFT, y, ln, ff, GOLD, 58)
        y += 74
    y += 10
    cta = tf(int(40 * SC), "Black")
    for ln in wrap(d, c["cta"], cta, (RIGHT - LEFT) * SC):
        draw_text(d, LEFT, y, ln, cta, SOFT, 40)
        y += 54
    note = tf(int(30 * SC), "Bold")
    d.text((LEFT * SC, (y + 8) * SC), c["note"], font=note, fill=(205, 215, 240, 255))
    card.last_bottom = y + 8 + 40                                                                    # card units, for the layout test
    txt = np.asarray(im, np.float32)
    _LAYERS[r] = {"base": arr.astype(np.float32), "glow": glow, "wm": wm, "txt": txt[..., :3], "ta": txt[..., 3:] / 255.0, "bottom": card.last_bottom}
    return _LAYERS[r]


def frame(L: dict, t: float) -> np.ndarray:
    """one video frame (uint8 RGB): the light breathes, the symbol swells and glows, sparkles twinkle, golden motes drift up; t = 0 is the cover"""
    tau = 2 * math.pi
    f = L["base"] + L["glow"] * (0.92 + 0.08 * math.cos(tau * t / 4.0))
    ph = (1 - math.cos(tau * t / 5.0)) / 2
    k = 1 + 0.045 * ph
    mat = np.array([[k, 0, WM_N / 2 * (1 - k)], [0, k, WM_N / 2 * (1 - k)]], np.float32)
    m = cv2.warpAffine(L["wm"], mat, (WM_N, WM_N), flags=cv2.INTER_LINEAR)[..., None] * (WM_A + 0.10 * ph)
    roi = f[WM_Y:WM_Y + WM_N, WM_X:WM_X + WM_N]
    f[WM_Y:WM_Y + WM_N, WM_X:WM_X + WM_N] = roi * (1 - m) + np.array((255, 214, 92), np.float32) * m
    dots = np.zeros((H, W, 3), np.uint8)
    for i, (px, py, pr) in enumerate(SPARKS):
        a = 0.25 + 0.65 * (0.5 + 0.5 * math.cos(tau * (t / 2.5 + i * 0.37)))
        add_dot(dots, px, py, pr, (255, 226, 150), a)
    rng = np.random.default_rng(3)
    for i in range(36):
        x0, y0, sp, rr = rng.uniform(40, 700), rng.uniform(0, H), rng.uniform(40, 95), rng.uniform(1.4, 3.2)
        add_dot(dots, x0 + 14 * math.sin(tau * (t / 4 + i * 0.13)), (y0 - sp * t) % H, rr, (255, 222, 140), 0.55)
    f = np.clip(f + dots.astype(np.float32), 0, 255)
    f = f * (1 - L["ta"]) + L["txt"] * L["ta"]
    return f.astype(np.uint8)


def card(r: int) -> Image.Image:
    L = layers(r)
    card.last_bottom = L["bottom"]
    return Image.fromarray(frame(L, 0.0), "RGB")


def render(r: int, out: Path, music: Path | None = None) -> Path:
    L = layers(r)
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix([], music, SECONDS, False))                                         # noqa: SLF001  music bed only
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a",
           "-t", f"{SECONDS:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(SECONDS * FPS))):
        p.stdin.write(frame(L, i / FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def thumbnail(r: int, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    card(r).save(out, quality=93, subsampling=0)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0, help="0 = Mesha .. 11 = Meena")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    ap.add_argument("--all", type=Path, default=None, help="directory for the twelve cover images")
    a = ap.parse_args(argv)
    if a.all:
        for r in range(12):
            print(thumbnail(r, a.all / f"luck_{r + 1:02d}_{RP.TRANSLIT[r].lower()}.jpg"))
    if a.thumb:
        print(thumbnail(a.rashi, a.thumb))
    if a.out:
        print(render(a.rashi, a.out))


if __name__ == "__main__":
    main()
