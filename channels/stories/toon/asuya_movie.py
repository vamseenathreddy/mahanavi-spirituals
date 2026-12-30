"""Asuya as a short film (owner, 2026-12-30: "moviestyle", scenes and characters change, points of view).
Its own characters, sets, camera cuts, lip movement and word-synced subtitles on the toon engine. Posts nothing.

  python3 -m channels.stories.toon.asuya_movie timing --dir out/amovie
  python3 -m channels.stories.toon.asuya_movie stills --dir out/amovie --at cold:0.2,car:0.5
  python3 -m channels.stories.toon.asuya_movie render --dir out/amovie
  python3 -m channels.stories.toon.asuya_movie cover --dir out/amovie
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.toon import cast, homes, office, trance
from channels.stories.toon import david_film as dv
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import (Renderer, Soup, ball, bead, box, camera, capsule, frustum, lathe, project, rgb, rx, ry,
                                          torus, tube, v3)
from channels.stories.toon.film import FPS, Shot, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon.shore import DAY

W, H = 1080, 1920
FLAT = cast.FLAT
STORY = Path(__file__).parents[1] / "asuya_movie.json"
GAP, LEAD, TAIL = 0.3, 0.3, 1.6
INK, WHITE_C = rgb(34, 22, 26), rgb(250, 248, 242)
HAIR, GREY = rgb(36, 24, 22), rgb(214, 212, 208)
SKIN = rgb(232, 170, 122)

SEPIA = vf.look((96, 44, 22), (242, 186, 104), (210, 140, 80), sun=(0.66, 0.46, 0.26), sky=(0.66, 0.54, 0.44),
                ground=(0.58, 0.42, 0.28), start=14.0)


# ---------------------------------------------------------------- people
def head(skin, hair, *, mood="calm", mouth=0.0, closed=False, moustache=None, beard=None, bun=False, long=False,
         specs=False, bindi=False, crown=0.0) -> Soup:
    """a head about its own middle, facing +z; mood draws the brows and the shut mouth"""
    h = Soup()
    c, r = v3(0, 0, 0), v3(0.166, 0.180, 0.158)
    at = cast.surface
    h.add(ball(c, r, detail=(34, 24)), skin)
    cap = h.add(ball((0, 0.056, -0.050), (0.180, 0.158, 0.166), detail=(30, 20)), hair)
    for sx in (-1, 1):
        h.add(ball((sx * 0.165, -0.012, -0.012), (0.026, 0.040, 0.026)), skin)
    if bun:
        h.add(ball((0, -0.030, -0.190), (0.092, 0.082, 0.078)), hair, oid=cap)
        for k in range(9):
            a = k * math.tau / 9
            h.add(ball((0.082 * math.cos(a), -0.030 + 0.074 * math.sin(a), -0.225), (0.022, 0.022, 0.018), detail=(8, 6)),
                  WHITE_C)
    if long:
        h.add(ball((0, -0.08, -0.085), (0.165, 0.200, 0.092)), hair, oid=cap)
    cast.face(h, c, r, 0.064, 0.006, 0.030, closed=closed, mouth_y=None, brows=False, kajal=bindi)
    tilt = {"calm": -0.004, "happy": 0.004, "sad": 0.022, "worried": 0.018, "angry": -0.026, "proud": 0.0}[mood]
    lift = 0.012 if mood in ("happy", "proud", "sad") else 0.0
    for sx in (-1, 1):  # tilt raises the inner end of a brow
        pts = [at(c, r, sx * x, y + lift, 0.011) for x, y in
               ((0.026, 0.060 + tilt), (0.062, 0.068 + tilt * 0.2), (0.104, 0.062 - tilt * 0.6))]
        h.add(tube(pts, 0.0072, sides=6), INK, FLAT)
    h.add(ball(at(c, r, 0, -0.038, 0.004), (0.021, 0.028, 0.022)), np.clip(skin * 0.90, 0, 1))
    if mouth > 0.06:
        h.add(ball(at(c, r, 0, -0.094, -0.003), (0.034, 0.008 + 0.028 * min(1.0, mouth), 0.012)), rgb(110, 24, 34), FLAT)
    else:
        bend = {"calm": 0.008, "happy": 0.022, "proud": 0.018, "sad": -0.016, "worried": -0.010, "angry": -0.012}[mood]
        pts = [at(c, r, x * 0.042, -0.094 - bend * (1 - x * x) + bend * 0.5, 0.010) for x in (-1, -0.5, 0, 0.5, 1)]
        h.add(tube(pts, 0.0066, sides=6), rgb(150, 50, 56), FLAT)
    if moustache is not None:
        for sx in (-1, 1):
            pts = [at(c, r, sx * x, y, 0.014) for x, y in ((0.004, -0.064), (0.040, -0.072), (0.074, -0.068))]
            h.add(tube(pts, [0.013, 0.010, 0.004], sides=8), moustache)
    if beard is not None:
        tuft = None
        for a in np.linspace(-1.35, 1.35, 13):
            p = at(c, r, 0.138 * math.sin(a), -0.112 - 0.048 * math.cos(a), -0.004)
            tuft = h.add(ball(p, (0.040, 0.040, 0.030), detail=(12, 9)), beard, oid=tuft)
        h.add(ball((0, -0.182, 0.090), (0.090, 0.066, 0.048)), beard, oid=tuft)
    if specs:
        for sx in (-1, 1):
            h.add(torus(at(c, r, sx * 0.064, 0.006, 0.040), 0.044, 0.006, rx(math.pi / 2), n=24, k=6), rgb(70, 60, 60))
        h.add(tube([at(c, r, -0.020, 0.014, 0.040), at(c, r, 0.020, 0.014, 0.040)], 0.005, sides=4), rgb(70, 60, 60))
    if bindi:
        h.add(bead(at(c, r, 0, 0.070, 0.010), 0.014), rgb(200, 30, 40), FLAT)
        for sx in (-1, 1):
            h.add(bead(v3(sx * 0.176, -0.062, 0.010), 0.018), rgb(240, 196, 70))
    if crown:
        cast_crown = vc.crown
        cast_crown(h, (0, 0.140, -0.030), 0.92 * crown)
    return h


ARMS = {"down": ((0.265, 0.80, 0.02), (0.285, 0.58, 0.06)), "chest": ((0.27, 0.82, 0.08), (0.07, 0.88, 0.22)),
        "out": ((0.30, 0.83, 0.12), (0.36, 0.86, 0.34)), "give": ((0.24, 0.80, 0.16), (0.10, 0.84, 0.42)),
        "raise": ((0.37, 0.98, 0.04), (0.38, 1.25, 0.12)), "think": ((0.24, 0.82, 0.14), (0.05, 1.17, 0.19)),
        "fold": ((0.24, 0.80, 0.12), (0.025, 0.93, 0.24)), "phone": ((0.22, 0.80, 0.16), (0.06, 1.00, 0.32)),
        "lap": ((0.25, 0.80, 0.08), (0.10, 0.66, 0.30)), "forehead": ((0.30, 0.93, 0.14), (0.05, 1.40, 0.19)),
        "point": ((0.30, 0.92, 0.18), (0.36, 1.04, 0.48)), "wave": ((0.38, 1.00, 0.04), (0.46, 1.30, 0.06))}


def person(t, *, skin=SKIN, hair=HAIR, top=(70, 110, 180), bottom=(52, 56, 74), kind="man", left="down", right="down",
           sit=0.0, walk=0.0, nod=0.0, turn=0.0, lean=0.0, **face) -> Soup:
    """about 1.6 tall, feet at 0, facing +z. kind: man | woman | dhoti | king | girl. sit: how far the hips drop."""
    s, up = Soup(), Soup()
    cloth, legs = rgb(*top), rgb(*bottom)
    hip = 0.66 - sit
    for sx in (-1, 1):
        swing = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
        if sit:
            knee, foot = v3(sx * 0.12, hip + 0.01, 0.30), v3(sx * 0.125, max(0.07, hip - 0.36), 0.33)
        else:
            knee = v3(sx * 0.115, 0.36 + max(0, swing) * 0.05, 0.01 + swing * 0.09)
            foot = v3(sx * 0.125, 0.085 + max(0, swing) * 0.08, swing * 0.16)
        oid = s.add(capsule((sx * 0.10, hip, 0), tuple(knee), 0.090, 0.070), legs)
        s.add(capsule(tuple(knee), tuple(foot), 0.068, 0.050), legs, oid=oid)
        s.add(ball(foot + v3(0, -0.038, 0.055), (0.064, 0.042, 0.110), detail=(16, 10)), rgb(70, 46, 34))
    if kind in ("woman", "girl"):
        if not sit:
            s.add(lathe([(0.235, 0.09), (0.205, 0.35), (0.170, 0.55), (0.165, 0.70)], scale=(1, 1, 0.80), smooth=True), legs)
            s.add(torus((0, 0.12, 0), 0.226, 0.022, squash=(1, 0.80)), rgb(240, 190, 60))
        else:
            s.add(ball((0, hip, 0.12), (0.21, 0.12, 0.27)), legs)
    up.add(lathe([(0.160, 0.64), (0.165, 0.76), (0.190, 0.90), (0.215, 1.02), (0.175, 1.095), (0.062, 1.125)],
                 scale=(1, 1, 0.74), smooth=True), cloth)
    up.add(torus((0, 0.66, 0), 0.165, 0.026, squash=(1, 0.76)), rgb(60, 40, 30) if kind == "man" else rgb(240, 190, 60))
    up.add(frustum((0, 1.10, 0), (0, 1.19, 0), 0.060, 0.060), skin)
    if kind == "man":
        for y in (0.76, 0.86, 0.96):
            up.add(bead(v3(0, y, 0.150 + 0.10 * (y - 0.76)), 0.012), WHITE_C)
    if kind == "woman":  # the pallu across and over the shoulder
        up.add(tube([v3(0.15, 0.68, 0.11), v3(0.02, 0.86, 0.19), v3(-0.14, 1.06, 0.11), v3(-0.19, 1.08, -0.08),
                     v3(-0.20, 0.72, -0.17), v3(-0.21, 0.40, -0.19)], [0.05, 0.055, 0.06, 0.07, 0.085, 0.10], sides=10,
                    flat_axis=(0, 0, 1), flat=0.35), legs)
    if kind == "dhoti":
        up.add(tube([v3(-0.16, 1.07, 0.09), v3(-0.02, 0.92, 0.17), v3(0.13, 0.72, 0.13)], 0.045, sides=8), rgb(214, 90, 60))
    if kind == "king":
        up.add(torus((0, 1.03, 0.0), 0.150, 0.024, rx(0.35), squash=(1, 0.9)), rgb(240, 190, 60))
        up.add(bead(v3(0, 0.94, 0.175), 0.030), rgb(210, 40, 50))
        up.add(tube([v3(0, 1.08, -0.10), v3(0, 0.82, -0.20), v3(0, 0.50, -0.24), v3(0, 0.16, -0.27)], [0.20, 0.25, 0.29, 0.33],
                    sides=18, flat_axis=(0, 0, 1), flat=0.14), rgb(150, 30, 60))
    for sx, pose in ((-1, left), (1, right)):
        elbow, wrist = ARMS[pose]
        wave = 0.012 * math.sin(t * 2.1 + sx) + (0.04 * math.sin(t * 8) if pose == "wave" else 0.0)
        a, b = v3(sx * 0.200, 1.02, 0), v3(sx * elbow[0], elbow[1], elbow[2])
        c = v3(sx * wrist[0] + (wave if pose == "wave" else 0), wrist[1] + wave, wrist[2])
        oid = up.add(capsule(a, b, 0.068, 0.052), cloth)
        up.add(capsule(b, c, 0.046, 0.036), skin, oid=oid)
        up.add(ball(c, (0.052, 0.052, 0.052)), skin, oid=oid)
    h = head(skin, hair, **face)
    up.extend(vc.moved(h.moved(cast.about((0, -0.16, 0), ry(turn) @ rx(nod))), (0, 1.325, 0.016)))
    if lean:
        up = up.moved(cast.about((0, 0.66, 0), rx(lean)))
    s.extend(up.moved(cast.about((0, 0, 0), np.eye(3))) if not sit else vc.moved(up, (0, -sit, 0)))
    return s


WHO = {
    "suresh": {"top": (60, 110, 180), "moustache": HAIR},
    "ramesh": {"top": (232, 150, 40), "bottom": (240, 236, 226), "moustache": HAIR, "skin": rgb(214, 148, 104)},
    "lakshmi": {"top": (190, 40, 90), "bottom": (40, 140, 120), "kind": "woman", "bun": True, "bindi": True},
    "thatha": {"top": (236, 232, 222), "bottom": (240, 232, 210), "kind": "dhoti", "hair": GREY, "moustache": GREY,
               "beard": GREY, "specs": True},
    "chinni": {"top": (250, 200, 60), "bottom": (226, 80, 130), "kind": "girl", "long": True, "bindi": True},
    "duryodhana": {"top": (120, 40, 100), "bottom": (214, 160, 40), "kind": "king", "crown": 1.0, "moustache": HAIR},
    "friend": {"top": (40, 150, 170), "bottom": (240, 220, 120), "kind": "woman", "long": True, "bindi": True},
    "husband": {"top": (210, 70, 60), "moustache": HAIR},
}


# ---------------------------------------------------------------- props and places
def table(at, wide=1.0, high=0.62, colour=(150, 96, 56)) -> Soup:
    s = Soup()
    x, _, z = at
    s.add(box((x, high, z), (wide, 0.05, 0.55)), rgb(*colour))
    for dx in (-wide / 2 + 0.05, wide / 2 - 0.05):
        for dz in (-0.22, 0.22):
            s.add(box((x + dx, high / 2, z + dz), (0.05, high, 0.05)), rgb(110, 70, 42))
    return s


def chair(at, colour=(140, 90, 56)) -> Soup:
    s = Soup()
    x, _, z = at
    s.add(box((x, 0.36, z), (0.46, 0.06, 0.40)), rgb(*colour))
    s.add(box((x, 0.68, z - 0.19), (0.46, 0.60, 0.05)), rgb(*colour))
    for dx in (-0.2, 0.2):
        for dz in (-0.17, 0.17):
            s.add(box((x + dx, 0.17, z + dz), (0.05, 0.34, 0.05)), rgb(100, 62, 38))
    return s


def sweets(at) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(box((x, y, z), (0.24, 0.05, 0.17)), rgb(200, 40, 60))
    for i in range(3):
        for j in range(2):
            s.add(ball((x - 0.07 + 0.07 * i, y + 0.05, z - 0.04 + 0.08 * j), (0.030, 0.028, 0.030)), rgb(250, 170, 40))
    return s


def phone_prop(at) -> Soup:
    s = Soup()
    s.add(box(at, (0.11, 0.21, 0.018)), rgb(30, 30, 44))
    x, y, z = at
    s.add(box((x, y, z - 0.011), (0.095, 0.185, 0.003)), rgb(160, 214, 255), FLAT)
    return s


def pillar(x, z) -> Soup:
    s = Soup()
    gold, pale = rgb(236, 180, 60), rgb(250, 226, 160)
    s.add(lathe([(0.34, 0.0), (0.30, 0.14), (0.17, 0.24), (0.15, 2.6), (0.19, 2.72), (0.34, 2.86), (0.36, 3.0)], (x, 0, z),
                sides=18), pale)
    for y in (0.26, 0.9, 2.55):
        s.add(torus((x, y, z), 0.168, 0.034, n=24, k=6), gold)
    return s


def palace() -> Soup:
    s = Soup()
    for i in range(-6, 7):
        for j in range(-7, 5):
            s.add(box((i * 0.6, -0.03, j * 0.6), (0.6, 0.02, 0.6)), rgb(80, 130, 190) if (i + j) % 2 else rgb(116, 170, 220))
    for x in (-2.0, 2.0):
        for z in (-3.2, -1.4, 0.4):
            s.extend(pillar(x, z))
    for x in (-0.95, 0.95):
        s.extend(pillar(x, -3.8))
    s.add(box((0, 3.12, -3.8), (4.8, 0.28, 0.5)), rgb(236, 180, 60))
    s.add(box((0, 1.6, -4.3), (6.0, 3.4, 0.1)), rgb(120, 40, 70))
    for k in range(7):
        a = math.pi * k / 6
        s.add(ball((0.9 * math.cos(a), 1.9 + 0.9 * math.sin(a), -4.18), (0.11, 0.11, 0.05)), rgb(250, 200, 70))
    s.add(box((0, 0.22, -3.0), (1.3, 0.44, 0.7)), rgb(236, 180, 60))
    s.add(box((0, 0.90, -3.32), (1.3, 1.0, 0.12)), rgb(200, 50, 70))
    return s


def battlefield() -> Soup:
    s = Soup()
    s.extend(homes.ground(rgb(150, 92, 56), rgb(120, 70, 46), seed=17))
    s.extend(homes.hills(-22.0, 5, (90, 50, 40)))
    rng = np.random.default_rng(4)
    for _ in range(26):
        x, z = float(rng.uniform(-3.6, 3.6)), float(rng.uniform(-6.0, 0.6))
        if abs(x) < 0.7 and z > -1.4:
            continue
        lean = float(rng.uniform(-0.5, 0.5))
        s.extend(dv.spear((x, 0, z), float(rng.uniform(0.9, 1.7)), lean))
        if rng.random() < 0.3:
            s.add(box((x + lean * 0.8 + 0.17, 1.15, z), (0.34, 0.22, 0.01)), rgb(150, 30, 30))
    for x, z in ((-0.9, 0.2), (1.2, -0.7), (-1.8, -1.9)):
        s.add(torus((x, 0.12, z), 0.34, 0.05, rx(1.25), n=30, k=8), rgb(90, 60, 40))
    return s


def bedroom() -> Soup:
    s = Soup()
    s.extend(homes.ground(rgb(120, 80, 70), rgb(100, 66, 60), xs=(-5, 5), zs=(-1.6, 6.0), seed=5, n=30))
    s.add(box((0, 1.8, -1.55), (8.0, 3.8, 0.1)), rgb(70, 92, 140))
    s.extend(office.night_window(0.75, 1.62, -1.46, 0.95, 0.85))
    for dx, w, h in ((-0.52, 0.07, 1.0), (0.52, 0.07, 1.0), (0.0, 0.05, 0.9)):
        s.add(box((0.75 + dx, 1.62, -1.44), (w, h, 0.06)), rgb(120, 84, 56))
    for dy in (-0.47, 0.47):
        s.add(box((0.75, 1.62 + dy, -1.44), (1.11, 0.08, 0.08)), rgb(120, 84, 56))
    s.extend(office.plant(1.75, -0.9, 1.0))
    return s


def living() -> Soup:
    return homes.room_set(night=False)


def bank() -> Soup:
    s = Soup()
    s.extend(homes.ground(rgb(190, 176, 160), rgb(170, 158, 146), xs=(-5, 5), zs=(-1.8, 6.0), seed=6, n=30))
    s.add(box((0, 1.8, -1.75), (8.0, 3.8, 0.1)), rgb(176, 208, 214))
    s.add(box((0, 2.35, -1.66), (1.8, 0.36, 0.05)), rgb(30, 70, 130))
    for x in (-0.55, -0.18, 0.18, 0.55):
        s.add(box((x, 2.35, -1.62), (0.22, 0.10, 0.02)), rgb(250, 220, 120), FLAT)
    for x in (-1.6, 1.6):
        s.extend(office.plant(x, -1.2, 1.1))
    return s


def beach() -> Soup:
    s = Soup()
    s.extend(homes.ground(rgb(244, 214, 150), rgb(232, 196, 134), seed=8))
    s.add(box((0, 0.02, -9.0), (40.0, 0.03, 11.0)), rgb(40, 140, 210), FLAT)
    for z, k in ((-3.7, 0.0), (-5.2, 1.3), (-7.5, 2.0)):
        s.add(box((k - 1.0, 0.045, z), (3.0, 0.012, 0.09)), WHITE_C, FLAT)
    s.extend(homes.palm(-1.8, -2.2, 3.2, 0.4, seed=3))
    s.extend(homes.palm(2.2, -3.0, 3.6, -0.35, seed=4))
    s.add(ball((1.2, 2.6, -9.0), (0.55, 0.55, 0.05)), rgb(255, 220, 90), FLAT)
    return s


# ---------------------------------------------------------------- timing
def timing(out: Path) -> None:
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    words = json.loads((out / "words.json").read_text(encoding="utf-8"))
    pieces, spoken, used, audio = {}, {}, {}, {}
    rate = 0
    for sc in scenes:
        take, said = sc["take"], sc["say"].split()
        if take not in audio:
            audio[take], rate = narration.read(str(out / f"{sc['voice'].lower()}_{take}.wav"))
        first = used.get(take, 0)
        part, used[take] = words[take][first:first + len(said)], first + len(said)
        assert [w for w, _, _ in part] == said, sc["key"]
        lo = max(0.0, part[0][1] - 0.10, (words[take][first - 1][2] + part[0][1]) / 2 if first else 0.0)
        after = words[take][used[take]][1] if used[take] < len(words[take]) else 1e9
        hi = min(part[-1][2] + 0.35, (part[-1][2] + after) / 2)
        piece = audio[take][int(lo * rate): int(hi * rate)]
        cut = [(a + 0.14, b - 0.14) for a, b in narration.quiet_runs(piece, rate, -50, 0.30)]

        def moved(t: float, cut=cut) -> float:
            return t - sum(max(0.0, min(t, b) - a) for a, b in cut)

        pieces[sc["key"]] = piece
        spoken[sc["key"]] = [(w, moved(a - lo), moved(b - lo)) for w, a, b in part]
    for name, end in (("yt", "end_yt"), ("meta", "end_meta")):
        chosen = [s for s in scenes if not s["key"].startswith("end_")] + [s for s in scenes if s["key"] == end]
        joined, at, starts, said = [np.zeros(int(LEAD * rate), np.float32)], LEAD, [], {}
        for i, s in enumerate(chosen):
            clip = narration.shorten_silence(pieces[s["key"]], rate).copy()
            peak = float(np.sqrt(np.mean(clip[np.abs(clip) > 0.02] ** 2))) or 0.1
            clip = np.clip(clip * min(2.5, 0.12 / peak), -0.97, 0.97)  # every voice at one loudness
            fade = int(0.015 * rate)
            clip[:fade] *= np.linspace(0, 1, fade)
            clip[-fade:] *= np.linspace(1, 0, fade)
            silence = np.zeros(int((GAP + s.get("hold", 0.0) if i < len(chosen) - 1 else TAIL) * rate), np.float32)
            starts.append(at)
            said[s["key"]] = [(w, round(at + a, 3), round(at + b, 3)) for w, a, b in spoken[s["key"]]]
            joined += [clip, silence]
            at += (len(clip) + len(silence)) / rate
        voice = np.concatenate(joined).astype(np.float32)
        narration.write(str(out / f"voice_{name}.wav"), voice, rate)
        cues = {"order": [s["key"] for s in chosen], "starts": [round(a, 3) for a in starts], "words": said}
        (out / f"cues_{name}.json").write_text(json.dumps(cues, ensure_ascii=False), encoding="utf-8")
        print(name, round(len(voice) / rate, 2), "s")


# ---------------------------------------------------------------- the film
class Film:
    def __init__(self, voice, rate, cues, ss=1.35):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        self.order = cues["order"]
        self.cuts = [0.0] + [s - 0.15 for s in cues["starts"][1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.cache: dict = {}
        hop = int(rate / 100)
        env = np.sqrt(np.convolve(voice.astype(np.float64) ** 2, np.ones(hop * 4) / (hop * 4), "same"))[::hop]
        self.env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
        scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
        self.scene = {s["key"]: s for s in scenes}
        self.lines = self.subtitles()
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.78)) ** 2 + ((yy - H / 2) / (H * 0.66)) ** 2)
        self.vignette = np.clip(1.12 - 0.42 * d ** 2, 0.55, 1.0)[..., None]

    # -------- words
    def subtitles(self):
        out = []
        for key in self.order:
            words, group = self.cues["words"][key], []
            for i, w in enumerate(words):
                group.append(w)
                ends = w[0][-1] in ".!?,"
                if len(group) >= 4 or ends or sum(len(g[0]) for g in group) >= 22 or i == len(words) - 1:
                    out.append((group[0][1] - 0.08, group[-1][2] + 0.25, self.scene[key]["who"], group))
                    group = []
        for i in range(len(out) - 1):
            a, b, who, g = out[i]
            out[i] = (a, min(b, out[i + 1][0]), who, g)
        return out

    def draw_words(self, image, t):
        line = next((x for x in self.lines if x[0] <= t < x[1]), None)
        if line is None:
            return image
        _, _, who, group = line
        now = max((i for i, g in enumerate(group) if t >= g[1] - 0.05), default=0)
        key = ("sub", id(group), now)
        if key not in self.cache:
            layer = Image.new("RGBA", (W, H))
            d = ImageDraw.Draw(layer)
            size = 76
            f = vf.font(size, 800)
            rows, row = [], []
            for i, g in enumerate(group):
                if row and f.getlength(" ".join(group[j][0] for j in row) + " " + g[0]) > 800:
                    rows.append(row)
                    row = []
                row.append(i)
            rows.append(row)
            y = 1440 - (len(rows) - 1) * 52
            if who:
                nf = vf.font(46, 800)
                wide = nf.getlength(who) + 56
                d.rounded_rectangle([540 - wide / 2, y - 132, 540 + wide / 2, y - 62], radius=35, fill=(116, 18, 34, 235),
                                    outline=(240, 186, 60, 255), width=4)
                d.text((540, y - 97), who, font=nf, fill=(255, 224, 90), anchor="mm")
            for row in rows:
                total = f.getlength(" ".join(group[j][0] for j in row))
                x = 540 - total / 2
                for j in row:
                    colour = (255, 222, 50) if j == now else (255, 255, 255)
                    d.text((x, y), group[j][0], font=f, fill=colour, anchor="lm", stroke_width=9, stroke_fill=(30, 10, 14))
                    x += f.getlength(group[j][0] + " ")
                y += 104
            self.cache[key] = self.flatten(layer)
        return self.over(image, self.cache[key])

    def card(self, image, text, alpha):
        key = ("card", text)
        if key not in self.cache:
            layer = Image.new("RGBA", (W, H))
            d = ImageDraw.Draw(layer)
            f = vf.font(58, 800)
            wide = f.getlength(text) + 80
            d.rounded_rectangle([540 - wide / 2, 300, 540 + wide / 2, 404], radius=52, fill=(20, 12, 18, 205),
                                outline=(240, 186, 60, 255), width=4)
            d.text((540, 352), text, font=f, fill=(255, 224, 90), anchor="mm")
            self.cache[key] = self.flatten(layer)
        return self.over(image, self.cache[key], alpha)

    @staticmethod
    def flatten(layer):
        box_ = layer.getbbox()
        a = np.array(layer.crop(box_), np.float32)
        return box_, a[..., 2::-1].copy(), a[..., 3:] / 255

    @staticmethod
    def over(image, made, alpha=1.0):
        (x0, y0, x1, y1), colour, a = made
        part = image[y0:y1, x0:x1].astype(np.float32)
        image[y0:y1, x0:x1] = (part + (colour - part) * a * alpha).astype(np.uint8)
        return image

    # -------- helpers
    def kept(self, key, build) -> Soup:
        if key not in self.cache:
            self.cache[key] = build()
        return self.cache[key]

    def mouth(self, t):
        i = int(t * 100)
        v = float(self.env[i]) if i < len(self.env) else 0.0
        return 0.0 if v < 0.16 else v * (0.65 + 0.35 * abs(math.sin(t * 17)))

    def who(self, t, name, **kw):
        kw = {**WHO[name], **kw}
        if "closed" not in kw:
            kw["closed"] = (t + len(name) * 0.73) % 3.4 < 0.13
        talk = kw.pop("talk", False)
        if talk:
            kw["mouth"] = self.mouth(self.now)
        return person(t, **kw)

    def cam(self, look, a, b, k, at, to=None, fov=34.0, reach=4.0, focus=None) -> Shot:
        """a slow move from eye a to eye b, looking from `at` towards `to`"""
        k = ease(k)
        target = mix(at, at if to is None else to, k)
        near = float(np.linalg.norm(mix(a, b, k) - target))  # the frame is tall and narrow: give close shots more room
        wider = 1.30 if near < 2.3 else 1.16
        fov = math.degrees(2 * math.atan(math.tan(math.radians(fov) / 2) * wider))
        shot = Shot(mix(a, b, k), target, fov, focus=(float(target[0]), 0.6, float(target[2])) if focus is None else focus,
                    reach=reach)
        shot.look = look
        return shot

    def parts(self, u, d, *marks):
        """which piece of a scene we are in: (number, share of it, seconds into it). marks are shares of the scene"""
        edges = [0.0, *[m * d for m in marks], d]
        i = max(i for i in range(len(edges) - 1) if u >= edges[i] - 1e-6)
        return i, (u - edges[i]) / max(0.1, edges[i + 1] - edges[i]), u - edges[i]

    def bed_scene(self, shot, t, asleep=False):
        shot.add(self.kept("bedroom", bedroom))
        shot.add(self.kept("bed", lambda: put(office.bed((0, 0, 0)), (0, 0, 0), 0.0, 1.35)))
        body = person(t, **{**WHO["suresh"], "left": "chest", "right": "down"}, closed=asleep or (t % 3.4 < 0.13),
                      mood="calm" if asleep else "worried", turn=0.0 if asleep else 0.25 * math.sin(t * 0.9))
        body = body.moved(cast.about((0, 0, 0), ry(math.pi / 2) @ rx(-math.pi / 2)))
        shot.add(put(body, (0.82, 0.68, 0.02), 0.0, 1.0))
        s = Soup()
        s.add(box((0.30, 0.74, 0.02), (1.0, 0.16 + 0.012 * math.sin(t * 1.8), 0.70)), rgb(170, 60, 80))
        s.add(ball((-0.62, 0.64, 0.0), (0.22, 0.09, 0.28)), WHITE_C)
        shot.add(s)

    def street(self, shot, car=True, new=(200, 30, 46), x=1.15):
        shot.add(self.kept("home", lambda: homes.home_set()))
        if car:
            shot.add(self.kept(f"car{new}{x}", lambda: put(office.car(rgb(*new)), (x, 0, -0.35), -math.pi / 2 + 0.35, 0.92)))

    # -------- scenes
    def sc_cold(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.36, 0.68)
        if i == 0:  # the window, then down to him
            shot = self.cam(vf.NIGHT, (0.2, 2.4, 4.6), (0.1, 1.9, 4.0), k, (0.2, 1.3, -0.8), (-0.3, 0.8, 0.0), 46)
        elif i == 1:  # the clock at two
            shot = self.cam(vf.NIGHT, (-0.55, 1.75, 1.3), (-0.55, 1.75, 0.55), k, (-0.55, 1.75, -1.4), fov=30)
        else:  # from above: eyes open
            shot = self.cam(vf.NIGHT, (-0.35, 2.5, 0.9), (-0.45, 1.75, 0.55), k, (-0.45, 0.7, 0.0), fov=34)
        self.bed_scene(shot, t)
        shot.add(office.clock((-0.55, 1.75, -1.44), 2.0, 0.24))
        return shot

    def sc_why(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.NIGHT, (-1.3, 1.55, 1.2), (-1.15, 1.35, 0.95), k, (-0.45, 0.72, 0.0), fov=32)
            self.bed_scene(shot, t)
            return shot
        shot = self.cam(vf.NIGHT, (-0.6, 1.0, 4.6), (0.5, 0.9, 2.8), k, (1.0, 0.7, -0.3), fov=36)  # what he keeps seeing
        self.street(shot)
        shot.glows.append(((1.15, 0.9, 0.2), 0.9, 0.55 + 0.3 * math.sin(t * 6)))
        return shot

    def sc_car(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.30, 0.68)
        if i == 0:
            shot = self.cam(DAY, (2.6, 2.2, 4.8), (0.2, 1.7, 4.4), k, (0.6, 0.8, -0.2), fov=42)
        elif i == 1:  # Ramesh close
            shot = self.cam(DAY, (-0.05, 1.42, 2.3), (-0.2, 1.38, 1.85), k, (-0.02, 1.22, 0.3), fov=30)
        else:  # over Suresh's shoulder
            shot = self.cam(DAY, (-1.55, 1.62, 1.55), (-1.45, 1.58, 1.40), k, (0.0, 1.10, 0.25), fov=36)
        self.street(shot)
        shot.add(put(self.who(t, "ramesh", mood="happy", talk=True, right="give" if i else "wave", left="down"),
                     (0.05, 0, 0.3), -0.55))
        if i == 2:
            shot.add(sweets((-0.22, 0.92, 0.66)))
        shot.add(put(self.who(t, "suresh", mood="calm"), (-0.82, 0, 0.55), 1.0))
        return shot

    def sc_glad(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:  # Ramesh's point of view: a smile
            shot = self.cam(DAY, (0.05, 1.36, 1.55), (-0.15, 1.34, 1.35), k, (-0.75, 1.24, 0.45), fov=30)
        else:
            shot = self.cam(DAY, (0.2, 1.7, 3.9), (-0.1, 1.6, 3.6), k, (-0.2, 0.95, 0.2), fov=38)
        self.street(shot)
        shot.add(put(self.who(t, "suresh", mood="happy", talk=True, right="chest" if i else "down"), (-0.75, 0, 0.45), 0.75))
        if i:
            shot.add(put(self.who(t, "ramesh", mood="proud", left="out"), (0.05, 0, 0.3), -0.55))
        return shot

    def sc_burn(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.34, 0.66)
        if i == 0:  # the smile
            shot = self.cam(DAY, (-0.2, 1.34, 1.5), (-0.4, 1.33, 1.2), k, (-0.75, 1.24, 0.45), fov=28)
            mood = "happy"
        elif i == 1:  # and under it
            shot = self.cam(vf.BLOOD, (-0.3, 1.33, 1.35), (-0.45, 1.32, 1.2), k, (-0.75, 1.22, 0.45), fov=30)
            mood = "angry"
        else:  # his eyes stay on the car
            shot = self.cam(vf.BLOOD, (-1.9, 1.8, 2.5), (-1.6, 1.65, 2.0), k, (-0.1, 1.0, 0.2), (0.3, 0.95, 0.0), 40)
            mood = "angry"
        self.street(shot)
        shot.add(put(self.who(t, "suresh", mood=mood, left="chest" if i == 1 else "down"), (-0.75, 0, 0.45), 0.75 if i < 2 else 1.3))
        if i == 1:
            shot.glows.append(((-0.75, 0.85, 0.65), 0.35, 0.8 + 0.4 * math.sin(t * 9)))
        return shot

    def sc_vow(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.45)
        if i == 0:  # him and the old scooter, from low down
            shot = self.cam(vf.GOLDEN, (-0.2, 0.55, 3.4), (0.0, 0.65, 2.9), k, (-0.1, 0.9, 0.0), fov=40)
        else:
            shot = self.cam(vf.BLOOD, (0.35, 1.05, 1.7), (0.2, 1.1, 1.35), k, (-0.02, 1.22, 0.15), fov=34)
        self.street(shot, car=False)
        shot.add(put(office.scooter(), (0.72, 0, 0.15), -math.pi / 2 + 0.4, 0.95))
        shot.add(put(self.who(t, "suresh", mood="angry", talk=True, right="raise" if i else "point"), (-0.1, 0, 0.15), 0.1))
        return shot

    def sc_wife(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.34, 0.72)
        if i == 0:
            shot = self.cam(DAY, (0.9, 1.9, 4.4), (0.4, 1.6, 3.8), k, (0.0, 0.9, 0.1), fov=36)
        elif i == 1:
            shot = self.cam(DAY, (-0.25, 1.40, 1.8), (-0.05, 1.38, 1.45), k, (0.52, 1.24, 0.15), fov=30)
        else:  # over his shoulder at her
            shot = self.cam(DAY, (-1.35, 1.62, 1.35), (-1.2, 1.56, 1.2), k, (0.45, 1.15, 0.1), fov=34)
        shot.add(self.kept("living", living))
        shot.add(put(self.who(t, "lakshmi", mood="worried", talk=True, right="out" if i == 2 else "chest", left="chest"),
                     (0.55, 0, 0.1), -0.85))
        shot.add(put(self.who(t, "suresh", mood="angry", left="down"), (-0.6, 0, 0.2), 1.0))
        return shot

    def sc_pride(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:  # her eyes on him
            shot = self.cam(DAY, (0.2, 1.30, 1.6), (0.05, 1.28, 1.3), k, (-0.6, 1.24, 0.2), fov=30)
        else:
            shot = self.cam(DAY, (0.0, 1.65, 4.3), (0.0, 1.55, 3.9), k, (0.0, 1.0, 0.1), fov=36)
        shot.add(self.kept("living", living))
        shot.add(put(self.who(t, "suresh", mood="proud", talk=True, right="point" if i == 0 else "out", turn=0.0),
                     (-0.6, 0, 0.2), 0.75))
        if i:
            shot.add(put(self.who(t, "lakshmi", mood="sad", nod=0.3, left="fold", right="fold"), (0.55, 0, 0.1), -0.75))
        return shot

    def sc_loan(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.50)
        if i == 0:
            a_shot = self.parts(u, d * 0.5, 0.55)[0]
            if a_shot == 0:
                shot = self.cam(DAY, (1.2, 1.7, 3.8), (0.7, 1.55, 3.3), k, (0.0, 0.85, 0.1), fov=36)
            else:  # the pen on the paper, from his own eyes
                shot = self.cam(DAY, (0.0, 1.75, -0.25), (0.0, 1.50, -0.05), k, (0.0, 0.66, 0.40), fov=34)
            shot.add(self.kept("bank", bank))
            shot.add(table((0, 0, 0.45), 1.15))
            s = Soup()
            s.add(box((0.0, 0.66, 0.40), (0.30, 0.006, 0.40)), WHITE_C, FLAT)
            for j in range(8):
                s.add(box((0.0, 0.666, 0.24 + j * 0.035), (0.22, 0.002, 0.007)), INK, FLAT)
            px = -0.08 + 0.16 * ((u * 1.4) % 1.0)
            s.add(capsule((px, 0.68, 0.53), (px + 0.07, 0.86, 0.47), 0.014, 0.014), rgb(30, 60, 160))
            s.add(ball((px + 0.05, 0.76, 0.50), (0.045, 0.040, 0.045)), SKIN)
            shot.add(s)
            shot.add(office.coin_stack((0.42, 0.65, 0.45)))
            if a_shot == 0:
                shot.add(chair((-0.0, 0, -0.15)), put(self.who(t, "suresh", sit=0.24, mood="proud", right="give"), (0, 0, -0.12)))
                shot.add(put(self.who(t, "husband", mood="happy", right="chest"), (0.85, 0, 0.0), -0.6))
            return shot
        shot = self.cam(vf.GOLDEN, (-1.8, 0.7, 3.4), (0.6, 1.7, 4.2), k, (0.35, 0.8, -0.2), fov=40)  # the big car comes
        self.street(shot, car=False)
        x = 4.2 - 3.3 * ease(k / 0.7)
        shot.add(put(office.car(rgb(30, 60, 150)), (x, 0, -0.1), -math.pi / 2 + 0.3, 1.08))
        shot.add(put(self.who(t, "suresh", mood="proud", right="raise", left="out"), (-0.75, 0, 0.55), 0.55))
        if k > 0.6:
            shot.add(cast.petals((k - 0.6) * 3.0))
        return shot

    def sc_emi(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.34, 0.62)
        if i == 0:  # bills dropping on the table, seen from above
            shot = self.cam(vf.STORM, (0.0, 2.7, 1.2), (0.0, 2.0, 0.95), k, (0.0, 0.62, 0.35), fov=38)
            shot.add(self.kept("living", living))
            shot.add(table((0, 0, 0.35), 1.2))
            rng = np.random.default_rng(9)
            for j in range(9):
                when = j * 0.09
                if k < when:
                    break
                fall = max(0.0, 1 - (k - when) * 7)
                x, z, a = rng.uniform(-0.42, 0.42), rng.uniform(0.15, 0.55), rng.uniform(-1, 1)
                paper = Soup()
                paper.add(box((0, 0, 0), (0.22, 0.004, 0.30)), WHITE_C, FLAT)
                paper.add(box((0, 0.004, -0.09), (0.16, 0.003, 0.05)), rgb(214, 40, 44), FLAT)
                for line in range(5):
                    paper.add(box((0, 0.004, -0.02 + line * 0.03), (0.16, 0.002, 0.006)), INK, FLAT)
                shot.add(put(paper, (float(x), 0.66 + j * 0.006 + fall * 0.9, float(z)), float(a)))
            return shot
        if i == 1:  # head in hands
            shot = self.cam(vf.STORM, (0.6, 1.3, 2.4), (0.15, 1.15, 1.5), k, (0.0, 0.95, 0.0), fov=34)
            shot.add(self.kept("living", living))
            shot.add(chair((0, 0, -0.05)), table((0, 0, 0.55), 1.0))
            shot.add(put(self.who(t, "suresh", sit=0.24, mood="sad", left="forehead", right="forehead", nod=0.38, lean=0.12),
                         (0, 0, -0.02)))
            return shot
        shot = self.cam(vf.NIGHT, (2.6, 2.6, 5.2), (1.5, 1.2, 3.4), k, (0.6, 0.6, -0.3), (0.9, 0.8, -0.3), 40)
        self.street(shot, new=(30, 60, 150), x=1.0)
        return shot

    def study(self, shot, t):
        shot.add(self.kept("living", living))
        shot.add(table((0.55, 0, 0.5), 0.7, 0.46))
        s = Soup()
        s.add(box((0.55, 0.50, 0.5), (0.34, 0.02, 0.26)), WHITE_C)
        s.add(box((0.55, 0.512, 0.5), (0.006, 0.004, 0.26)), INK, FLAT)
        shot.add(s)

    def sc_marks(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:  # from the child's height, he is very tall
            shot = self.cam(DAY, (0.6, 0.55, 2.4), (0.45, 0.65, 2.0), k, (-0.35, 1.15, 0.2), fov=42)
        else:
            shot = self.cam(DAY, (-0.4, 2.0, 3.8), (-0.2, 1.8, 3.3), k, (-0.05, 0.85, 0.2), fov=38)
        self.study(shot, t)
        shot.add(put(self.who(t, "suresh", mood="angry", talk=True, right="point", left="down", lean=0.14), (-0.55, 0, 0.2), 0.8))
        shot.add(put(self.who(t, "chinni", mood="sad", nod=0.2), (0.45, 0, 0.1), -0.7, 0.68))
        return shot

    def sc_child(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.STORM, (0.15, 1.05, 1.9), (0.3, 0.95, 1.35), k, (0.45, 0.85, 0.12), fov=30)
        else:  # small and alone
            shot = self.cam(vf.STORM, (0.45, 1.6, 2.2), (0.0, 2.9, 4.6), k, (0.45, 0.55, 0.1), fov=38)
        self.study(shot, t)
        shot.add(put(self.who(t, "chinni", mood="sad", nod=0.40, left="fold", right="fold"), (0.45, 0, 0.1), -0.25, 0.68))
        return shot

    def sc_phone(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.30, 0.66)
        if i == 1:  # what she sees: the photograph
            shot = self.cam(DAY, (0.0, 1.25, 4.6), (0.0, 1.15, 3.9), k, (0.0, 0.95, 0.0), fov=38)
            shot.add(self.kept("beach", beach))
            shot.add(put(self.who(t, "friend", mood="happy", right="wave", closed=False), (-0.35, 0, 0.1), 0.15))
            shot.add(put(self.who(t, "husband", mood="happy", left="raise", closed=False), (0.38, 0, 0.0), -0.15))
            return shot
        if i == 0:
            shot = self.cam(DAY, (1.3, 1.6, 2.9), (0.8, 1.45, 2.4), k, (0.0, 0.95, 0.0), fov=36)
        else:
            shot = self.cam(DAY, (0.35, 1.3, 1.9), (0.2, 1.3, 1.45), k, (0.0, 1.12, 0.1), fov=32)
        shot.add(self.kept("living", living))
        shot.add(chair((0, 0, -0.05)))
        shot.add(put(self.who(t, "lakshmi", sit=0.24, mood="sad", talk=True, left="phone", right="phone", nod=0.18), (0, 0, -0.02)))
        shot.add(phone_prop((0.0, 0.76, 0.34)))
        return shot

    def over_phone(self, image, t, u, d):
        i, _, _ = self.parts(u, d, 0.30, 0.66)
        if i != 1:
            return image
        key = "frame"
        if key not in self.cache:
            layer = Image.new("RGBA", (W, H))
            dr = ImageDraw.Draw(layer)
            dr.rectangle([0, 0, W, H], fill=(14, 10, 18, 255))
            dr.rounded_rectangle([90, 250, 990, 1640], radius=60, fill=(0, 0, 0, 0))
            dr.rounded_rectangle([90, 250, 990, 1640], radius=60, outline=(235, 235, 240, 255), width=14)
            dr.ellipse([130, 285, 200, 355], fill=(226, 80, 130, 255))
            dr.text((220, 320), "విహారయాత్ర", font=vf.font(46, 800), fill=(255, 255, 255), anchor="lm",
                    stroke_width=4, stroke_fill=(20, 10, 14))
            self.cache[key] = self.flatten(layer)
        image = self.over(image, self.cache[key])
        hearts = Image.new("RGBA", (W, H))
        dr = ImageDraw.Draw(hearts)
        for j in range(7):
            p = (u * 0.8 + j * 0.31) % 1.0
            x, y, r = 850 + 40 * math.sin(p * 7 + j), 1250 - p * 640, 22
            a = int(255 * (1 - p))
            dr.ellipse([x - r, y - r, x, y], fill=(240, 60, 90, a))
            dr.ellipse([x, y - r, x + r, y], fill=(240, 60, 90, a))
            dr.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=(240, 60, 90, a))
        return self.over(image, self.flatten(hearts))

    def sc_behind(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.5)
        if i == 0:  # the same two, when the camera is off
            shot = self.cam(vf.STORM, (0.0, 1.4, 4.2), (0.0, 1.25, 3.3), k, (0.0, 0.95, 0.0), fov=38)
        else:
            shot = self.cam(vf.STORM, (-0.9, 1.35, 1.9), (-0.7, 1.3, 1.55), k, (-0.45, 1.15, 0.1), fov=32)
        shot.add(self.kept("living2", lambda: homes.room_set(night=True)))
        shot.add(put(self.who(t, "friend", mood="sad", left="forehead", right="down", nod=0.25), (-0.5, 0, 0.1), 0.35 if i else -0.9))
        if i == 0:
            shot.add(put(self.who(t, "husband", mood="angry", left="raise", right="out",
                                  mouth=0.6 * abs(math.sin(t * 9))), (0.5, 0, 0.1), -0.7))
            s = Soup()
            for j, x in enumerate((-0.25, 0.05, 0.3)):
                s.add(box((x, 0.03 + j * 0.004, 0.65), (0.22, 0.006, 0.28), ry(0.5 * j - 0.4)), WHITE_C, FLAT)
            shot.add(s)
        return shot

    def porch(self, shot, t, look_mood="calm", talk=True):
        self.street(shot, car=False)
        s = Soup()
        s.add(box((0.0, 0.30, 0.02), (1.9, 0.10, 0.42)), rgb(150, 96, 56))
        for x in (-0.85, 0.85):
            s.add(box((x, 0.13, 0.02), (0.08, 0.26, 0.34)), rgb(110, 70, 42))
        shot.add(s)

    def sc_thatha(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.5)
        if i == 0:
            shot = self.cam(vf.GOLDEN, (-1.8, 2.3, 5.0), (-0.4, 1.5, 3.9), k, (0.0, 0.85, 0.1), fov=40)
        else:
            shot = self.cam(vf.GOLDEN, (0.1, 1.2, 2.0), (-0.1, 1.15, 1.6), k, (-0.42, 1.06, 0.1), fov=32)
        self.porch(shot, t)
        shot.add(put(self.who(t, "thatha", sit=0.27, mood="happy", talk=True, right="out", left="lap"), (-0.45, 0, 0.0), 0.4))
        shot.add(put(self.who(t, "suresh", sit=0.27, mood="sad", nod=0.2, left="lap", right="lap"), (0.45, 0, 0.0), -0.4))
        return shot

    def sabha(self, shot, t):
        shot.add(self.kept("palace", palace))
        for j, x in enumerate((-0.75, -0.02, 0.72)):
            shot.add(put(person(t + j, top=((230, 200, 80), (80, 140, 90), (70, 120, 180))[j], bottom=(240, 236, 220),
                                kind="king", crown=1.0, moustache=HAIR, mood="happy", sit=0.0,
                                left="down", right="chest" if j != 1 else "raise"), (x, 0.0, -2.5), 0.0, 0.92))
        for x in (-1.5, 1.5):
            shot.glows.append(((x, 2.6, -2.2), 0.55, 0.7 + 0.2 * math.sin(t * 3 + x)))

    def sc_sabha(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.30, 0.55, 0.78)
        if i == 0:  # the hall from the door
            shot = self.cam(SEPIA, (0.0, 3.0, 6.0), (0.0, 1.9, 4.2), k, (0.0, 1.2, -2.5), fov=44, reach=6.0)
        elif i == 1:  # past the pillars
            shot = self.cam(SEPIA, (-1.4, 1.6, 0.6), (0.9, 1.5, 0.2), k, (0.0, 1.0, -2.5), fov=40, reach=6.0)
        elif i == 2:  # over his shoulder
            shot = self.cam(SEPIA, (0.75, 1.85, 3.2), (0.6, 1.7, 2.6), k, (0.0, 1.1, -2.0), fov=38, reach=6.0)
        else:  # his face
            shot = self.cam(SEPIA, (-0.15, 1.32, -0.2 + 2.0), (-0.05, 1.30, 1.45), k, (0.1, 1.24, 0.5), fov=30)
        self.sabha(shot, t)
        yaw = 0.0 if i == 3 else math.pi
        shot.add(put(self.who(t, "duryodhana", mood="angry" if i == 3 else "calm"), (0.1, 0, 0.5), yaw))
        return shot

    def sc_envy(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.BLOOD, (-0.35, 0.75, 2.6), (-0.15, 0.95, 2.0), k, (0.1, 1.15, 0.5), fov=36)
        else:
            shot = self.cam(vf.BLOOD, (0.3, 1.30, 2.0), (0.15, 1.30, 1.65), k, (0.1, 1.27, 0.5), fov=30)
        self.sabha(shot, t)
        shot.add(put(self.who(t, "duryodhana", mood="angry", talk=True, left="chest", right="point" if i == 0 else "raise"),
                     (0.1, 0, 0.5), 0.0))
        return shot

    def sc_dice(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.5)
        if i == 0:
            shot = self.cam(vf.BLOOD, (1.6, 2.2, 3.4), (0.6, 2.0, 2.8), k, (0.0, 0.6, 0.0), fov=38)
        else:  # the dice themselves
            shot = self.cam(vf.BLOOD, (0.0, 1.5, 1.1), (0.0, 1.2, 0.85), k, (0.0, 0.52, 0.2), fov=34)
        shot.add(self.kept("palace", palace))
        shot.add(table((0, 0, 0.2), 1.1, 0.42, (170, 40, 50)))
        s = Soup()
        roll = max(0.0, 1.0 - u / (d * 0.75))
        for j, x in enumerate((-0.14, 0.14)):
            die = Soup()
            die.add(box((0, 0, 0), (0.13, 0.13, 0.13)), WHITE_C)
            for dx, dz in ((-0.03, -0.03), (0.03, 0.03), (0.0, 0.0)):
                die.add(ball((dx, 0.068, dz), (0.014, 0.006, 0.014)), INK, FLAT)
            die = die.moved(cast.about((0, 0, 0), rx(roll * (14 + j * 3)) @ ry(roll * 9 + j)))
            s.extend(vc.moved(die, (x * (1 + roll), 0.515 + 0.35 * roll * abs(math.sin(u * 9 + j)), 0.2)))
        shot.add(s)
        shot.add(put(self.who(t, "duryodhana", sit=0.40, mood="proud", right="give"), (0.0, 0, -0.55), 0.0))
        return shot

    def sc_war(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.BLOOD, (-2.6, 2.4, 4.2), (1.8, 1.8, 3.8), k, (0.0, 0.6, -1.2), fov=42, reach=6.0)
        else:  # all gone: one crown in the dust
            shot = self.cam(vf.STORM, (0.0, 1.5, 2.6), (0.0, 0.6, 1.35), k, (0.0, 0.15, 0.2), fov=36)
        shot.add(self.kept("field", battlefield))
        c = Soup()
        vc.crown(c, (0, 0, 0), 1.0)
        shot.add(put(c, (0.0, 0.05, 0.2), 0.4, 1.0, roll=0.55))
        if i == 0:
            shot.add(put(self.who(t, "duryodhana", mood="sad", crown=0.0, sit=0.40, nod=0.4, left="down", right="forehead"),
                         (0.3, 0, -1.0), -0.3))
        return shot

    def sc_lesson(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.28, 0.52, 0.76)
        if i == 0:
            shot = self.cam(vf.GOLDEN, (0.3, 1.22, 2.0), (0.1, 1.18, 1.6), k, (-0.42, 1.06, 0.1), fov=32)
        elif i == 1:  # the listener
            shot = self.cam(vf.GOLDEN, (-0.35, 1.20, 1.75), (-0.2, 1.15, 1.45), k, (0.45, 1.05, 0.05), fov=32)
        elif i == 2:  # past grandfather to the boy of yesterday
            shot = self.cam(vf.GOLDEN, (-1.5, 1.45, 1.3), (-1.3, 1.4, 1.15), k, (0.3, 0.95, 0.0), fov=38)
        else:
            shot = self.cam(vf.GOLDEN, (0.0, 1.5, 3.6), (0.0, 2.1, 4.8), k, (0.0, 0.85, 0.0), fov=38)
        self.porch(shot, t)
        shot.add(put(self.who(t, "thatha", sit=0.27, mood="calm", talk=True, right="raise" if i == 2 else "out", left="lap"),
                     (-0.45, 0, 0.0), 0.55))
        shot.add(put(self.who(t, "suresh", sit=0.27, mood="worried" if i < 2 else "happy", nod=0.12 if i < 2 else -0.05,
                              left="lap", right="think" if i == 1 else "lap"), (0.45, 0, 0.0), -0.55))
        return shot

    def sc_sorry(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.36, 0.70)
        if i == 0:
            shot = self.cam(vf.GOLDEN, (-0.7, 1.4, 3.0), (-0.3, 1.2, 2.4), k, (0.1, 0.7, 0.15), fov=36)
        elif i == 1:  # her eyes on him
            shot = self.cam(vf.GOLDEN, (0.55, 0.95, 1.5), (0.4, 0.95, 1.25), k, (-0.3, 0.93, 0.2), fov=34)
        else:  # his eyes on her: she smiles
            shot = self.cam(vf.GOLDEN, (-0.3, 1.0, 1.4), (-0.1, 0.95, 1.1), k, (0.45, 0.85, 0.12), fov=30)
        self.study(shot, t)
        shot.add(put(self.who(t, "suresh", sit=0.34, mood="sad" if i < 2 else "happy", talk=True, right="give", left="lap"),
                     (-0.38, 0, 0.2), 0.9))
        shot.add(put(self.who(t, "chinni", mood="happy" if i == 2 else "calm", left="down", right="chest"), (0.42, 0, 0.12), -0.8, 0.68))
        if i == 2:
            shot.glows.append(((0.42, 1.0, 0.0), 0.5, 0.45))
        return shot

    def sc_ask(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.34, 0.70)
        if i == 0:
            shot = self.cam(DAY, (1.7, 1.9, 4.6), (0.4, 1.6, 4.0), k, (-0.2, 0.85, 0.3), fov=38)
        elif i == 1:
            shot = self.cam(DAY, (0.05, 1.35, 1.5), (-0.15, 1.33, 1.3), k, (-0.72, 1.24, 0.45), fov=30)
        else:
            shot = self.cam(DAY, (-1.55, 1.6, 1.6), (-1.45, 1.55, 1.45), k, (0.0, 1.12, 0.3), fov=36)
        self.street(shot)
        shot.add(put(self.who(t, "suresh", mood="happy", talk=True, right="chest" if i else "out"), (-0.72, 0, 0.45), 0.85))
        shot.add(put(self.who(t, "ramesh", mood="happy", right="chest" if i < 2 else "out", nod=0.1 * max(0, math.sin(t * 3))),
                     (0.05, 0, 0.3), -0.65))
        return shot

    def sc_sleep(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.NIGHT, (-1.2, 1.6, 1.3), (-1.05, 1.4, 1.0), k, (-0.45, 0.72, 0.0), fov=32)
        else:
            shot = self.cam(vf.NIGHT, (-0.1, 1.8, 3.4), (0.4, 2.5, 5.2), k, (0.2, 1.0, -0.6), fov=38)
        self.bed_scene(shot, t, asleep=True)
        shot.add(office.clock((-0.55, 1.75, -1.44), 10.0, 0.24))
        return shot

    def sc_stay(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.26, 0.50, 0.74)
        if i == 0:  # the fire is in one's own house
            shot = self.cam(vf.BLOOD, (-1.2, 1.6, 4.6), (0.0, 1.4, 3.9), k, (0.0, 1.0, -0.6), fov=40)
            self.street(shot, car=False)
            for j in range(5):
                shot.glows.append(((-1.2 + 0.6 * j, 0.7 + 0.25 * math.sin(t * 7 + j), -1.2), 0.55, 0.8 + 0.4 * math.sin(t * 9 + j * 2)))
            shot.add(put(self.who(t, "suresh", mood="worried", left="chest"), (-0.3, 0, 0.6), 0.2))
            return shot
        if i == 1:
            shot = self.cam(vf.GOLDEN, (0.3, 1.6, 3.6), (0.0, 1.45, 3.0), k, (0.0, 0.9, 0.0), fov=38)
        else:  # three good things: the three he loves
            shot = self.cam(vf.GOLDEN, (-1.0 if i == 2 else 1.0, 1.5, 3.4), (0.0, 1.35, 3.0), k, (0.0, 0.85, 0.0), fov=38)
        shot.add(self.kept("living", living))
        shot.add(put(self.who(t, "thatha", mood="happy", left="chest"), (-0.82, 0, -0.15), 0.25))
        shot.add(put(self.who(t, "suresh", mood="happy"), (-0.22, 0, 0.1), 0.05))
        shot.add(put(self.who(t, "lakshmi", mood="happy", right="chest"), (0.42, 0, 0.05), -0.1))
        shot.add(put(self.who(t, "chinni", mood="happy", right="wave"), (0.82, 0, 0.42), -0.2, 0.68))
        return shot

    def over_stay(self, image, t, u, d):
        i, _, s = self.parts(u, d, 0.26, 0.50, 0.74)
        n = 0 if i < 2 else 1 + min(2, int((u - d * 0.50) / (d * 0.16)))
        for j in range(n):
            text = ("1. కుటుంబం", "2. ఆరోగ్యం", "3. ప్రశాంతత")[j]
            key = ("good", j)
            if key not in self.cache:
                layer = Image.new("RGBA", (W, H))
                dr = ImageDraw.Draw(layer)
                y = 170 + j * 98
                dr.rounded_rectangle([290, y, 790, y + 86], radius=43, fill=(20, 90, 50, 225), outline=(240, 186, 60, 255), width=4)
                dr.text((540, y + 43), text, font=vf.font(58, 800), fill=(255, 255, 255), anchor="mm")
                self.cache[key] = self.flatten(layer)
            image = self.over(image, self.cache[key])
        return image

    def sc_bless(self, t, u, d):
        shot = self.cam(vf.COSMIC, (0.0, 1.5, 4.2), (0.0, 1.3, 3.2), u / d, (0.0, 1.05, 0.0), fov=38)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-p", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 1.3, -0.8), 1.0))
        shot.add(put(self.who(t, "thatha", mood="happy", talk=False, left="fold", right="fold", closed=True), (0, 0.0, 0.0)))
        shot.add(cast.petals(u * 0.9))
        return shot

    def ending(self, t, u, d):
        shot = self.cam(vf.GOLDEN, (0.0, 1.8, 5.2), (0.0, 1.5, 4.2), u / d, (0.0, 0.9, 0.0), fov=38)
        self.street(shot, car=False)
        shot.add(put(self.who(t, "thatha", mood="happy", left="chest"), (-0.85, 0, -0.05), 0.2))
        shot.add(put(self.who(t, "suresh", mood="happy", right="wave"), (-0.22, 0, 0.2), 0.0))
        shot.add(put(self.who(t, "lakshmi", mood="happy"), (0.42, 0, 0.1), -0.1))
        shot.add(put(self.who(t, "chinni", mood="happy", right="wave"), (0.85, 0, 0.45), -0.2, 0.68))
        shot.add(cast.petals(u * 0.9))
        return shot

    sc_end_yt = sc_end_meta = ending

    CARDS = {"cold": "రాత్రి 2:00", "car": "ఉదయం... పక్కింట్లో", "wife": "ఇంట్లో", "loan": "వారం తర్వాత", "emi": "నెల తర్వాత",
             "thatha": "ఆ సాయంత్రం", "sabha": "మహాభారతం", "war": "కురుక్షేత్రం", "sorry": "మరుసటి రోజు", "sleep": "ఆ రాత్రి"}

    def frame(self, t: float) -> np.ndarray:
        self.now = t
        k = max(i for i in range(len(self.order)) if t >= self.cuts[i] - 1e-6)
        name = self.order[k]
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        made = getattr(self, f"sc_{name}")(t, u, d)
        vp = camera(made.eye, made.target, made.fov)
        image = self.renderer.render([s.arrays() for s in made.soups if s.items], vp, made.eye, made.focus, made.reach, made.look)
        for point, radius, strength in made.glows:
            x, y, dist = project(vp, point)
            if dist > 0.1 and strength > 0.02:
                r = int(radius / math.tan(math.radians(made.fov) / 2) * H / 2 / dist * 1.5)
                x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r), max(0, int(y) - r), min(H, int(y) + r)
                if r >= 8 and x1 - x0 >= 4 and y1 - y0 >= 4:
                    gx = (np.arange(x0, x1, 4, dtype=np.float32) - x) / r
                    gy = (np.arange(y0, y1, 4, dtype=np.float32) - y) / r
                    fall = np.clip(1 - np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2), 0, 1) ** 2
                    light = np.clip(fall[..., None] * np.array([60, 170, 235], np.float32) * strength, 0, 255).astype(np.uint8)
                    image[y0:y1, x0:x1] = cv2.add(image[y0:y1, x0:x1], cv2.resize(light, (x1 - x0, y1 - y0)))
        image = (image * self.vignette).astype(np.uint8)
        over = getattr(self, f"over_{name}", None)
        if over:
            image = over(image, t, u, d)
        if name in self.CARDS and u < 2.4:
            image = self.card(image, self.CARDS[name], min(1.0, u / 0.25, (2.4 - u) / 0.3))
        image = self.draw_words(image, t)
        if name in self.CARDS and k and u < 0.3:  # through black between acts
            image = (image * max(0.0, u / 0.3)).astype(np.uint8)
        if k + 1 < len(self.order) and self.order[k + 1] in self.CARDS and d - u < 0.22:
            image = (image * max(0.0, (d - u) / 0.22)).astype(np.uint8)
        return image


# ---------------------------------------------------------------- sound
def soundtrack(film: Film):
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def cut(name):
        return film.cuts[film.order.index(name)]

    bright, dark = ("F", "C", "Dm", "Bb"), ("Dm", "Bb", "Gm", "Am")
    p = trance.Part
    parts = [p(0.0, cut("car"), dark, pad=1.2, bright=(0.15, 0.35), arp=0.3, step=2),
             p(cut("car"), cut("burn"), bright, pad=0.9, bright=(0.5, 0.8), arp=0.6, step=2),
             p(cut("burn"), cut("loan"), dark, pad=1.1, bright=(0.2, 0.55), arp=0.45, bass=0.5),
             p(cut("loan"), cut("emi"), bright, pad=0.9, bright=(0.5, 0.8), arp=0.7, bass=0.6, kick=0.5, beat="half"),
             p(cut("emi"), cut("thatha"), dark, pad=1.2, bright=(0.14, 0.4), arp=0.35, step=2),
             p(cut("thatha"), cut("sabha"), bright, pad=1.2, bright=(0.25, 0.45), arp=0.25, step=2),
             p(cut("sabha"), cut("war"), dark, pad=1.0, bright=(0.3, 0.8), arp=0.6, bass=0.6, kick=0.6, beat="half"),
             p(cut("war"), cut("lesson"), dark, pad=1.4, bright=(0.15, 0.5), arp=0.3, bass=0.7),
             p(cut("lesson"), cut("stay"), bright, pad=1.2, bright=(0.35, 0.65), arp=0.45, step=2),
             p(cut("stay"), n / rate, bright, pad=1.3, bright=(0.5, 0.9), arp=0.6, bass=0.4)]
    hits = [("impact", 0.02, 0.45), ("impact", cut("why") + 0.55 * (cut("car") - cut("why")), 0.6), ("impact", cut("burn") + 1.6, 0.55),
            ("swell", cut("loan"), 1.0), ("impact", cut("emi"), 0.6), ("swell", cut("sabha"), 1.4), ("crash", cut("sabha"), 0.4),
            ("impact", cut("envy"), 0.7), ("impact", cut("war"), 0.8), ("swell", cut("stay"), 1.4)]
    music = trance.render(n / rate, parts, hits)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    music *= ducking(music, voice, rate, under=11.0)[:, None]
    fx = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)

    def add(at, piece, level):
        a = int(max(0.0, at) * rate)
        if a < n:
            fx[a: a + len(piece)] += piece[: n - a] * level

    for name in ("cold", "why", "emi"):  # a restless heart
        beat, end = cut(name), cut(name) + (film.cuts[film.order.index(name) + 1] - cut(name)) - 0.4
        while beat < end:
            add(beat, rk.thump(rate, 100), 0.22)
            add(beat + 0.25, rk.thump(rate, 124), 0.15)
            beat += 0.9
    tick = (rng.uniform(-1, 1, int(rate * 0.012)) * np.linspace(1, 0, int(rate * 0.012)) ** 3).astype(np.float32)
    for name in ("cold", "sleep"):
        at, end = cut(name), film.cuts[film.order.index(name) + 1]
        while at < end:
            add(at, tick, 0.16)
            at += 1.0
    tt = np.arange(int(rate * 0.28)) / rate
    horn = (np.sign(np.sin(2 * np.pi * 415 * tt)) + np.sign(np.sin(2 * np.pi * 523 * tt))).astype(np.float32) * 0.5
    add(cut("car") + 0.05, horn, 0.07)
    add(cut("car") + 0.45, horn, 0.07)
    loan = cut("loan") + 0.5 * (film.cuts[film.order.index("loan") + 1] - cut("loan"))
    add(loan + 0.9, horn, 0.06)
    both = voice + fx
    track = music + np.stack([both + 0.08 * room(voice, rate, 41), both + 0.08 * room(voice, rate, 42)], axis=1)
    edge = int(0.8 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


# ---------------------------------------------------------------- cover and files
def cover(film: Film, out: Path) -> None:
    shot = film.cam(vf.BLOOD, (-0.15, 1.35, 2.5), (-0.15, 1.35, 2.5), 0.0, (-0.1, 1.05, 0.0), fov=40)
    film.street(shot, new=(30, 60, 150), x=0.95)
    shot.add(put(person(0.0, **{**WHO["suresh"], "left": "chest", "right": "think"}, mood="angry"), (-0.24, 0, 0.55), 0.25))
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    image = Image.fromarray(cv2.cvtColor((frame * film.vignette).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(image)
    d.rounded_rectangle([300, 440, 780, 600], radius=80, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 520), "అసూయ", font=vf.font(108, 800), fill=vf.YELLOW, anchor="mm", stroke_width=4, stroke_fill=vf.INKED)
    for text, y, size, colour in (("పక్కవాడి కారు", 1270, 128, vf.WHITE), ("నిద్ర దోచేసింది!", 1425, 134, vf.YELLOW)):
        f, size = vf.fitted(text, size, 940)
        d.text((540, y), text, font=f, fill=colour, anchor="mm", stroke_width=max(8, size // 9), stroke_fill=vf.INKED)
    image.convert("RGB").save(out, quality=93)


def load(out: Path, end: str) -> Film:
    voice, rate = narration.read(str(out / f"voice_{end}.wav"))
    return Film(voice, rate, json.loads((out / f"cues_{end}.json").read_text(encoding="utf-8")))


def render(out: Path) -> None:
    work = out / "work"
    work.mkdir(parents=True, exist_ok=True)
    for end, target in (("yt", "youtube.mp4"), ("meta", "meta.mp4")):
        film = load(out, end)
        frames = [round(c * FPS) for c in film.cuts[:-1]] + [math.ceil(film.length * FPS)]
        parts = []
        for k, (first, last) in enumerate(itertools.pairwise(frames)):
            name = film.order[k]
            parts.append(work / f"{k:02d}_{name}.mp4")
            if not parts[-1].exists():
                temp = parts[-1].with_name("tmp_" + parts[-1].name)
                encode(film, first, last, temp)
                temp.rename(parts[-1])
                print(f"{end} shot {k} {name}: {last - first} frames", flush=True)
        listing = work / f"list_{end}.txt"
        listing.write_text("".join(f"file '{p.name}'\n" for p in parts))
        vf.write_stereo(work / f"sound_{end}.wav", *soundtrack(film))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                        "-i", str(work / f"sound_{end}.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(out / target)], check=True)
        print(f"{target}: {film.length:.1f} s", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("timing", "stills", "render", "cover"))
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--at", default="")
    args = ap.parse_args()
    if args.what == "timing":
        timing(args.dir)
    elif args.what == "render":
        render(args.dir)
    elif args.what == "cover":
        cover(load(args.dir, "meta"), args.dir / "thumb.jpg")
    else:
        film = load(args.dir, "meta")
        st = args.dir / "st"
        st.mkdir(exist_ok=True)
        for item in filter(None, args.at.split(",")):
            name, _, share = item.partition(":")
            k = film.order.index(name)
            t = film.cuts[k] + float(share) * (film.cuts[k + 1] - film.cuts[k])
            cv2.imwrite(str(st / f"{name}_{share}.jpg"), film.frame(t))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
