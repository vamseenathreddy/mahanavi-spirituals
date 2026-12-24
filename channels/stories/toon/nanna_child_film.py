"""Nanna, told by his little daughter, who has no mother: the things people do not notice about him, the
night the pressure stops his heart, and what she tells him afterwards. Twenty-two scenes and one child's
voice from end to end. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.nanna_child_film --voices DIR --out film.mp4 [--work DIR]
  python3 -m channels.stories.toon.nanna_child_film --voices DIR --stills DIR [--at 1,2]

--voices holds leda_a.wav to leda_d.wav, as the voice-sample workflow makes them (--voice cast).
The score is trance, synthesised in trance.py.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone
from channels.stories.toon import cast, climax, family, homes, office, trance, wedding
from channels.stories.toon import nanna_film as nf
from channels.stories.toon.engine import (
    F32,
    Renderer,
    Soup,
    ball,
    box,
    camera,
    frustum,
    lathe,
    place,
    project,
    rgb,
    rx,
    ry,
    rz,
    torus,
    tube,
    unit,
    v3,
)
from channels.stories.toon.film import (
    FPS,
    H,
    Shot,
    W,
    clamp,
    ease,
    encode,
    lettering,
    mix,
    put,
)
from channels.stories.toon.squirrel_film import levelled, phrase_captions, stretched
from mahanavi.video.rashi_2027_table import font

STORY = Path(__file__).parents[1] / "nanna_child.json"
HOLDS = {"fever": 0.45, "repu": 0.45, "fall": 0.25, "ward": 0.55, "doctor": 0.5, "sorry": 0.35, "again": 0.35}  # silence before
AFTER = {"chest": 0.55, "fall": 0.65, "repu": 0.6}  # how long a picture stays when its words are over (0.1 if not here)
FIRST_HOLD, HOLD, TAIL = 0.2, 0.15, 3.0
SAY_Y = 1330
CAPTION_Y: dict = {}
WHITE, YELLOW, PINK, BLUE = nf.WHITE, nf.YELLOW, nf.PINK, nf.BLUE
# what he said, as she remembers it
HIS = ("బాగా తిను", "గ్యాస్‌లేమ్మా", "రేపు తెచ్చుకుంటాలే", "నాకేం కాలేదమ్మా", "రేపే ఇంటికి", "రేపు వస్తా అమ్మా")
# what she says to him
TO_HIM = ("పడుకోలేదు నాన్నా", "కళ్ళు మూసుకున్నట్టు", "నటించాను", "నాకు జడ", "ఎవరు వేస్తారు", "నాకు నాన్న", "మళ్ళీ కావాలి",
          "క్షమించు", "అమ్మ లేని లోటు", "పూడ్చలేకపోయాను", "నా కడుపున", "పుట్టు నాన్నా", "అమ్మనై", "నిన్ను చూసుకుంటాను")
KEY = ("మా నాన్నే నాకు అమ్మ", "దేవుడి", "జడ వేయడం", "మా నాన్న.", "ఒక్కడే", "నేను చూశాను", "ముక్కలన్నీ", "కాలర్", "నవ్వేసేవాడు",
       "పట్టించుకునేవాడు", "పట్టించుకోలేదు", "పడిపోయాడు", "రేపన్నదే", "ఆగిపోయిందని", "ఆఖరి చీటీ", "తప్పు", "చూడలేనేమో", "కావాలి")
HEAVY = ("మా నాన్నే నాకు అమ్మ", "ఎప్పటికీ రాలేదు", "పడిపోయాడు", "క్షమించు", "పుట్టు నాన్నా", "చూడలేనేమో")

MORNING = {"sun": v3(0.46, 0.38, 0.26), "sky_light": v3(0.70, 0.64, 0.62), "ground_light": v3(0.56, 0.46, 0.38),
           "to_sun": unit(v3(-0.45, 0.55, 0.70)), "fog_most": 0.0}
DESK = nf.DESK
DAD = nf.DAD
BRAID_AT = v3(-0.86, 0.0, 0.12)  # where she stands for her plaits
STOOL_AT = v3(-0.86, 0.0, -0.22)  # and where he sits to tie them
STEEL, STEEL_DARK, BRASS = rgb(206, 212, 222), rgb(150, 156, 170), rgb(214, 168, 66)
WOOD, WOOD_DARK = rgb(150, 100, 60), rgb(104, 66, 40)
MARIGOLD, JASMINE, ROSE = rgb(250, 160, 30), rgb(250, 250, 240), rgb(222, 50, 86)
CURRY = ((0.060, 0.040, rgb(128, 52, 120), 0.032), (0.012, 0.072, rgb(236, 196, 84), 0.030), (0.098, 0.004, rgb(88, 148, 58), 0.026),
         (0.038, 0.012, rgb(240, 118, 28), 0.027), (0.084, 0.072, rgb(204, 44, 40), 0.027), (0.004, 0.036, rgb(236, 196, 84), 0.024),
         (0.070, -0.034, rgb(128, 52, 120), 0.027))


# ---------------------------------------------------------------- the story and the voice
def story() -> list[dict]:
    return json.loads(STORY.read_text(encoding="utf-8"))["scenes"]


def voice_track(folder: Path) -> tuple[np.ndarray, int, list[float], list[float], list[float]]:
    """each recording cut into its own scenes and set out with room to feel them: the sound, its rate, and
    for every scene the second its picture starts and its words start and end"""
    scenes, rate = story(), 0
    pieces: dict[str, np.ndarray] = {}
    for voice, take in dict.fromkeys((s["voice"], s["take"]) for s in scenes):
        clip, rate = narration.read(str(folder / f"{voice.lower()}_{take}.wav"))
        mine = [s for s in scenes if (s["voice"], s["take"]) == (voice, take)]
        says, before = [s["say"] for s in mine], 0.0
        spans = nf.sobs_move_on(clip, rate, nf.scene_spans(clip, rate, says), says)
        for scene, (a, b) in zip(mine, spans, strict=True):
            pace = len(narration.words_only(scene["say"])) / (b - a)
            if scene["say"].startswith("<"):
                a = nf.lead_in(clip, rate, before, a)
            before = b
            piece = clip[max(0, int((a - 0.06) * rate)): int((b + 0.15) * rate)]
            piece = levelled(stretched(piece, rate, max(nf.SLOWEST, min(1.0, nf.PACE / pace))), rate)
            piece = narration.shorten_silence(piece, rate, keep=0.56).copy()
            fade = int(0.02 * rate)
            piece[:fade] *= np.linspace(0, 1, fade)
            piece[-fade:] *= np.linspace(1, 0, fade)
            pieces[scene["key"]] = piece
    joined, cuts, starts, ends, at = [], [], [], [], 0.0
    for i, scene in enumerate(scenes):
        hold = FIRST_HOLD if i == 0 else HOLD + HOLDS.get(scene["key"], 0.0)
        cuts.append(0.0 if i == 0 else at + AFTER.get(scenes[i - 1]["key"], 0.1))
        joined += [np.zeros(int(hold * rate), np.float32), pieces[scene["key"]]]
        at += int(hold * rate) / rate
        starts.append(at)
        at += len(pieces[scene["key"]]) / rate
        ends.append(at)
    joined.append(np.zeros(int(TAIL * rate), np.float32))
    return np.concatenate(joined).astype(np.float32), rate, cuts, starts, ends


# ---------------------------------------------------------------- things this story needs
def photo_frame(picture: Soup, at, k: float = 1.0, yaw: float = 0.0, pitch: float = 0.0) -> Soup:
    """a framed photograph, standing or held, k times the size of the one on the table"""
    s = Soup()
    s.add(box((0, 0, -0.050), (0.560, 0.700, 0.040)), rgb(120, 76, 40), 2)
    s.add(box((0, 0, -0.030), (0.510, 0.650, 0.020)), BRASS)
    s.add(box((0, 0, -0.018), (0.455, 0.595, 0.006)), rgb(158, 192, 226), 1)
    s.add(box((0, 0.150, -0.014), (0.455, 0.296, 0.003)), rgb(182, 212, 240), 1)
    m = np.eye(4, dtype=F32)
    m[:3, :3] = np.diag([0.86, 0.86, 0.14])
    m[:3, 3] = v3(0, -0.2975 - 0.900 * 0.86, 0.030)
    s.extend(picture.moved(m))
    return s.moved(place(at, yaw, k, pitch))


def hung_garland(at, k: float) -> Soup:
    """flowers looped down the two sides of a frame and under it"""
    s = Soup()
    x, y, z = at
    for sx in (-1, 1):
        for i in range(17):
            f = i / 16
            px = sx * (0.280 + 0.050 * math.sin(f * math.pi) - 0.280 * max(0.0, f - 0.62) / 0.38)
            py = 0.335 - 0.700 * min(1.0, f / 0.80)
            colour = (MARIGOLD, MARIGOLD, JASMINE, MARIGOLD, ROSE)[i % 5]
            s.add(ball((x + px * k, y + py * k, z + 0.06 * k * f), (0.030 * k, 0.030 * k, 0.026 * k), detail=(10, 8)), colour)
    for i in range(3):
        s.add(ball((x, y - (0.40 + 0.032 * i) * k, z + 0.07 * k), (0.024 * k,) * 3, detail=(8, 6)), (ROSE, JASMINE)[i % 2])
    return s


def little_flame(at, t: float) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    flick = 1 + 0.12 * math.sin(t * 13 + at[0] * 7) + 0.07 * math.sin(t * 29 + at[0])
    s.add(ball(at + v3(0, 0.024 * flick, 0), (0.013, 0.032 * flick, 0.013), detail=(10, 8)), rgb(255, 170, 40), 1)
    s.add(ball(at + v3(0, 0.016, 0.006), (0.006, 0.015, 0.006), detail=(8, 6)), rgb(255, 238, 170), 1)
    return s


LAMPS_AT = ((-0.30, 0.806, -0.30), (0.30, 0.806, -0.30))


def shrine_both(his: Soup | None = None) -> Soup:
    """both of them now, side by side, each with a garland and a lamp; `his` gives another photograph of him"""
    s = Soup()
    s.add(box((0, -0.050, 0.4), (8.0, 0.10, 6.0)), rgb(120, 82, 60), 5)
    s.add(box((0, 1.75, -0.86), (7.4, 3.6, 0.1)), rgb(150, 106, 96), 5)
    s.add(box((0, 0.715, -0.50), (1.30, 0.050, 0.52)), WOOD_DARK, 2)
    s.add(box((0, 0.744, -0.50), (1.32, 0.010, 0.54)), rgb(244, 238, 224), 10)
    s.add(box((0, 0.550, -0.233), (1.32, 0.390, 0.012)), rgb(244, 238, 224), 10)
    for y, high in ((0.395, 0.030), (0.440, 0.008)):
        s.add(box((0, y, -0.224), (1.32, high, 0.004)), BRASS, 1)
    for x, picture in ((-0.285, family.amma_bust()), (0.285, his or family.bust(young=True))):
        s.extend(photo_frame(picture, (x, 1.075, -0.62), 0.78))
        s.extend(hung_garland((x, 1.075, -0.60), 0.78))
    for x, _, z in LAMPS_AT:
        s.add(lathe([(0.0, 0.0), (0.040, 0.002), (0.024, 0.012), (0.016, 0.028), (0.050, 0.044), (0.056, 0.056), (0.044, 0.054),
                     (0.0, 0.046)], (x, 0.748, z), sides=28), BRASS)
    rng = np.random.default_rng(17)
    for i in range(30):
        x, z = rng.uniform(-0.60, 0.60), rng.uniform(-0.40, -0.26)
        if abs(abs(x) - 0.30) < 0.07:
            continue
        s.add(ball((x, 0.755, z), (0.019, 0.005, 0.012), ry(rng.uniform(0, 3.1)), detail=(8, 5)), (MARIGOLD, ROSE, JASMINE)[i % 3])
    return s


def kitchen_set() -> Soup:
    """the little kitchen at sunrise, with the counter between him and us"""
    s = Soup()
    s.add(box((0, -0.050, 0.4), (8.0, 0.10, 6.0)), rgb(150, 104, 70), 5)
    s.add(box((0, 1.75, -1.00), (7.4, 3.6, 0.1)), rgb(238, 214, 170), 5)
    wx, wy = -0.40, 1.68
    s.add(box((wx, wy, -0.945), (0.62, 0.66, 0.010)), rgb(150, 204, 246), 1)
    s.add(box((wx, wy - 0.175, -0.938), (0.62, 0.31, 0.004)), rgb(255, 206, 150), 1)
    s.add(ball((wx - 0.12, wy - 0.10, -0.934), (0.072, 0.072, 0.004)), rgb(255, 238, 150), 1)
    for dx in (-0.31, 0.0, 0.31):
        s.add(box((wx + dx, wy, -0.928), (0.028, 0.68, 0.030)), WOOD, 2)
    for dy in (-0.33, 0.0, 0.33):
        s.add(box((wx, wy + dy, -0.926), (0.64, 0.028, 0.030)), WOOD, 2)
    s.add(box((0.46, 1.70, -0.90), (0.66, 0.030, 0.18)), WOOD, 2)  # a shelf of steel jars
    for x, high in ((0.22, 0.17), (0.38, 0.13), (0.54, 0.19), (0.70, 0.12)):
        s.add(frustum((x, 1.715, -0.90), (x, 1.715 + high, -0.90), 0.060, 0.060, sides=18), STEEL)
        s.add(frustum((x, 1.715 + high, -0.90), (x, 1.740 + high, -0.90), 0.064, 0.048, sides=18), STEEL_DARK)
    for x in (0.62, 0.74):  # ladles on their hooks
        s.add(tube([v3(x, 1.54, -0.93), v3(x, 1.30, -0.93)], 0.008, sides=6), STEEL_DARK)
        s.add(ball((x, 1.28, -0.93), (0.036, 0.040, 0.012)), STEEL_DARK)
    s.add(box((0, 0.420, 0.40), (2.6, 0.840, 0.44)), rgb(108, 146, 134), 5)
    for x in (-0.86, -0.29, 0.29, 0.86):
        s.add(box((x, 0.420, 0.624), (0.52, 0.700, 0.010)), rgb(132, 170, 156), 5)
        s.add(box((x + 0.19, 0.610, 0.636), (0.018, 0.100, 0.012)), BRASS)
    s.add(box((0, 0.858, 0.40), (2.68, 0.036, 0.52)), rgb(78, 72, 80), 2)
    s.add(box((0.10, 0.900, 0.40), (0.46, 0.048, 0.30)), rgb(44, 46, 58))  # the stove
    for x in (-0.02, 0.22):
        s.add(torus((x, 0.928, 0.40), 0.068, 0.010, n=28, k=6), STEEL_DARK)
    pan = (-0.02, 0.936, 0.40)
    s.add(lathe([(0.0, 0.0), (0.070, 0.006), (0.116, 0.040), (0.136, 0.084), (0.124, 0.084), (0.106, 0.046), (0.0, 0.022)], pan,
                sides=36), rgb(74, 78, 94))
    rng = np.random.default_rng(5)
    for i in range(34):
        a, r = rng.uniform(0, math.tau), 0.090 * math.sqrt(rng.uniform(0, 1))
        s.add(ball((pan[0] + r * math.cos(a), 0.983 + rng.uniform(0, 0.008), pan[2] + r * math.sin(a)), (0.020, 0.012, 0.016),
                   ry(rng.uniform(0, 3)), detail=(8, 5)), (rgb(240, 180, 40), rgb(96, 150, 60), rgb(220, 70, 40))[i % 3])
    for x, colour in ((-0.62, rgb(240, 180, 60)), (-0.74, rgb(200, 60, 50))):  # tins of spice
        s.add(frustum((x, 0.876, 0.30), (x, 0.990, 0.30), 0.042, 0.042, sides=16), colour)
        s.add(frustum((x, 0.990, 0.30), (x, 1.008, 0.30), 0.046, 0.046, sides=16), STEEL_DARK)
    return s


def chit(at, yaw: float = 0.0) -> Soup:
    s = Soup()
    s.add(box((0, 0, 0), (0.092, 0.060, 0.003)), rgb(255, 250, 232), 1)
    for y in (0.012, -0.006):
        s.add(box((0, y, 0.0025), (0.064, 0.006, 0.001)), rgb(50, 80, 170), 1)
    s.add(ball((0.028, -0.020, 0.003), (0.008, 0.007, 0.002)), rgb(226, 40, 60), 1)
    return s.moved(place(at, yaw))


def comb(at, roll: float = 0.0) -> Soup:
    s = Soup()
    pink = rgb(236, 72, 140)
    s.add(box((0, 0.012, 0), (0.110, 0.018, 0.012)), pink)
    for i in range(12):
        s.add(box((-0.050 + 0.0091 * i, -0.014, 0), (0.004, 0.040, 0.008)), pink)
    return s.moved(place(at, 0.0, 1.0, 0.0, roll))


def meal_plate(at, pieces: int, drop: tuple = ()) -> Soup:
    """rice with its pool of gravy; `pieces` of vegetable lie in it, and `drop` holds how high each one
    still is as it falls in"""
    s = Soup()
    s.add(lathe([(0.0, 0.006), (0.140, 0.008), (0.168, 0.026), (0.178, 0.030), (0.170, 0.034), (0.138, 0.016), (0.0, 0.014)],
                sides=44), STEEL)
    s.extend(climax.rice_heap(v3(-0.050, 0.024, -0.020), 0.082, 0.038, 23, 70))
    s.add(ball((0.046, 0.019, 0.030), (0.086, 0.008, 0.078), detail=(30, 8)), rgb(216, 112, 30))
    for i in range(pieces):
        dx, dz, colour, r = CURRY[i]
        high = drop[i] if i < len(drop) else 0.0
        s.add(ball((dx, 0.034 + high, dz), (r, r * 0.72, r * 0.9), ry(i * 1.3), detail=(16, 10)), colour)
    return s.moved(place(at, 0.0, 0.80))


def report(at, yaw: float = 0.0) -> Soup:
    """the doctor's report he never read: a red cross, and the line of a heart"""
    s = Soup()
    s.add(box((0, 0, 0), (0.190, 0.003, 0.240)), rgb(250, 250, 252), 1)
    for w, h_ in ((0.040, 0.012), (0.012, 0.040)):
        s.add(box((-0.060, 0.0035, -0.082), (w, 0.001, h_)), rgb(226, 40, 50), 1)
    for z in (-0.030, 0.000, 0.030):
        s.add(box((0.0, 0.003, z), (0.140, 0.001, 0.006)), rgb(120, 130, 160), 1)
    pts = [v3(-0.075, 0.004, 0.075), v3(-0.035, 0.004, 0.075), v3(-0.022, 0.004, 0.050), v3(-0.006, 0.004, 0.100),
           v3(0.010, 0.004, 0.060), v3(0.022, 0.004, 0.075), v3(0.075, 0.004, 0.075)]
    s.add(tube(pts, 0.0035, sides=4), rgb(226, 40, 50), 1)
    return s.moved(place(at, yaw))


def medicine_box(at, yaw: float = 0.0, colour=None) -> Soup:
    s = Soup()
    s.add(box((0, 0.026, 0), (0.130, 0.052, 0.074)), rgb(248, 248, 250))
    s.add(box((0, 0.053, -0.018), (0.130, 0.002, 0.022)), colour if colour is not None else rgb(60, 130, 220), 1)
    for w, h_ in ((0.028, 0.009), (0.009, 0.028)):
        s.add(box((0.040, 0.0535, 0.012), (w, 0.001, h_)), rgb(226, 40, 50), 1)
    return s.moved(place(at, yaw))


def shawl(lift: float) -> Soup:
    """a shawl over his back and shoulders, in his own standing shape; lift holds it just above him"""
    s = Soup()
    cloth, edge = rgb(150, 44, 60), rgb(240, 190, 80)
    oid = s.add(ball((0, 1.095 + lift, -0.080), (0.268, 0.086, 0.125), detail=(36, 20)), cloth, 10)
    s.add(ball((0, 0.960 + lift, -0.105), (0.232, 0.185, 0.090), detail=(30, 18)), cloth, 10, oid=oid)
    for sx in (-1, 1):
        s.add(tube([v3(sx * 0.205, 1.140 + lift, -0.020), v3(sx * 0.262, 1.040 + lift, 0.025), v3(sx * 0.270, 0.900 + lift, 0.030)],
                   0.050, sides=12, flat_axis=(1, 0, 0), flat=0.40), cloth, 10, oid=oid)
    for y, z in ((0.870, -0.196), (0.930, -0.199)):
        s.add(tube([v3(-0.200, y + lift, z + 0.055), v3(-0.110, y + lift, z), v3(0.0, y + lift, z - 0.008), v3(0.110, y + lift, z),
                    v3(0.200, y + lift, z + 0.055)], 0.011, sides=6), edge)
    return s


def tinted(soup: Soup, colour, k: float) -> Soup:
    """the same shapes washed towards one colour: someone remembered, not there"""
    out = Soup()
    c = np.asarray(colour, F32)
    out.items = [(p, n, col * (1 - k) + c * k, i, m) for p, n, col, i, m in soup.items]
    return out


def worn_spectacles(at, k: float) -> Soup:
    """his glasses on a face that looks towards +z"""
    s = Soup()
    dark = rgb(34, 32, 44)
    for sx in (-1, 1):
        s.add(torus((sx * 0.040, 0, 0), 0.031, 0.0060, rx(math.pi / 2), n=28, k=6, squash=(1.12, 0.92)), dark, 1)
        s.add(tube([v3(sx * 0.073, 0, 0), v3(sx * 0.082, 0.004, -0.030), v3(sx * 0.080, -0.004, -0.085)], 0.0050, sides=5), dark, 1)
    s.add(tube([v3(-0.010, 0.006, 0), v3(0, 0.014, 0), v3(0.010, 0.006, 0)], 0.0050, sides=5), dark, 1)
    return s.moved(place(at, 0.0, k))


def slippers_by(at, yaw: float = 0.0) -> Soup:
    s = Soup()
    for sx in (-1, 1):
        s.extend(family.slipper((sx * 0.070, 0.012, 0.0), new=False, broken=False))
    return s.moved(place(at, yaw))


def chit_sprite(spot: bool = False) -> np.ndarray:
    """his note, large enough to read: blue ink on a ruled slip, with a heart"""
    wide, high = 760, 430
    image = Image.new("RGBA", (wide + 70, high + 80))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((44, 58, 44 + wide, 58 + high), 26, fill=(20, 14, 30, 120))
    draw.rounded_rectangle((28, 40, 28 + wide, 40 + high), 26, fill=(255, 250, 232, 255))
    for y in range(130, high - 20, 96):
        draw.line((64, 40 + y, 28 + wide - 36, 40 + y), fill=(168, 198, 234, 255), width=4)
    ink = (32, 56, 148, 255)
    draw.text((28 + wide / 2, 40 + 138), "బాగా తిను,", font=font(112, 800), fill=ink, anchor="mm")
    draw.text((28 + wide / 2 - 40, 40 + 292), "బంగారం", font=font(128, 800), fill=ink, anchor="mm")
    red = (226, 44, 74, 255)
    hx, hy = 28 + wide - 116, 40 + 318
    draw.ellipse((hx - 46, hy - 36, hx + 4, hy + 14), fill=red)
    draw.ellipse((hx - 4, hy - 36, hx + 46, hy + 14), fill=red)
    draw.polygon(((hx - 43, hy + 2), (hx + 43, hy + 2), (hx, hy + 56)), fill=red)
    tape = Image.new("RGBA", image.size)
    ImageDraw.Draw(tape).rectangle((28 + wide / 2 - 90, 14, 28 + wide / 2 + 90, 72), fill=(246, 214, 120, 205))
    image.alpha_composite(tape)
    if spot:  # where a tear fell on it
        wet = Image.new("RGBA", image.size)
        ImageDraw.Draw(wet).ellipse((118, 330, 222, 414), fill=(120, 160, 220, 80), outline=(100, 140, 200, 150), width=4)
        image.alpha_composite(wet)
    return np.array(image.rotate(3.5, resample=Image.BICUBIC, expand=True))


def sticky_sprite() -> np.ndarray:
    """the slip he stuck up for himself: medicines, tomorrow"""
    size = 430
    image = Image.new("RGBA", (size + 60, size - 30))
    draw = ImageDraw.Draw(image)
    draw.rectangle((36, 40, 36 + size, size - 40), fill=(20, 14, 30, 110))
    draw.rectangle((24, 24, 24 + size, size - 56), fill=(255, 228, 92, 255))
    ink = (50, 36, 40, 255)
    draw.text((24 + size / 2, 110), "నా మందులు...", font=font(64, 800), fill=ink, anchor="mm")
    draw.text((24 + size / 2, 236), "రేపు", font=font(140, 800), fill=(200, 30, 40, 255), anchor="mm")
    return np.array(image.rotate(-5, resample=Image.BICUBIC, expand=True))


# ---------------------------------------------------------------- the film
class ChildFilm(nf.NannaFilm):
    SHOTS = ("hook", "amma", "braid", "note", "ptm", "curry", "frock", "office", "photo", "chest", "fever", "rare", "fall",
             "ward", "repu", "doctor", "last", "wrong", "door", "who", "sorry", "again")

    def __init__(self, voice: np.ndarray, rate: int, cuts: list[float], starts: list[float], ends: list[float], ss: float = 1.5):
        self.voice, self.rate = voice, rate
        self.length = len(voice) / rate
        self.cuts = [*cuts, self.length]
        self.starts, self.ends = starts, ends
        self.renderer = Renderer(ss=ss)
        builders = {"flat": office.flat_set, "kitchen": kitchen_set, "hall": homes.hall_set, "ward": climax.ward_set,
                    "amma": lambda: climax.memorial_set(picture=family.amma_bust(), forehead=1.420),
                    "nanna": lambda: climax.memorial_set(picture=family.bust(young=True)), "both": shrine_both,
                    "doorway": lambda: climax.doorway_set(sky=rgb(236, 128, 98))}
        self.sets = {name: build().arrays() for name, build in builders.items()}
        scenes = story()
        if [s["key"] for s in scenes] != list(self.SHOTS):
            raise SystemExit("the story's scenes and the shots do not match")
        self.words, self.said = [], []
        for scene, a, b in zip(scenes, starts, ends, strict=True):
            mine = phrase_captions(voice, rate, a, b, scene["phrases"], scene["say"].startswith("<"))
            self.said.append(mine)
            for s, e, text in mine:
                heavy = any(word in text for word in HEAVY)
                key = heavy or any(word in text for word in KEY)
                colour = (BLUE if any(word in text for word in HIS) else PINK if any(word in text for word in TO_HIM)
                          else YELLOW if key else WHITE)
                size = 116 if heavy else 106 if key else 96
                self.words.append((s, min(e, b + 0.3), lettering(text, CAPTION_Y.get(scene["key"], SAY_Y), size, colour)))
        last_s, _, last = self.words[-1]
        self.words[-1] = (last_s, ends[-1] + 1.0, last)
        self.title = (lettering("అమ్మ లేని ఇంట్లో", 420, 100, WHITE), lettering("నాన్న", 590, 190, YELLOW))
        self.ask = (lettering("మరిన్ని వీడియోల కోసం", 1320, 80, WHITE), lettering("ఫాలో అవ్వండి", 1430, 104, YELLOW))
        yy, xx = np.mgrid[0:H, 0:W].astype(F32)
        edge = np.clip(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2 - 0.22, 0, 1)
        self.vignette = np.repeat((128 * (1 - 0.46 * edge)).astype(np.uint8)[..., None], 3, -1)
        self.memory = np.stack([np.clip(np.arange(256) * k + lift, 0, 255) for k, lift in ((0.86, 6), (0.98, 6), (1.07, 10))],
                               -1).astype(np.uint8)[:, None, :]
        self.cold = np.stack([np.clip(np.arange(256) * k + lift, 0, 255) for k, lift in ((1.06, 6), (0.94, 2), (0.82, 0))],
                             -1).astype(np.uint8)[:, None, :]
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))
        self.chit_note, self.chit_wet, self.sticky = chit_sprite(), chit_sprite(spot=True), sticky_sprite()
        self.tags = {name: nf.bubble(name, colour, 60) for name, colour in
                     (("నాకు", (236, 72, 140, 255)), ("నాన్నకి", (66, 133, 244, 255)))}
        self.calls = [nf.bubble(text, colour, 54) for text, colour in
                      (("Deadline: today!", (234, 67, 53, 255)), ("Manager calling...", (52, 168, 83, 255)),
                       ("Urgent: client issue", (234, 67, 53, 255)), ("Meeting in 5 min", (66, 133, 244, 255)),
                       ("Where is the report?", (251, 188, 5, 255)))]
        self.school = nf.bubble("Parents' Meeting", (66, 133, 244, 255), 56)
        self.paper_tag = nf.bubble("Health Report", (234, 67, 53, 255), 56)

    # ------------------------------------------------ little pieces
    def word(self, name: str, text: str, fallback: float) -> float:
        """seconds into the scene at which `text` is said"""
        return self.heard(name, text, fallback)

    def girl(self, t, at, yaw: float = 0.0, left="down", right="down", **kw) -> Soup:
        return put(family.child(t, left, right, **kw), at, yaw)

    @staticmethod
    def near(pos, yaw: float, world, lean: float = 0.0, shift=(0.0, 0.0, 0.0), pivot: float = 0.72) -> np.ndarray:
        """a point of the room as someone standing or sitting at pos sees it, for their hands to reach"""
        return nf.Placed(pos, yaw, lean, pivot=pivot, shift=shift).local(world)

    def phone_tags(self, shot, u: float, spots, first: float = 0.0, gap: float = 0.22) -> None:
        for i, (cx, cy) in enumerate(spots):
            age = u - first - gap * i
            if age >= 0:
                shot.stamps.append((self.calls[i], cx, cy + 6 * math.sin(age * 5), nf.pop(age), 1.0))

    def lamp_lit(self, shot, t) -> None:
        """the lamp on his table"""
        fire, at = climax.flame(t)
        shot.add(fire)
        flick = 0.05 * math.sin(t * 13.0) + 0.04 * math.sin(t * 7.3 + 1.1)
        shot.suns.append((tuple(at + v3(0, 0, 0.03)), 170, (50, 140, 245), 0.50 + flick))
        shot.lamps = [((float(at[0]), 1.00, -0.24), 0.46, 0.65 + flick, False), ((0.0, 1.34, -0.46), 0.52, 0.45, False)]

    # ------------------------------------------------ 1 he is her mother too
    def shot_hook(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", WARM, mix((-0.56, 1.22, 2.22), (-0.70, 1.10, 1.70), k), mix((-0.78, 0.80, 0.14), (-0.79, 0.76, 0.16), k),
                         36, focus=(-0.78, 0.8, 0.2), reach=1.4)
        his, hers = v3(-0.95, 0.0, 0.12), v3(-0.615, 0.0, 0.15)
        sits = nf.Placed(his, 0.10, shift=(0.0, -0.560, -0.015))
        hug = ease((u - 0.4) / 1.4)
        arm = mix(v3(0.30, 1.02, 0.20), sits.local((-0.50, 0.50, 0.11)), hug)
        shot.add(put(family.nanna(t, "lap", "hug", legs="sit", outfit="tee", glasses=True, smile=1.0, right_at=arm,
                                  right_elbow=v3(0.345, 1.000, 0.070), tilt=-0.20 * hug, turn=0.20 * hug,
                                  closed=u > 2.2 and (u % 3.6) > 1.2), his, 0.10))
        neck = v3(-0.86, 0.645, 0.29)
        shot.add(self.girl(t, hers, -0.10, "reach", "reach", outfit="night", smile=1.0, tilt=0.24 * hug, turn=-0.20 * (1 - hug),
                           closed=u > 2.4 and (u % 3.6) > 1.3, mouth=0.0,
                           left_at=self.near(hers, -0.10, mix((-0.73, 0.55, 0.25), neck, hug)),
                           right_at=self.near(hers, -0.10, mix((-0.55, 0.55, 0.25), neck + v3(0.06, -0.05, 0.03), hug))))
        shot.lamps = [((-0.75, 1.20, 0.55), 0.85, 0.55, False)]
        shot.dark = 0.16
        return shot

    # ------------------------------------------------ 2 her mother's photograph
    def shot_amma(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("amma", LAMPLIT, mix((0.08, 1.34, 2.60), (0.04, 1.28, 2.20), k), mix((0.0, 0.88, -0.28), (0.0, 0.94, -0.36), k),
                         46, focus=(0.0, 0.95, -0.35), reach=1.5)
        self.lamp_lit(shot, t)
        gone = self.word("amma", "అమ్మ దేవుడి", 0.5) - 0.2
        look = ease((u - gone) / 0.8)
        him, her = v3(-0.34, 0.0, -0.02), v3(0.29, 0.0, 0.18)
        shot.add(put(family.nanna(t, "lap", "lap", legs="sit", outfit="tee", glasses=True, smile=0.35, sad=0.55,
                                  turn=0.20 + 0.15 * math.sin(u * 0.7), nod=0.05, tears=0.6 * look, closed=(u % 3.4) > 3.2), him, 0.55))
        shot.add(self.girl(t, her, -0.72, "down", "down", outfit="night", smile=0.45 * (1 - look), sad=0.60 * look,
                           turn=-0.95 + 1.15 * look, nod=-0.30 + 0.42 * look, closed=(u % 2.9) > 2.75, tilt=0.08 * look))
        shot.dark = 0.26
        return shot

    # ------------------------------------------------ 3 cooking, and a plait that comes out crooked
    def cooking(self, t, shot, stir: float = 1.0) -> None:
        a = t * 5.2
        hand_at = v3(0.085 + 0.038 * math.cos(a) * stir, 1.130, 0.335 + 0.030 * math.sin(a) * stir)
        tip = v3(-0.02 + 0.060 * math.cos(a) * stir, 0.985, 0.40 + 0.050 * math.sin(a) * stir)
        ladle = Soup()
        ladle.add(tube([hand_at + v3(0.014, 0.030, 0.0), tip], 0.010, sides=6), STEEL_DARK)
        ladle.add(ball(tip, (0.032, 0.014, 0.030)), STEEL_DARK)
        shot.add(ladle)
        shot.smoke = [(-0.075, 1.00, 0.40), (0.035, 1.00, 0.40)]  # steam
        for j in range(8):  # the flame under the pan
            ang = j / 8 * math.tau
            fire = Soup()
            fire.add(ball((-0.02 + 0.085 * math.cos(ang), 0.940, 0.40 + 0.085 * math.sin(ang)),
                          (0.012, 0.016 + 0.006 * math.sin(t * 17 + j), 0.012), detail=(8, 6)), rgb(80, 150, 255), 1)
            shot.add(fire)
        return hand_at

    def shot_braid(self, t, u, d) -> Shot:
        plait = self.word("braid", "నా కోసం", 0.34) - 0.2
        if u < plait:  # up before the sun, at the stove
            k = ease(u / plait)
            shot = self.shot("kitchen", MORNING, mix((0.30, 1.58, 2.34), (0.20, 1.52, 1.98), k),
                             mix((-0.03, 1.15, 0.10), (-0.02, 1.16, 0.12), k), 38, focus=(0.0, 1.15, 0.1), reach=1.8)
            hand_at = self.cooking(t, shot)
            shot.add(put(family.nanna(t, "down", "give", outfit="tee", glasses=True, slippers=None, smile=0.75, tired=0.5,
                                      nod=0.16, turn=0.06 * math.sin(u * 1.4), closed=(u % 2.8) > 2.66,
                                      right_at=hand_at + v3(0.0, 0.015, -0.015), left_at=v3(-0.22, 0.900, 0.200)), (0, 0, 0.02)))
            shot.lamps = [((-0.40, 1.70, -0.70), 0.60, 0.50, False), ((0.10, 1.30, 0.50), 0.60, 0.40, False)]
            shot.dark = 0.10
            return shot
        v = u - plait
        wrong = self.word("braid", "వంకరగా", 0.80) - plait - 0.15
        crooked = ease((v - wrong) / 0.6)
        giggle = v > wrong + 0.45
        k = ease(v / (d - plait))
        shot = self.shot("flat", MORNING, mix((-0.60, 1.34, 2.06), (-0.66, 1.26, 1.66), k), mix((-0.84, 0.86, 0.02), (-0.83, 0.88, 0.04), k),
                         36, focus=(-0.85, 0.85, 0.05), reach=1.4)
        weave = 0.020 * math.sin(t * 7.0)
        sit = nf.seated(STOOL_AT, 0.0)
        left = sit.local(BRAID_AT + v3(-0.205, 0.755 + weave, -0.035))
        right = sit.local(BRAID_AT + mix((0.205, 0.755 - weave, -0.035), (0.305, 0.940, -0.030), crooked))
        shot.add(climax.stool(tuple(STOOL_AT + v3(0, 0, -0.02))))
        shot.add(put(family.nanna(t, "give", "give", legs="step", outfit="tee", glasses=True, slippers=None,
                                  smile=0.35 + 0.6 * ease((v - wrong - 0.3) / 0.5), tired=0.45, nod=0.22 - 0.10 * crooked,
                                  turn=0.10 * crooked, tilt=0.14 * crooked, left_at=left, right_at=right,
                                  left_elbow=v3(-0.320, 0.910, 0.150), right_elbow=v3(0.320, 0.910, 0.150)), STOOL_AT))
        shot.add(self.girl(t, BRAID_AT, 0.0, "hold", "hold", outfit="night", crooked=crooked, smile=1.0,
                           closed=giggle or (v % 2.6) > 2.45, tilt=-0.14 * ease((v - wrong - 0.4) / 0.4), mouth=0.6 if giggle else 0.0))
        shot.add(comb(BRAID_AT + v3(0.045, 0.56, 0.215), 0.3))
        shot.lamps = [((-0.60, 1.35, 0.70), 0.80, 0.45, False)]
        shot.dark = 0.10
        return shot

    # ------------------------------------------------ 4 a slip of paper in her box
    def shot_note(self, t, u, d) -> Shot:
        read = self.word("note", "చీటీ", 0.42) - 0.15
        shown = self.word("note", "పెట్టేవాడు", 0.66) - 0.2
        box_at = v3(-0.30, 0.878, 0.43)
        if u < read:
            k = ease(u / read)
            shot = self.shot("kitchen", MORNING, mix((0.02, 1.62, 1.90), (-0.12, 1.55, 1.55), k), (-0.17, 1.05, 0.25), 38,
                             focus=(-0.2, 1.0, 0.35), reach=1.3)
            drop = ease((u - read * 0.45) / (read * 0.45))
            slip = mix((-0.075, 1.150, 0.36), box_at + v3(0.02, 0.100, 0.0), drop)
            shot.add(chit(slip, 0.1))
            shot.add(put(family.nanna(t, "give", "give", outfit="tee", glasses=True, slippers=None, smile=0.85, tired=0.45, nod=0.24,
                                      turn=-0.20, closed=(u % 2.9) > 2.75, left_at=v3(-0.36, 0.950, 0.330),
                                      right_at=slip + v3(0.035, 0.030, -0.035)), (0, 0, 0.02)))
        else:
            k = ease((u - read) / max(0.8, d - read))
            shot = self.shot("kitchen", MORNING, mix((-0.20, 1.60, 1.28), (-0.26, 1.52, 1.10), k), (-0.29, 0.92, 0.42), 38,
                             focus=(-0.3, 0.9, 0.43), reach=0.8)
            shot.add(chit(box_at + v3(0.02, 0.100, 0.0), 0.1))
            if u > shown:
                shot.stamps.append((self.chit_note, 540, 700 + 6 * math.sin(u * 1.8), nf.pop(u - shown), 1.0))
        shot.add(climax.open_box(box_at, 1.0))
        shot.lamps = [((-0.30, 1.40, 0.70), 0.65, 0.45, False)]
        shot.dark = 0.14
        return shot

    # ------------------------------------------------ 5 one father among the mothers
    def shot_ptm(self, t, u, d) -> Shot:
        mine = self.word("ptm", "నాకు", 0.34) - 0.15
        alone = self.word("ptm", "ఒక్కడే", 0.72) - 0.3
        k, close = ease((u - mine) / 1.4), ease((u - alone) / 1.4)
        eye = mix(mix((0.0, 1.62, 4.05), (0.0, 1.50, 3.25), k), (-0.02, 1.34, 2.30), close)
        target = mix(mix((0.0, 0.86, -0.20), (-0.02, 0.88, -0.05), k), (-0.03, 0.90, 0.10), close)
        shot = self.shot("hall", HALL, eye, target, 38, focus=(0.0, 0.9, 0.0), reach=2.0)
        sarees = ((rgb(40, 140, 110), rgb(160, 40, 80)), (rgb(226, 120, 40), rgb(80, 40, 110)), (rgb(150, 60, 150), rgb(240, 180, 60)),
                  (rgb(46, 104, 180), rgb(220, 80, 90)), (rgb(200, 56, 70), rgb(40, 110, 90)), (rgb(228, 168, 40), rgb(130, 40, 100)),
                  (rgb(70, 140, 60), rgb(220, 100, 60)), (rgb(120, 70, 160), rgb(60, 150, 160)))
        spots = ((-0.76, 0.0), (-0.40, 0.0), (0.40, 0.0), (0.76, 0.0), (-0.57, -0.66), (-0.19, -0.66), (0.19, -0.66), (0.57, -0.66))
        for i, ((x, z), colours) in enumerate(zip(spots, sarees, strict=True)):
            chatting = math.sin(t * 1.3 + i * 2.1) > 0.35
            turn = (0.45 if i % 2 == 0 else -0.45) * ease(math.sin(t * 0.5 + i * 1.7) * 1.6)
            shot.add(climax.stool((x, 0, z - 0.05)))
            shot.add(put(family.woman(t + i, "lap", "lap", legs="step", outfit="married", colours=colours, smile=0.8, turn=turn,
                                      nod=0.03 * math.sin(t * 2 + i), mouth=0.35 * abs(math.sin(t * 7 + i)) if chatting else 0.0,
                                      closed=(t * 1.0 + i * 0.7) % 3.3 > 3.15), (x, 0, z), 0.0))
        shy = ease((u - mine) / 0.8)
        shot.add(climax.stool((0.0, 0, -0.05)))
        shot.add(put(family.nanna(t, "lap", "lap", legs="step", outfit="office", slippers="formal", glasses=True, tired=0.5,
                                  smile=0.55 + 0.45 * shy, turn=-0.14 * shy, nod=0.10 * shy, closed=(u % 3.1) > 2.95), (0.0, 0, 0.0)))
        shot.add(office.paper((0.0, 0.565, 0.25), 0.05).moved(cast.about((0.0, 0.565, 0.25), rx(-0.9))))
        shot.add(self.girl(t, (-0.19, 0, 0.42), 0.25, "down", "down", bag=True, smile=0.5 + 0.5 * shy, turn=0.55 * shy,
                           nod=-0.16 * shy, closed=(u % 2.7) > 2.55, tilt=0.06 * shy))
        if u < mine + 0.6:
            shot.stamps.append((self.school, 540, 430, nf.pop(u - 0.3), 1.0 - ease((u - mine - 0.2) / 0.4)))
        if close > 0.2:
            shot.lamps = [((0.0, 1.05, 0.15), 0.42, 0.45 * close, False)]
            shot.dark = 0.26 * close
        return shot

    # ------------------------------------------------ 6 every piece on her plate
    def eating(self, t, u, d, mat: np.ndarray) -> Shot:
        """supper on the floor: he fills her plate first, and she watches"""
        k = ease(u / max(0.5, d))
        shot = self.shot("flat", WARM, mix((-0.62, 1.36, 2.70), (-0.70, 1.24, 2.40), k), mix((-0.76, 0.48, 0.64), (-0.75, 0.46, 0.66), k),
                         41, focus=(-0.8, 0.5, 0.6), reach=1.4)
        him, yaw = v3(-1.02, 0.0, 0.42), 0.55
        sit = nf.Placed(him, yaw, shift=(0.0, -0.560, -0.015))
        over = mat + v3(0.10, 0.20 + 0.04 * math.sin(u * 5.0), 0.02)
        shot.add(put(family.nanna(t, "lap", "give", legs="sit", outfit="tee", glasses=True, smile=0.9, tired=0.5, nod=0.20,
                                  turn=0.20, closed=(u % 3.1) > 2.95, right_at=sit.local(over + v3(-0.10, 0.05, -0.05))), him, yaw))
        ladle = Soup()
        ladle.add(tube([over + v3(-0.11, 0.07, -0.06), over + v3(0.0, -0.01, 0.0)], 0.008, sides=6), STEEL_DARK)
        ladle.add(ball(over + v3(0.0, -0.02, 0.0), (0.034, 0.014, 0.028)), STEEL_DARK)
        ladle.add(ball(over + v3(0.0, -0.006, 0.0), (0.022, 0.014, 0.018)), CURRY[0][2])
        shot.add(ladle)
        watch = ease((u - d * 0.45) / 0.6)
        shot.add(self.girl(t, (-0.52, 0.0, 0.60), -1.05, "hold", "hold", legs="sit", outfit="night", smile=0.75, nod=0.16 - 0.30 * watch,
                           turn=0.10 * watch, tilt=0.10 * watch, closed=(u % 2.6) > 2.44))
        shot.add(meal_plate(mat + v3(0.13, 0.008, 0.03), 4), meal_plate(mat + v3(-0.15, 0.008, -0.03), 0))
        pot = mat + v3(-0.04, 0.0, -0.20)
        bowl = Soup()
        bowl.add(lathe([(0.0, 0.004), (0.060, 0.008), (0.088, 0.040), (0.092, 0.070), (0.082, 0.070), (0.0, 0.052)], tuple(pot),
                       sides=30), STEEL)
        bowl.add(ball(pot + v3(0, 0.058, 0), (0.078, 0.008, 0.078), detail=(24, 8)), rgb(216, 112, 30))
        shot.add(bowl)
        shot.lamps = [((-0.80, 1.10, 1.00), 0.70, 0.45, False)]
        shot.dark = 0.18
        return shot

    def shot_curry(self, t, u, d) -> Shot:
        serve = self.word("curry", "కూరలో", 0.34) - 0.25
        own = self.word("curry", "తను", 0.68) - 0.2
        mat = v3(-0.82, 0.0, 0.72)
        cloth = Soup()
        cloth.add(box(mat + v3(0, 0.002, 0.0), (0.78, 0.006, 0.52)), rgb(128, 36, 52), 10)
        for dz in (-0.235, -0.205, 0.205, 0.235):
            cloth.add(box(mat + v3(0, 0.0058, dz), (0.78, 0.001, 0.014)), rgb(240, 190, 80), 1)
        if u < serve:
            shot = self.eating(t, u, serve, mat)
            shot.add(cloth)
            return shot
        hers, his = mat + v3(-0.142, 0.008, 0.0), mat + v3(0.142, 0.008, 0.0)
        close = ease((u - own) / 1.2)
        eye = mat + mix((0.0, 1.36, 0.56), (0.13, 1.10, 0.46), close)
        target = mat + mix((0.0, 0.02, 0.02), (0.11, 0.02, 0.02), close)
        shot = self.shot("flat", WARM, eye, target, 40, focus=tuple(mat), reach=1.0)
        shot.add(cloth)
        count, drop = 0, []
        for i in range(len(CURRY)):
            age = u - serve - 0.20 * i + 0.20
            if age >= 0:
                count = i + 1
                drop.append(0.24 * (1 - ease(age / 0.28)))
        shot.add(meal_plate(hers, count, tuple(drop)), meal_plate(his, 0))
        if serve - 0.3 < u < serve + 1.9:  # the spoon that brings them over, from his plate to hers
            swing = (u - serve) % 0.40 / 0.40
            at = mix(his + v3(0.0, 0.11, 0.0), hers + v3(0.05, 0.14, 0.02), ease(swing))
            spoon = Soup()
            spoon.add(tube([at, at + v3(0.14, 0.09, -0.05)], 0.008, sides=6), STEEL_DARK)
            spoon.add(ball(at, (0.032, 0.012, 0.026)), STEEL_DARK)
            shot.add(spoon)
        vp = camera(shot.eye, shot.target, shot.fov)
        for name, at, when, fade in (("నాకు", hers, serve + 0.2, own), ("నాన్నకి", his, own, d + 9)):
            x, y, _ = project(vp, at + v3(0.0, 0.03, -0.17))
            if u >= when:
                shot.stamps.append((self.tags[name], x, y - 40, nf.pop(u - when), 1.0 - ease((u - fade) / 0.3)))
        shot.lamps = [((float(mat[0] + 0.14 * close), 0.55, float(mat[2]) + 0.10), 0.55, 0.50, False)]
        shot.dark = 0.16 + 0.10 * close
        return shot

    # ------------------------------------------------ 7 a new frock for her, the old collar for him
    def shot_frock(self, t, u, d) -> Shot:
        own = self.word("frock", "తన చొక్కా", 0.46) - 0.2
        if u < own:
            k = ease(u / own)
            shot = self.shot("flat", WARM, mix((-0.34, 1.30, 2.66), (-0.40, 1.22, 2.34), k), (-0.34, 0.76, -0.05), 40,
                             focus=(-0.4, 0.7, 0.1), reach=1.8)
            spin = math.tau * ease((u - 0.25) / 1.7)
            shot.add(self.girl(t, (-0.52, 0.02 * abs(math.sin(u * 7)), 0.32), spin, "up", "up", outfit="frock", smile=1.0,
                               mouth=0.5, closed=(u % 2.2) > 1.9, tilt=0.08 * math.sin(u * 5)))
            clap = 0.035 * abs(math.sin(u * 9))
            shot.add(self.at_desk(t, typing=False, left="clap", right="clap", yaw=-0.55, smile=1.0, tired=0.4, tilt=0.07,
                                  left_at=v3(-0.040 - clap, 1.040, 0.300), right_at=v3(0.040 + clap, 1.040, 0.300), torn=True))
            shot.add(homes.gift_box((0.24, DESK, 0.04)))
            shot.glows.append(((-0.52, 0.66, 0.40), 0.34, 0.30))
            shot.lamps = [((-0.45, 1.20, 0.60), 0.75, 0.45, False)]
            shot.dark = 0.12
            return shot
        v = u - own
        k = ease(v / max(1.0, d - own))
        shot = self.shot("flat", NIGHT, mix((0.40, 1.20, 1.40), (0.30, 1.09, 1.00), k), mix((0.02, 0.98, -0.38), (0.04, 0.96, -0.38), k),
                         30, focus=(0.05, 0.93, -0.34), reach=0.7)
        shot.add(self.at_desk(t, typing=False, left="lap", right="lap", outfit="office", smile=0.9, tired=0.55, torn=True,
                              nod=-0.06, turn=-0.06, closed=(v % 2.9) > 2.75))
        shot.suns.append(((0.075, 0.862, -0.320), 110, (150, 215, 255), 0.14 + 0.06 * math.sin(t * 4)))
        shot.lamps = [((0.10, 1.00, -0.10), 0.42, 0.65, False)]
        shot.dark = 0.32
        return shot

    # ------------------------------------------------ 8 the pressure, and the smile he put on over it
    def shot_office(self, t, u, d) -> Shot:
        hold = self.word("office", "తల పట్టుకుని", 0.34) - 0.2
        seen = self.word("office", "నన్ను", 0.70) - 0.3
        k = ease(u / d)
        wide = ease((u - seen) / 1.0)
        eye = mix(mix((0.28, 1.50, 1.45), (0.20, 1.40, 1.12), k), (0.70, 1.42, 1.62), wide)
        target = mix((0.02, 1.04, -0.40), (0.27, 0.99, -0.26), wide)
        shot = self.shot("flat", NIGHT, eye, target, 40, focus=(0.05, 1.05, -0.42), reach=1.8)
        lift = ease((u - seen - 0.5) / 0.8)
        if u < hold:  # still on the call
            talking = math.sin(t * 2.3) > -0.55
            shot.add(self.at_desk(t, typing=False, left="lap", right="phone", tired=0.9, sad=0.75, smile=0.0,
                                  mouth=0.55 * abs(math.sin(t * 9.3)) * talking, nod=0.10, tilt=-0.10,
                                  closed=(u % 2.4) > 2.27))
            shot.add(wedding.phone(DAD + v3(0.175, 1.028, 0.040), -1.25, 0.20))
        else:
            down = ease((u - hold) / 0.55) * (1 - lift)
            wrist_l = mix(v3(-0.105, 1.058, 0.365), v3(-0.168, 1.372, 0.128), down)
            wrist_r = mix(v3(0.105, 1.058, 0.365), v3(0.168, 1.372, 0.128), down)
            shot.add(self.at_desk(t, typing=False, left="head", right="head", tired=1.0 - 0.3 * lift,
                                  sad=0.95 * (1 - lift), smile=0.95 * lift, nod=0.30 * down, turn=0.45 * lift, closed=down > 0.6,
                                  left_at=wrist_l, right_at=wrist_r))
            shot.add(wedding.phone((0.30, DESK + 0.008, -0.02), 0.4, 0.0).moved(cast.about((0.30, DESK + 0.008, -0.02), rx(-math.pi / 2))))
            if down > 0.4 and u < seen:
                shot.pain = ((0.0, 1.30, -0.44), 0.55 * down * (0.75 + 0.25 * math.sin(u * 8)))
        if u > seen - 0.1:  # she peeps round the end of the desk
            come = ease((u - seen + 0.1) / 0.9)
            at = mix((1.16, 0.0, -0.06), (0.66, 0.0, 0.0), come)
            shot.add(self.girl(t, at, -1.0, "down", "down", outfit="night", walk=u * 9 if come < 1 else 0.0, smile=0.75,
                               turn=-0.10, nod=-0.14, tilt=0.12, closed=(u % 2.5) > 2.33))
        shot.add(put(office.laptop(), nf.LAPTOP), office.mug((-0.37, DESK, -0.02)), office.clock((-0.14, 1.86, -2.02), 1.3, 0.13))
        shot.lamps = [self.screen(0.85 if u < seen else 0.60), ((0.60, 1.15, -0.05), 0.55, 0.45 * lift, False)]
        shot.dark = 0.30
        return shot

    # ------------------------------------------------ 9 her mother's photo, and one eye open
    def shot_photo(self, t, u, d) -> Shot:
        awake = self.word("photo", "నేను పడుకోలేదు", 0.62) - 0.25
        if u < awake:
            k = ease(u / awake)
            shot = self.shot("flat", NIGHT, mix((0.96, 1.48, 0.62), (0.80, 1.38, 0.28), k), mix((0.22, 0.82, -1.10), (0.19, 0.84, -1.06), k),
                             46, focus=(0.15, 0.90, -1.0), reach=1.6)
            seat = v3(0.06, 0.0, -1.02)
            sit = nf.seated(seat, -0.12)
            picture = v3(0.085, 0.800, -0.700)
            shot.add(climax.stool(tuple(seat + v3(0, 0, -0.05))))
            shot.add(photo_frame(family.amma_bust(), picture, 0.36, 0.48, -0.30))
            shot.add(put(family.nanna(t, "give", "give", legs="step", outfit="tee", glasses=True, slippers=None, tired=0.9, sad=1.0,
                                      smile=0.15, tears=1.0, nod=0.34, tilt=0.06, turn=0.06,
                                      closed=(u % 3.0) > 2.55, left_at=sit.local(picture + v3(-0.115, -0.030, -0.01)),
                                      right_at=sit.local(picture + v3(0.115, -0.030, -0.01))), seat, -0.12))
            shot.add(self.sleeping(t))
            shot.lamps = [((0.10, 1.05, -0.55), 0.55, 0.60, False), ((0.55, 0.90, -1.30), 0.42, 0.25, True)]
            shot.dark = 0.44
            return shot
        v = u - awake
        peek = v > self.word("photo", "నటించాను", 0.88) - awake - 0.15
        k = ease(v / max(1.0, d - awake))
        shot = self.shot("flat", NIGHT, mix((0.34, 1.26, -0.04), (0.42, 1.12, -0.36), k), (0.60, 0.62, -1.40), 32,
                         focus=(0.54, 0.66, -1.36), reach=0.8)
        shot.add(put(family.child_asleep(t, (0.52, 0.150, -1.42), closed="peek" if peek else True, smile=0.0, sad=0.8, tears=1.0),
                     (0, 0.46, 0)))
        shot.lamps = [((0.56, 0.86, -1.16), 0.34, 0.55, False)]
        shot.dark = 0.46
        return shot

    # ------------------------------------------------ 10 a pain he called gas
    def shot_chest(self, t, u, d) -> Shot:
        brush = self.word("chest", "అస్సలు", 0.20) - 0.1
        pain = self.word("chest", "గుండెల్లో", 0.72) - 0.25
        gas = self.word("chest", "గ్యాస్", 0.88) - 0.15
        sheet = report((0.0, 0.0, 0.0)).moved(place((0, 0, 0), 0.0, 1.0, math.pi / 2))
        on_desk = v3(0.27, DESK + 0.003, -0.05)
        if u < brush:  # she holds it up; he does not even look
            k = ease(u / brush)
            shot = self.shot("flat", NIGHT, mix((0.46, 1.46, 2.20), (0.44, 1.40, 1.92), k), (0.30, 0.95, -0.18), 44,
                             focus=(0.3, 0.95, -0.2), reach=1.8)
            wave = ease((u - 0.7) / 0.3)
            shot.add(self.at_desk(t, typing=False, left="lap", right="wave" if wave > 0.5 else "lap", tired=0.9, smile=0.7,
                                  turn=0.08, nod=0.14 * (1 - wave), closed=(u % 2.6) > 2.42,
                                  left_at=v3(-0.105, 1.050, 0.385), mouth=0.4 * abs(math.sin(t * 9.0)) * wave))
            hers, yaw = v3(0.62, 0.0, 0.02), -1.02
            shot.add(self.girl(t, hers, yaw, "hold", "hold", outfit="night", smile=0.2, sad=0.6, nod=-0.14,
                               closed=(u % 2.8) > 2.65, left_at=v3(-0.085, 0.640, 0.245), right_at=v3(0.085, 0.640, 0.245)))
            shot.add(sheet.moved(place(nf.Placed(hers, yaw).world((0.0, 0.700, 0.262)), yaw + 0.55)))
            shot.lamps = [self.screen(0.6), ((0.62, 1.15, 0.30), 0.55, 0.45, False)]
        elif u < pain:  # and there goes his tea, on top of it
            v = u - brush
            k = ease(v / (pain - brush))
            shot = self.shot("flat", NIGHT, mix((0.72, 1.44, 0.82), (0.56, 1.22, 0.46), k), (0.28, 0.77, -0.04), 36,
                             focus=(0.29, 0.77, -0.04), reach=0.9)
            down = ease((v - 0.5) / 0.7)
            mug_at = mix((0.34, DESK + 0.260, -0.06), (0.32, DESK + 0.008, -0.03), down)
            sit = nf.Placed(DAD, 0.0, shift=(0.0, -0.262, -0.040))
            away = ease((v - 1.4) / 0.6)
            shot.add(self.at_desk(t, tired=0.9, smile=0.1, sad=0.3, typing=False, left="lap",
                                  right="give", right_at=sit.local(mix(mug_at + v3(0.050, 0.060, -0.030), (0.22, 0.84, -0.14), away))))
            shot.add(office.mug(tuple(mug_at)), report(on_desk, 0.30))
            x, y, _ = project(camera(shot.eye, shot.target, shot.fov), (0.23, DESK + 0.02, -0.20))
            shot.stamps.append((self.paper_tag, x, y - 40, nf.pop(v - 0.3), 1.0))
            shot.lamps = [((0.40, 1.10, 0.18), 0.42, 0.55, False), self.screen(0.6)]
        elif u < gas:
            v = u - pain
            k = ease(v / (gas - pain))
            shot = self.shot("flat", NIGHT, mix((-0.40, 1.42, 1.24), (-0.28, 1.34, 0.98), k), (0.0, 1.06, -0.45), 40,
                             focus=(0.0, 1.05, -0.42), reach=1.6)
            grip = ease(v / 0.4)
            wince = 0.006 * math.sin(v * 24) * grip
            shot.add(self.at_desk(t, typing=False, left="lap", right="chest", tired=1.0, sad=grip, smile=0.0, closed=grip > 0.6,
                                  mouth=0.30 * grip, nod=0.20 * grip, lean=0.10 * grip,
                                  right_at=v3(-0.010 + wince, 1.015, 0.200)))
            shot.add(office.mug((0.32, DESK + 0.008, -0.03)), report(on_desk, 0.30))
            shot.pain = ((0.02, 0.92, -0.33), 0.85 * grip * (0.75 + 0.25 * math.sin(v * 9)))
            shot.lamps = [self.screen(0.75)]
        else:  # nothing, amma, only gas
            v = u - gas
            k = ease(v / max(0.8, d - gas))
            shot = self.shot("flat", NIGHT, mix((0.74, 1.46, 1.72), (0.66, 1.40, 1.50), k), (0.38, 0.95, -0.28), 41,
                             focus=(0.2, 1.0, -0.3), reach=1.6)
            shot.add(self.at_desk(t, typing=False, left="chest", right="wave", yaw=0.42, tired=0.9, smile=0.85, sad=0.25,
                                  mouth=self.mouth(t), tilt=0.10, turn=0.12, closed=(u % 2.6) > 2.42))
            hers = v3(0.66, 0.0, -0.02)
            shot.add(self.girl(t, hers, -1.05, "hold", "hold", outfit="night", smile=0.0, sad=0.85, nod=-0.18,
                               closed=(u % 2.8) > 2.65))
            shot.add(homes.tumbler(tuple(nf.Placed(hers, -1.05).world((0.0, 0.535, 0.215)))))
            shot.add(office.mug((0.32, DESK + 0.008, -0.03)), report(on_desk, 0.30))
            shot.lamps = [self.screen(0.55), ((0.62, 1.15, 0.10), 0.55, 0.45, False)]
        shot.add(put(office.laptop(), nf.LAPTOP))
        shot.add(office.pills((0.17, DESK + 0.004, 0.14), 0.5).moved(cast.about((0.17, DESK + 0.004, 0.14), rx(-math.pi / 2))))
        shot.dark = 0.26
        return shot

    # ------------------------------------------------ 11 awake all night for her fever
    def shot_fever(self, t, u, d) -> Shot:
        own = self.word("fever", "తన మందులు", 0.56) - 0.2
        if u < own:
            k = ease(u / own)
            shot = self.shot("flat", NIGHT, mix((0.92, 1.54, 0.56), (0.82, 1.42, 0.18), k), mix((0.27, 0.82, -1.30), (0.28, 0.80, -1.33), k),
                             40, focus=(0.3, 0.8, -1.3), reach=1.3)
            seat, yaw = v3(0.02, 0.0, -1.30), 1.38
            sit = nf.seated(seat, yaw)
            dab = 0.012 * abs(math.sin(u * 2.6))
            shot.add(climax.stool(tuple(seat + v3(-0.05, 0, -0.01))))
            shot.add(put(family.nanna(t, "give", "give", legs="step", outfit="tee", glasses=True, slippers=None, tired=1.0, sad=0.75,
                                      smile=0.15, turn=-0.42, nod=0.22, closed=(u % 3.2) > 2.8,
                                      right_at=sit.local((0.445, 0.815 + dab, -1.245)),
                                      left_at=sit.local((0.385, 0.790, -1.470))), seat, yaw))
            shot.add(put(family.child_asleep(t, (0.52, 0.150, -1.42), smile=0.0, sad=0.7, wet_cloth=True), (0, 0.46, 0)))
            shot.add(office.clock((0.02, 1.62, -2.02), 3.05, 0.14))
            shot.lamps = [((0.36, 1.10, -1.00), 0.55, 0.60, False), ((0.02, 1.62, -1.90), 0.22, 0.45, True)]
            shot.dark = 0.38
            return shot
        v = u - own
        k = ease(v / max(1.0, d - own))
        shot = self.shot("flat", NIGHT, mix((-0.02, 1.46, 0.66), (-0.06, 1.34, 0.54), k), (-0.09, 0.75, 0.07), 34,
                         focus=(-0.09, 0.76, 0.08), reach=0.8)
        for x, z, yaw in ((-0.20, 0.10, 0.35), (-0.14, 0.17, -0.25)):  # the strips, empty
            strip = Soup()
            strip.add(box((0, 0, 0), (0.090, 0.004, 0.055)), STEEL)
            for i in range(3):
                for j in range(2):
                    strip.add(torus((-0.026 + 0.026 * i, 0.004, -0.012 + 0.024 * j), 0.008, 0.0016, n=12, k=4), STEEL_DARK)
            shot.add(strip.moved(place((x, DESK + 0.004, z), yaw)))
        shot.add(office.paper((0.14, DESK + 0.004, 0.06), -0.2).moved(cast.about((0.14, DESK + 0.004, 0.06), rx(-math.pi / 2))))
        shot.stamps.append((self.sticky, 540, 640, nf.pop(v - 0.5), 1.0))
        shot.lamps = [((-0.05, 1.10, 0.15), 0.50, 0.55, False)]
        shot.dark = 0.36
        return shot

    # ------------------------------------------------ 12 asleep over his work
    def shot_rare(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", NIGHT, mix((0.90, 1.58, 2.10), (0.70, 1.44, 1.72), k), mix((0.20, 0.90, -0.30), (0.17, 0.90, -0.30), k),
                         40, focus=(0.10, 0.95, -0.3), reach=1.8)
        lean, breathe = 0.74, 0.008 * math.sin(t * 1.6)
        lay = nf.Placed(DAD, 0.0, lean, pivot=0.72, shift=(0.0, -0.262, -0.040))
        shot.add(self.at_desk(t, typing=False, left="lap", right="lap", tired=1.0, smile=0.3, sad=0.2, closed=True, lean=lean + breathe,
                              nod=-0.05, tilt=0.52, turn=0.20, left_at=lay.local((0.10, DESK + 0.040, 0.02)),
                              right_at=lay.local((-0.10, DESK + 0.040, -0.05))))
        down = ease((u - 0.4) / (d * 0.55))
        cover = shawl(0.28 * (1 - down)).moved(cast.about((0, 0.72, 0), rx(lean + breathe)))
        shot.add(cover.moved(place(DAD + v3(0.0, -0.262, -0.040))))
        hers = v3(0.43, 0.0, -0.44)
        reach_l = mix((0.22, 1.08, -0.32), (0.23, 0.90, -0.31), down)
        reach_r = mix((0.21, 1.08, -0.54), (0.22, 0.90, -0.53), down)
        shot.add(self.girl(t, hers, -math.pi / 2, "reach", "reach", outfit="night", smile=0.45, sad=0.6, nod=0.04, turn=0.35,
                           closed=(u % 2.9) > 2.75, left_at=self.near(hers, -math.pi / 2, reach_r),
                           right_at=self.near(hers, -math.pi / 2, reach_l)))
        shot.add(put(office.laptop(), v3(-0.34, DESK, -0.06), 0.55), office.mug((-0.40, DESK, 0.14)))
        shot.add(office.clock((-0.14, 1.86, -2.02), 2.5, 0.13))
        shot.lamps = [((0.20, 1.20, 0.10), 0.60, 0.50, False), ((-0.34, 0.90, -0.06), 0.40, 0.55, True)]
        shot.dark = 0.34
        return shot

    # ------------------------------------------------ 13 he falls
    FALLEN = (-0.36, 0.0, 0.14)  # where his feet stay

    def fallen(self, t) -> Soup:
        """him on the floor where the fall leaves him, eyes shut"""
        pos = v3(*self.FALLEN)
        him = family.nanna(t, "down", "down", outfit="tee", glasses=False, slippers=None, tired=1.0, smile=0.0, sad=0.5,
                           closed=True)
        return put(him, pos, 0.12).moved(cast.about(tuple(pos), rz(1.50))).moved(place((0.0, 0.17, 0.0)))

    def beside(self, t, v, d) -> Shot:
        """on the floor beside him, calling"""
        k = ease(v / d)
        shot = self.shot("flat", NIGHT, mix((-2.12, 1.36, 1.84), (-2.04, 1.22, 1.56), k), mix((-1.50, 0.34, -0.02), (-1.52, 0.34, 0.00), k),
                         42, focus=(-1.55, 0.35, -0.05), reach=0.9)
        hers = v3(-1.40, 0.0, -0.22)
        shake = 0.014 * math.sin(v * 15)
        shot.add(self.fallen(t))
        shot.add(self.girl(t, hers, -0.55, "reach", "reach", legs="sit", outfit="night", smile=0.0, sad=1.0, tears=1.0,
                           nod=0.24, turn=0.10, mouth=0.35 + 0.3 * abs(math.sin(v * 9)), closed=(v % 1.9) > 1.7,
                           left_at=v3(-0.130 + shake, 0.600, 0.260), right_at=v3(0.080 + shake, 0.580, 0.280)))
        shot.add(wedding.phone((-1.22, 0.010, 0.44), -0.9, 0.3).moved(cast.about((-1.22, 0.010, 0.44), rx(-math.pi / 2))))
        shot.suns.append(((-1.22, 0.035, 0.44), 120, (240, 190, 130), 0.16 + 0.10 * math.sin(t * 7)))
        shot.lamps = [((-1.45, 0.85, 0.55), 0.60, 0.50, False)]
        shot.dark = 0.44
        return shot

    def shot_fall(self, t, u, d) -> Shot:
        sudden = self.word("fall", "నాన్న", 0.55) - 0.15
        down = self.word("fall", "పడిపోయాడు", 0.80) - 0.15
        if u > down + 1.15:
            return self.beside(t, u - down - 1.15, max(0.6, d - down - 1.15))
        grip = ease((u - sudden) / 0.45)
        drop = clamp((u - down) / 0.85)
        fall = 1.50 * drop * drop
        settle = ease((u - down + 0.35) / 1.1)
        eye = mix((0.10, 1.48, 2.90), (-0.85, 1.62, 3.45), settle)
        target = mix((-0.18, 0.92, 0.05), (-1.02, 0.42, 0.14), settle)
        if 0.85 < u - down < 1.25:  # the floor takes him
            jolt = 0.020 * math.sin((u - down) * 55) * (1.25 - (u - down)) / 0.4
            eye, target = eye + v3(0, jolt, 0), target + v3(0, jolt, 0)
        shot = self.shot("flat", NIGHT, eye, target, 40, focus=(-0.6, 0.8, 0.1), reach=2.6)
        pos = v3(-0.36, 0.0, 0.14)
        sway = 0.05 * grip * math.sin(u * 6) * (1 - drop)
        talking = u < sudden and math.sin(t * 2.3) > -0.55
        hands = {"right_at": mix((0.175, 1.290, 0.075), (0.020, 0.995, 0.215), grip)}
        if drop > 0.05:
            hands = {"right_at": mix((0.020, 0.995, 0.215), (0.300, 1.230, 0.150), drop),
                     "left_at": mix((-0.262, 0.700, 0.060), (-0.420, 1.150, 0.120), drop)}
        him = family.nanna(t, "down", "phone", outfit="tee", glasses=True, slippers=None, tired=1.0, sad=0.4 + 0.6 * grip,
                           smile=0.0, mouth=0.55 * abs(math.sin(t * 9.3)) if talking else 0.35 * grip,
                           closed=grip > 0.7, nod=0.18 * grip * (1 - drop), tilt=-0.12 * (1 - grip), lean=0.16 * grip * (1 - drop),
                           **hands)
        body = put(him, pos, 0.12).moved(cast.about(tuple(pos), rz(fall + sway * 0.6))).moved(place((0.0, 0.17 * drop * drop, 0.0)))
        shot.add(body)
        held = nf.Placed(pos, 0.12).world((0.175, 1.292, 0.050))
        if u < sudden + 0.25:
            shot.add(wedding.phone(held, -1.1, 0.2))
        else:  # the phone slips from his hand, the other side still talking
            slip = clamp((u - sudden - 0.25) / 0.6)
            at = mix(held, (-0.20, 0.010, 0.48), slip)
            at = at + v3(0, 0.0, 0) + v3(0.0, 0.25 * math.sin(math.pi * slip), 0.0)
            phone = wedding.phone(at, -0.5, 0.3 + 5.0 * slip * (1 - slip))
            shot.add(phone.moved(cast.about(tuple(at), rx(-math.pi / 2 * ease((slip - 0.6) / 0.4)))))
            if slip >= 1:
                shot.suns.append((tuple(at + v3(0, 0.02, 0)), 130, (240, 190, 130), 0.22 + 0.12 * math.sin(t * 7)))
        startled = ease((u - sudden - 0.2) / 0.4)
        run = ease((u - down - 0.5) / 1.4)
        hers = mix((0.14, 0.0, 0.52), (-1.22, 0.0, 0.46), run)
        cover_mouth = {"left_at": v3(-0.038, 0.778, 0.190), "right_at": v3(0.038, 0.778, 0.190)} if startled > 0.3 and run < 0.2 else {}
        shot.add(self.girl(t, hers, -1.10 - 0.65 * run, "down", "down", outfit="night", walk=u * 10 if 0 < run < 1 else 0.0, smile=0.0,
                           sad=startled, tears=startled, turn=0.45 * run, nod=-0.06 + 0.30 * run, mouth=0.7 * run, **cover_mouth))
        shot.add(put(office.laptop(), nf.LAPTOP), office.mug((0.37, DESK, -0.02)), office.clock((-0.14, 1.86, -2.02), 11.6, 0.13))
        if grip > 0.2 and drop < 0.4:
            shot.pain = ((-0.36, 0.98, 0.24), 0.85 * grip * (1 - drop / 0.4) * (0.75 + 0.25 * math.sin(u * 10)))
        shot.lamps = [self.screen(0.7), ((-0.70, 1.30, 0.70), 0.90, 0.45, False)]
        shot.dark = 0.30 + 0.16 * settle
        return shot

    # ------------------------------------------------ 14 "I will be home tomorrow"
    def ward(self, t, u, shot, *, talking: float, eyes: bool = False, turn: float = 0.55) -> None:
        him_at = v3(0.0, 0.52, -0.835)
        him = nf.Placed(him_at, 0.0, -0.80, pivot=0.72, shift=(0.0, -0.560, -0.015))
        wrist = v3(0.262, 0.800, -0.780)
        shot.add(put(family.nanna(t, "down", "down", legs="sit", lean=-0.80, outfit="gown", slippers=None, glasses=False, tired=1.0,
                                  mouth=talking, smile=0.75, sad=0.30, turn=0.34, tilt=-0.05, nod=0.10,
                                  closed=eyes or (u % 2.9) > 2.62, left_at=him.local((-0.250, 0.800, -0.790)),
                                  left_elbow=him.local((-0.305, 0.800, -0.985)), right_at=him.local(wrist),
                                  right_elbow=him.local((0.318, 0.800, -0.985))), him_at))
        hers = v3(0.545, 0.0, -0.760)
        yaw = -math.pi / 2
        shot.add(self.girl(t, hers, yaw, "reach", "reach", outfit="night", smile=0.35, sad=0.65, tears=0.0, turn=turn, nod=0.02,
                           closed=(u % 3.1) > 2.95, left_at=self.near(hers, yaw, wrist + v3(0.050, -0.012, 0.038)),
                           right_at=self.near(hers, yaw, wrist + v3(0.050, -0.012, -0.040))))

    def shot_ward(self, t, u, d) -> Shot:
        says = self.word("ward", "నాకేం", 0.45) - 0.15
        k = ease(u / d)
        shot = self.shot("ward", WARD, mix((0.92, 1.64, 1.14), (0.70, 1.50, 0.56), k), mix((0.30, 0.93, -0.96), (0.30, 0.96, -1.00), k),
                         46, focus=(0.24, 1.0, -0.95), reach=1.7)
        self.ward(t, u, shot, talking=self.mouth(t) if u >= says else 0.0, turn=0.55 - 0.45 * ease((u - says) / 1.0))
        shot.add(climax.heartbeat(t * 0.9, 0.85))
        shot.lamps = [((0.18, 1.42, -0.70), 0.70, 0.55, False), ((0.52, 1.50, -1.70), 0.36, 0.40, True)]
        shot.dark = 0.24
        return shot

    # ------------------------------------------------ 15 the tomorrow that never came
    def shot_repu(self, t, u, d) -> Shot:
        never = self.word("repu", "ఆ రేపన్నదే", 0.50) - 0.25
        if u < never:
            k = ease(u / never)
            shot = self.shot("ward", WARD, mix((0.40, 1.42, 0.22), (0.30, 1.36, -0.02), k), (0.06, 1.05, -1.12), 38,
                             focus=(0.05, 1.1, -1.15), reach=1.2)
            self.ward(t, u, shot, talking=self.mouth(t), eyes=u > never - 0.55)
            shot.add(climax.heartbeat(t * 0.9, 0.7))
            shot.lamps = [((0.05, 1.42, -0.80), 0.62, 0.55, False), ((0.52, 1.50, -1.70), 0.30, 0.40, True)]
            shot.dark = 0.34
            return shot
        v = u - never
        k = ease(v / max(1.0, d - never))
        shot = self.shot("ward", DAWN, mix((0.60, 1.58, 0.90), (0.78, 1.76, 1.62), k), mix((0.22, 0.90, -0.88), (0.22, 0.84, -0.76), k),
                         46, focus=(0.3, 0.9, -0.8), reach=2.2)
        dawn = Soup()
        dawn.add(box((-0.78, 1.62, -2.030), (0.66, 0.68, 0.004)), rgb(176, 214, 250), 1)
        dawn.add(box((-0.78, 1.46, -2.027), (0.66, 0.34, 0.002)), rgb(255, 212, 160), 1)
        for dx, w, h_ in ((-0.33, 0.035, 0.72), (0.0, 0.035, 0.72), (0.33, 0.035, 0.72)):
            dawn.add(box((-0.78 + dx, 1.62, -2.022), (w, h_, 0.010)), rgb(240, 240, 236))
        for dy in (-0.34, 0.34):
            dawn.add(box((-0.78, 1.62 + dy, -2.020), (0.70, 0.035, 0.010)), rgb(240, 240, 236))
        shot.add(dawn)
        shot.add(self.girl(t, (0.60, 0.0, -0.46), -2.05, "down", "down", outfit="night", sad=1.0, smile=0.0, tears=1.0, nod=0.10,
                           turn=0.35 * ease((v - 1.2) / 1.2), closed=(v % 3.0) > 2.8))
        shot.add(climax.heartbeat(0.0, 0.0))
        shot.lamps = [((-0.30, 1.30, -1.30), 0.66, 0.16, False), ((0.56, 0.90, -0.46), 0.40, 0.30, False)]
        shot.dark = 0.26
        return shot

    # ------------------------------------------------ 16 the pressure was too much
    def shot_doctor(self, t, u, d) -> Shot:
        heart = self.word("doctor", "నాన్న గుండె", 0.28) - 0.2
        told = self.word("doctor", "డాక్టర్", 0.70) - 0.2
        if u < heart:
            shot = self.shot("flat", NIGHT, mix((0.10, 1.46, 1.56), (0.05, 1.40, 1.28), ease(u / heart)), (0.0, 1.10, -0.40), 42,
                             focus=(0.0, 1.1, -0.42), reach=1.8)
            shake = 0.006 * math.sin(u * 30)
            shot.add(self.at_desk(t, typing=False, left="head", right="head", tired=1.0, sad=1.0, smile=0.0, closed=True, nod=0.26,
                                  left_at=v3(-0.168 + shake, 1.372, 0.128), right_at=v3(0.168 - shake, 1.372, 0.128)))
            shot.add(put(office.laptop(), nf.LAPTOP))
            self.phone_tags(shot, u, ((300, 470), (760, 560), (330, 1010), (740, 930), (540, 320)), 0.0, 0.16)
            shot.pain = ((0.0, 1.30, -0.44), 0.7 * (0.7 + 0.3 * math.sin(u * 11)))
            shot.grade = "cold"
            shot.lamps = [self.screen(1.0)]
            shot.dark = 0.40
            return shot
        if u < told:  # the line goes flat
            v = u - heart
            k = ease(v / (told - heart))
            shot = self.shot("ward", WARD, mix((0.46, 1.56, -0.40), (0.50, 1.54, -0.80), k), (0.52, 1.50, -1.72), 36,
                             focus=(0.52, 1.5, -1.68), reach=1.0)
            alive = 1.0 - ease((v - 0.25) / 1.2)
            shot.add(climax.heartbeat(t * 0.9, alive))
            shot.suns.append(((0.52, 1.51, -1.66), 190, (90, 220, 120), 0.20))
            shot.lamps = [((0.52, 1.50, -1.60), 0.40, 0.75, False)]
            shot.dark = 0.52
            return shot
        v = u - told
        k = ease(v / max(1.0, d - told))
        shot = self.shot("ward", WARD, mix((-0.56, 1.40, 2.14), (-0.60, 1.30, 1.78), k), (-0.68, 0.84, 0.22), 39,
                         focus=(-0.6, 0.9, 0.3), reach=1.4)
        seat, yaw = v3(-0.92, 0.0, 0.14), 0.90
        sit = nf.seated(seat, yaw)
        hers = v3(-0.45, 0.0, 0.34)
        shoulder = hers + v3(-0.105, 0.680, 0.010)
        shot.add(climax.stool(tuple(seat + v3(-0.05, 0, -0.03))))
        shot.add(put(family.nanna(t, "give", "lap", legs="step", old=True, outfit="doctor", slippers="formal", glasses=False,
                                  mustache=False,
                                  smile=0.05, sad=0.85, nod=0.16, turn=0.05, mouth=0.0,
                                  left_at=sit.local(shoulder + v3(-0.02, 0.0, 0.02)), closed=(v % 2.8) > 2.62), seat, yaw))
        shot.add(self.girl(t, hers, -0.72, "down", "down", outfit="night", sad=1.0, smile=0.0, tears=1.0, turn=0.10, nod=-0.10 + 0.24 * ease((v - 0.8) / 0.8),
                           closed=v > 1.5))
        shot.add(climax.heartbeat(0.0, 0.0))
        shot.lamps = [((-0.50, 1.30, 0.75), 0.75, 0.45, False)]
        shot.dark = 0.30
        return shot

    # ------------------------------------------------ 17 his medicines unopened, her last slip
    def shot_last(self, t, u, d) -> Shot:
        mine = self.word("last", "నా బాక్స్", 0.36) - 0.25
        if u < mine:
            k = ease(u / mine)
            shot = self.shot("flat", NIGHT, mix((0.22, 1.42, 0.74), (0.12, 1.30, 0.55), k), (0.0, 0.76, 0.02), 36,
                             focus=(0.0, 0.77, 0.02), reach=0.8)
            shot.add(medicine_box((-0.13, DESK, 0.00), 0.25), medicine_box((0.04, DESK, -0.06), -0.2, rgb(40, 160, 110)),
                     medicine_box((-0.02, DESK + 0.052, -0.03), 0.05, rgb(230, 130, 40)))
            for x, z, yaw in ((0.13, 0.07, 0.4), (0.06, 0.13, -0.15)):
                shot.add(office.pills((x, DESK + 0.005, z), yaw).moved(cast.about((x, DESK + 0.005, z), rx(-math.pi / 2))))
            shot.add(office.spectacles((-0.14, DESK + 0.010, 0.13), 0.45))
            shot.lamps = [((0.0, 1.05, 0.12), 0.40, 0.60, False)]
            shot.dark = 0.44
            return shot
        v = u - mine
        k = ease(v / max(1.0, d - mine))
        box_at = v3(-0.30, 0.878, 0.43)
        shot = self.shot("kitchen", NIGHT, mix((-0.20, 1.62, 1.32), (-0.27, 1.50, 1.06), k), (-0.29, 0.92, 0.42), 38,
                         focus=(-0.3, 0.9, 0.43), reach=0.8)
        shot.add(climax.open_box(box_at, 1.0), chit(box_at + v3(0.02, 0.100, 0.0), 0.1))
        read = self.word("last", "బాగా తిను", 0.80) - mine - 0.9
        if v > read:
            shot.stamps.append((self.chit_wet, 540, 700 + 6 * math.sin(v * 1.6), nf.pop(v - read), 1.0))
        shot.lamps = [((-0.30, 1.20, 0.60), 0.45, 0.55, False)]
        shot.dark = 0.46
        return shot

    # ------------------------------------------------ 18 his one mistake
    def shot_wrong(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("nanna", LAMPLIT, mix((0.0, 1.30, 1.72), (0.0, 1.24, 1.08), k), mix((0.0, 0.88, -0.62), (0.0, 0.98, -0.62), k),
                         44, focus=(0.0, 1.02, -0.55), reach=1.2)
        self.lamp_lit(shot, t)
        shot.add(climax.falling(u))
        shot.smoke = [(0.272, 0.958, -0.366), (0.330, 0.958, -0.366)]
        shot.dark = 0.36
        return shot

    # ------------------------------------------------ 19 waiting at the door every evening
    def shot_door(self, t, u, d) -> Shot:
        today = self.word("door", "ఆ రేపు", 0.60) - 0.2
        k = ease(u / d)
        eye, target = mix((0.20, 1.24, 2.20), (0.08, 1.14, 1.72), k), mix((0.0, 0.82, -0.40), (0.0, 0.84, -0.45), k)

        def picture(ghost: bool) -> Shot:
            shot = self.shot("doorway", DUSK, eye, target, 44, focus=(0.0, 0.7, -0.4), reach=2.6)
            look = ease((u - today) / 0.8)
            shot.add(self.girl(t, (0.10, 0.0, 0.02), math.pi - 0.30 + 0.0, "hold", "hold", legs="sit", outfit="night", sad=0.6,
                               smile=0.25 * look, tilt=0.14 * (1 - look), nod=-0.08 * look, turn=0.34 * (1 - look),
                               closed=(u % 3.0) > 2.82))
            shot.add(office.teddy((-0.20, 0.006, 0.02), 2.5))
            shot.add(slippers_by((0.33, 0.0, -0.10), 2.7))
            if ghost:
                walk = ease((u - today + 0.4) / max(1.2, d - today + 0.4))
                z = -1.60 + 0.75 * walk
                him = family.nanna(t, "down", "wave" if walk > 0.6 else "down", walk=u * 6.5 if walk < 0.97 else 0.0, outfit="office",
                                   slippers="formal", bag=True, glasses=True, smile=1.0, closed=False, tilt=0.06)
                shot.add(tinted(put(him, (-0.02, 0.0, z), 0.05), rgb(255, 208, 120), 0.62))
                shot.glows.append(((-0.02, 1.0, z), 0.55, 0.28))
            shot.lamps = [((0.34, 1.90, -0.40), 0.70, 0.55, True), ((0.0, 0.80, 0.25), 0.55, 0.45, False)]
            shot.dark = 0.22
            return shot

        seen = ease((u - today) / 0.9) * (1 - ease((u - (d - 1.1)) / 1.0))
        if seen <= 0.01:
            return picture(False)
        return self.through(picture(True), picture(False), 0.62 * seen)

    # ------------------------------------------------ 20 who will plait her hair now
    def shot_who(self, t, u, d) -> Shot:
        tell = self.word("who", "నేను ఎవరికి", 0.40) - 0.2
        want = self.word("who", "నాకు నాన్న", 0.68) - 0.2
        if u < tell:
            k = ease(u / tell)
            shot = self.shot("flat", NIGHT, mix((-0.60, 1.30, 1.94), (-0.70, 1.20, 1.56), k), (-0.85, 0.82, -0.02), 36,
                             focus=(-0.85, 0.82, 0.08), reach=1.4)
            back = ease((u - 0.9) / 0.7) * (1 - ease((u - tell + 0.8) / 0.6))
            shot.add(climax.stool(tuple(STOOL_AT + v3(0, 0, -0.02))))
            hers = BRAID_AT
            shot.add(self.girl(t, hers, 0.0, "hold", "hold", outfit="night", loose=True, sad=1.0, smile=0.0, tears=1.0,
                               turn=-1.0 * back, nod=0.04 + 0.06 * back, mouth=self.mouth(t), closed=(u % 2.9) > 2.75))
            shot.add(comb(hers + v3(0.0, 0.565, 0.225), 0.15))
        elif u < want:
            v = u - tell
            k = ease(v / (want - tell))
            shot = self.shot("flat", NIGHT, mix((-0.72, 1.00, 1.10), (-0.78, 0.96, 0.88), k), (-0.855, 0.86, 0.12), 34,
                             focus=(-0.86, 0.86, 0.22), reach=0.7)
            shot.add(climax.stool(tuple(STOOL_AT + v3(0, 0, -0.02))))
            shot.add(self.girl(t, BRAID_AT, 0.0, "hold", "hold", outfit="night", loose=True, sad=1.0, smile=0.0, tears=1.0,
                               nod=-0.04 + 0.10 * ease(v / 1.5), tilt=0.09, mouth=self.mouth(t), closed=(v % 2.4) > 2.22))
        else:
            v = u - want
            k = ease(v / max(1.0, d - want))
            shot = self.shot("flat", NIGHT, mix((-0.70, 1.12, 1.50), (-0.58, 1.34, 2.20), k), (-0.86, 0.70, 0.08), 36,
                             focus=(-0.86, 0.8, 0.14), reach=1.6)
            shake = 0.012 * math.sin(v * 13)
            shot.add(climax.stool(tuple(STOOL_AT + v3(0, 0, -0.02))))
            shot.add(self.girl(t, BRAID_AT + v3(shake * 0.3, 0, 0), 0.0, "face", "face", outfit="night", loose=True, sad=1.0, smile=0.0,
                               tears=1.0, nod=0.16 + shake, closed=True, mouth=self.mouth(t)))
        shot.add(office.teddy((-0.52, 0.006, 0.20), -0.5))
        shot.lamps = [((-0.82, 1.20, 0.55), 0.62, 0.55, False), ((-0.86, 0.70, -0.30), 0.34, 0.25, False)]
        shot.dark = 0.40
        return shot

    # ------------------------------------------------ 21 forgive me
    def shot_sorry(self, t, u, d) -> Shot:
        lack = self.word("sorry", "అమ్మ లేని", 0.34) - 0.2
        k = ease(u / d)
        shot = self.shot("both", LAMPLIT, mix((0.0, 1.30, 2.48), (0.0, 1.16, 1.98), k), mix((0.0, 0.80, -0.34), (0.0, 0.82, -0.36), k),
                         44, focus=(0.0, 0.8, -0.2), reach=1.6)
        for i, at in enumerate(LAMPS_AT):
            shot.add(little_flame(v3(*at), t + i))
            shot.suns.append((tuple(v3(*at) + v3(0, 0.03, 0.02)), 150, (50, 140, 245), 0.42 + 0.05 * math.sin(t * 11 + i * 2)))
        up = ease((u - lack) / 1.0) * (1 - ease((u - d + 1.3) / 0.8))
        bow = 0.26 * (1 - up)
        shot.add(self.girl(t, (0.0, 0.0, 0.10), 0.0, "namaste", "namaste", legs="sit", outfit="night", sad=1.0, smile=0.0, tears=1.0,
                           nod=bow - 0.10 * up, turn=0.42 * up, mouth=self.mouth(t), closed=bow > 0.18 or (u % 2.8) > 2.62))
        shot.lamps = [((0.0, 1.20, -0.30), 0.75, 0.45, False), ((0.0, 0.66, 0.40), 0.40, 0.50, False)]
        shot.dark = 0.38
        return shot

    # ------------------------------------------------ 22 be born to me
    def cradle(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", WARM, mix((-0.50, 1.06, 1.66), (-0.62, 0.92, 1.30), k), mix((-0.72, 0.55, 0.22), (-0.72, 0.58, 0.24), k),
                         38, focus=(-0.72, 0.55, 0.32), reach=0.9)
        hers = v3(-0.72, 0.0, 0.22)
        rock = 0.022 * math.sin(t * 2.6)
        baby = v3(rock, 0.318 + 0.006 * math.sin(t * 5.2), 0.185)
        roll = -1.05 + rock * 2.0
        doll = office.teddy((0.0, -0.100, 0.0), 0.0)
        doll.extend(worn_spectacles((0.0, 0.069, 0.058), 0.66))
        wrap = Soup()
        wrap.add(ball((0.0, -0.062, 0.006), (0.078, 0.092, 0.064), detail=(24, 16)), rgb(250, 228, 150), 10)
        for dy in (-0.085, -0.035):
            wrap.add(torus((0.0, dy, 0.006), 0.073, 0.005, n=30, k=5, squash=(1, 0.82)), rgb(236, 110, 90))
        doll.extend(wrap)
        shot.add(put(doll, hers + baby, 0.0, 1.30, 0.0, roll))
        open_ = ease((u - self.word("again", "నిన్ను", 0.80) - 0.2) / 0.6)
        shot.add(self.girl(t, hers, 0.0, "hold", "hold", legs="sit", outfit="night", smile=0.95, sad=0.25, tears=1.0,
                           nod=0.20 + 0.02 * math.sin(t * 2.6) - 0.12 * open_, tilt=0.16 + rock, turn=-0.14,
                           closed=u < d - 1.1 and (u % 3.2) > 0.9 and open_ < 0.5, mouth=self.mouth(t),
                           left_at=v3(-0.125 + rock, 0.575, 0.165), right_at=v3(0.085 + rock, 0.535, 0.235)))
        shot.glows.append(((-0.72, 0.62, 0.34), 0.34, 0.20 + 0.10 * ease(u / d)))
        shot.lamps = [((-0.62, 0.95, 0.62), 0.55, 0.55, False), ((-0.72, 0.62, 0.0), 0.35, 0.35, False)]
        shot.dark = 0.34
        return shot

    def shot_again(self, t, u, d) -> Shot:
        said = self.ends[-1] - self.cuts[-2] + 0.45  # when her last words have been said
        if u < said:
            return self.cradle(t, u, d)
        memory = self.held("hook")  # her father and she, as she will keep them
        memory.grade = "memory"
        return self.through(memory, self.cradle(t, u, d), ease((u - said) / 1.6))

    # ------------------------------------------------ the frame
    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.SHOTS)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        image = self.picture(getattr(self, "shot_" + self.SHOTS[k])(t, u, d), t)
        if k == 0:
            strength = ease((2.9 - t) / 0.4)
            for line in self.title:
                line.over(image, strength)
        for start, end, words in self.words:
            if start <= t < end:
                words.over(image)
        show = self.ends[-1] + 1.05  # once her last words have left the screen
        if k == len(self.SHOTS) - 1 and t > show:
            for line in self.ask:
                line.over(image, ease((t - show) / 0.3))
        return image


NIGHT, WARM, WARD, LAMPLIT, HALL, DUSK = nf.NIGHT, nf.WARM, nf.WARD, nf.LAMPLIT, nf.HALL, nf.DUSK
DAWN = {"sun": v3(0.24, 0.22, 0.20), "sky_light": v3(0.56, 0.56, 0.62), "ground_light": v3(0.44, 0.40, 0.40),
        "to_sun": unit(v3(-0.45, 0.55, 0.70)), "fog_most": 0.0}


# ---------------------------------------------------------------- the sounds of the places
def effects(film: ChildFilm, voice: np.ndarray, rate: int) -> np.ndarray:
    """crickets, birds, the stove, the school bell, the phone, the ward, the temple bell: all made here"""
    n = len(voice)
    track = np.zeros(n, np.float32)
    t = np.arange(n) / rate

    def cut(name: str) -> float:
        return film.cuts[film.SHOTS.index(name)]

    def end(name: str) -> float:
        return film.cuts[film.SHOTS.index(name) + 1]

    def at(name: str, word: str, fallback: float) -> float:
        return cut(name) + film.heard(name, word, fallback)

    nights = sum(window(n, rate, a, b) for a, b in ((cut("office"), end("fever")), (cut("fall"), end("fall")),
                                                    (cut("who"), end("who"))))  # crickets far off
    chirp = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 31 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2)
    track += (chirp * nights * 10 ** (-56 / 20)).astype(np.float32)

    rng = np.random.default_rng(4)
    for a, b, level in ((cut("braid"), end("note"), 0.020), (cut("repu") + film.heard("repu", "ఆ రేపన్నదే", 0.5), end("repu"), 0.010),
                        (cut("door"), end("door"), 0.012)):  # birds
        when = a + 0.3
        while when < b - 0.3:
            base = rng.uniform(2400, 3600)
            for i in range(int(rng.integers(2, 5))):
                length = int(0.07 * rate)
                sweep = base + 900 * np.sin(np.linspace(0, math.pi, length))
                peep = (np.sin(2 * np.pi * np.cumsum(sweep) / rate) * np.hanning(length)).astype(np.float32)
                add(track, rate, when + 0.11 * i, peep, level)
            when += float(rng.uniform(0.8, 1.6))
    stove = window(n, rate, cut("braid"), at("braid", "నా కోసం", 0.34) - 0.2) + window(n, rate, cut("note"), at("note", "బాగా", 0.66))
    crackle = noise_band(n, rate, 5200, 2200, 8) * (noise_band(n, rate, 9, 6, 9) ** 2)
    track += (np.clip(crackle, -3, 3) * stove * 10 ** (-52 / 20)).astype(np.float32)

    bell = tone(rate, 1.3, [(880.0, 1.0), (2217.0, 0.6), (3520.0, 0.3)], 4.0, 0.002)  # the school bell
    for i in range(3):
        add(track, rate, cut("ptm") + 0.1 + 0.30 * i, bell, 0.050)
    hum = window(n, rate, cut("ptm"), end("ptm"), 0.3)
    track += (noise_band(n, rate, 520, 380, 11) * (0.6 + 0.4 * np.sin(2 * np.pi * 3.1 * t)) * hum * 10 ** (-46 / 20)).astype(np.float32)

    serve = at("curry", "కూరలో", 0.34) - 0.25
    for i in range(len(CURRY)):  # each piece landing
        add(track, rate, serve + 0.20 * i + 0.24, tone(rate, 0.16, [(1900.0 + 130 * i, 1.0), (3100.0, 0.5)], 34, 0.001), 0.040)

    for i, f in enumerate((587.3, 880.0, 1174.7)):  # the new frock
        add(track, rate, cut("frock") + 0.3 + 0.16 * i, tone(rate, 0.8, [(f, 1.0), (f * 2, 0.3)], 5.0, 0.004), 0.030)
    clap = (noise_band(int(0.05 * rate), rate, 1400, 900, 12) * np.exp(-np.arange(int(0.05 * rate)) / rate * 90)).astype(np.float32)
    for i in range(8):
        add(track, rate, cut("frock") + 0.55 + 0.349 * i, clap, 0.045)

    add(track, rate, at("chest", "అస్సలు", 0.2) - 0.1 + 1.2, tone(rate, 0.25, [(1500.0, 1.0), (2300.0, 0.5)], 22, 0.001), 0.055)  # tea down
    buzz = tone(rate, 0.42, [(160.0, 1.0), (320.0, 0.6), (480.0, 0.3)], 1.0, 0.02)
    for when in (cut("office") + 0.02, cut("doctor") + 0.05, cut("doctor") + 0.80):
        add(track, rate, when, buzz, 0.042)
    ding = tone(rate, 0.6, [(1318.5, 1.0), (1976.0, 0.5)], 7.0, 0.003)
    for i in range(5):
        add(track, rate, cut("doctor") + 0.16 * i, ding, 0.030)

    def heartbeats(a: float, b: float, gap_from: float, gap_to: float, level: float) -> None:
        thud = tone(rate, 0.22, [(58.0, 1.0), (87.0, 0.6)], 16.0, 0.008)
        when = a
        while when < b:
            add(track, rate, when, thud, level)
            add(track, rate, when + 0.17, thud, level * 0.7)
            when += float(np.interp(when, [a, b], [gap_from, gap_to]))

    heartbeats(at("chest", "గుండెల్లో", 0.72) - 0.2, at("chest", "గ్యాస్", 0.88), 0.62, 0.50, 0.18)
    heartbeats(at("fall", "నాన్న", 0.55), at("fall", "పడిపోయాడు", 0.8) + 0.6, 0.66, 0.42, 0.20)
    add(track, rate, at("fall", "పడిపోయాడు", 0.8) + 0.68, tone(rate, 0.7, [(52.0, 1.0), (78.0, 0.7), (131.0, 0.3)], 7.0, 0.004), 0.30)
    clatter = (noise_band(int(0.09 * rate), rate, 2600, 1500, 13) * np.exp(-np.arange(int(0.09 * rate)) / rate * 55)).astype(np.float32)
    for i, gap in enumerate((0.0, 0.14, 0.23)):
        add(track, rate, at("fall", "నాన్న", 0.55) + 0.85 + gap, clatter, 0.09 / (i + 1))

    beep = tone(rate, 0.13, [(988.0, 1.0)], 6.0, 0.006)
    when = cut("ward") + 0.2
    while when < at("repu", "ఆ రేపన్నదే", 0.5) - 0.4:  # the monitor, keeping time
        add(track, rate, when, beep, 0.030)
        when += 1.10
    flat = np.sin(2 * np.pi * 988.0 * t) * window(n, rate, at("doctor", "నాన్న గుండె", 0.28) + 1.0, at("doctor", "డాక్టర్", 0.7), 0.3)
    track += (flat * 10 ** (-44 / 20)).astype(np.float32)

    temple = tone(rate, 4.5, [(392.0, 1.0), (523.3, 0.5), (785.0, 0.4), (1046.5, 0.2)], 1.1, 0.004)
    for when, level in ((cut("amma") + 0.2, 0.050), (cut("wrong") + 0.15, 0.075), (cut("sorry") + 0.1, 0.050)):
        add(track, rate, when, temple, level)
    return track


noise_band, window = nf.noise_band, nf.window


# ---------------------------------------------------------------- the score
def score(film: ChildFilm, seconds: float) -> np.ndarray:
    """trance under her story: soft at first, a beat for the happy days, nothing when he falls or when tomorrow
    does not come, and the theme in full once she has finished"""

    def cut(name: str) -> float:
        return film.cuts[film.SHOTS.index(name)]

    def at(name: str, word: str, fallback: float) -> float:
        return cut(name) + film.heard(name, word, fallback)

    pain = at("chest", "గుండెల్లో", 0.72) - 0.25
    sudden = at("fall", "నాన్న", 0.55) - 0.15
    down = at("fall", "పడిపోయాడు", 0.80) - 0.15
    never = at("repu", "ఆ రేపన్నదే", 0.50) - 0.25
    heart = at("doctor", "నాన్న గుండె", 0.28) - 0.2
    told = at("doctor", "డాక్టర్", 0.70) - 0.2
    said = film.ends[-1]
    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    part = trance.Part
    parts = [
        # who he was to her: soft keys over slow pads
        part(0.0, cut("braid"), minor, pad=0.9, bright=(0.10, 0.40), arp=0.40, step=2, tune=trance.THEME, keys=0.9, tune_from=0.7),
        # mornings, the lunch box, school, supper, the frock: the beat comes in
        part(cut("braid"), cut("office"), bright, pad=0.7, bright=(0.45, 0.65), arp=0.75, bass=0.8, kick=0.75, hats=0.7, clap=0.5),
        part(cut("curry"), cut("office"), bright, tune=trance.LIFT, lead=0.35),
        # the pressure: slower and darker
        part(cut("office"), cut("photo"), dark, pad=0.8, bright=(0.18, 0.28), arp=0.55, bass=0.55, kick=0.6, beat="half"),
        part(cut("photo"), cut("chest"), minor, pad=1.0, bright=(0.22, 0.42), tune=trance.THEME, keys=0.9),
        part(cut("chest"), pain, ("Gm", "Dm"), pad=0.8, bright=(0.15, 0.22), arp=0.45, step=2, kick=0.45, beat="half"),
        part(pain, cut("fever"), ("Gm",), pad=0.7, bright=(0.06, 0.06)),
        part(cut("fever"), cut("rare"), ("Dm", "F", "Gm", "Am"), pad=0.8, bright=(0.22, 0.34), arp=0.30, step=2, tune=trance.THEME,
             keys=0.7),
        part(cut("rare"), cut("fall"), ("F", "C", "Bb", "F"), pad=1.0, bright=(0.35, 0.65), tune=trance.LIFT, lead=0.55),
        # the call, the pain, the fall
        part(cut("fall"), sudden, ("Dm",), pad=0.7, bright=(0.14, 0.20), kick=0.45, beat="half"),
        part(sudden, down, ("Dm",), pad=1.0, bright=(0.2, 0.95), arp=0.7, kick=0.8, beat="build"),
        part(down + 1.2, cut("ward"), ("Dm",), pad=0.6, bright=(0.04, 0.04)),
        # the ward and his promise
        part(cut("ward"), never, ("F", "C", "Dm", "Bb"), pad=0.6, bright=(0.20, 0.32), arp=0.30, step=1),
        # the tomorrow that did not come: silence, then three notes
        part(never + 1.0, cut("doctor"), ("Dm",), pad=0.7, bright=(0.08, 0.25), tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.9),
        part(cut("doctor"), heart + 0.8, ("Dm",), pad=0.8, bright=(0.3, 0.9), arp=0.7, bass=0.7, kick=0.75),
        part(told, cut("last"), ("Gm", "Dm"), pad=0.8, bright=(0.12, 0.25)),
        # the last slip, his photograph
        part(cut("last"), cut("wrong"), dark, pad=0.8, bright=(0.2, 0.3), tune=trance.THEME, keys=1.0, tune_from=0.5),
        part(cut("wrong"), cut("door"), minor, pad=1.25, bright=(0.45, 0.8), arp=0.35, step=2, tune=trance.THEME, lead=0.75),
        part(cut("door"), cut("who"), ("Bb", "F", "Gm", "Am"), pad=0.9, bright=(0.3, 0.55), arp=0.55, kick=0.45, beat="half"),
        part(cut("who"), cut("sorry"), minor, pad=1.0, bright=(0.3, 0.45), tune=trance.LIFT, keys=0.8),
        part(cut("sorry"), cut("again"), ("Bb", "C", "Dm", "Dm"), pad=1.0, bright=(0.35, 0.75)),
        part(cut("again"), said + 0.3, ("Bb", "F", "Gm", "A"), pad=0.9, bright=(0.35, 0.55), arp=0.3, step=2, tune=trance.THEME,
             keys=0.8),
        # and then it opens out
        part(said + 0.3, seconds, ("D",), pad=1.3, bright=(0.75, 1.0), arp=0.95, bass=1.0, kick=0.95, hats=0.8, clap=0.6,
             tune=(("D5", 1.5), ("F#5", 1.5), ("A5", 1), ("B5", 1), ("A5", 3)), lead=1.0),
    ]
    hits = [("swell", cut("braid"), 1.6), ("crash", cut("braid"), 0.6), ("swell", cut("wrong"), 1.8), ("crash", cut("wrong"), 0.7),
            ("impact", cut("wrong") + 0.02, 0.45), ("riser", sudden, max(0.5, down - sudden)), ("impact", down + 0.66, 1.0),
            ("riser", said - 1.5, 1.8), ("crash", said + 0.3, 1.0), ("impact", said + 0.3, 0.55)]
    hushes = [(down, down + 1.15), (never, never + 0.95), (heart + 0.8, told - 0.1)]
    return trance.render(seconds, parts, hits, hushes)


def soundtrack(film: ChildFilm) -> tuple[np.ndarray, int]:
    """the voice in a small room, the score ducking under it, and the sounds of the places: stereo at 48 kHz"""
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= nf.ducking(tune, voice, rate, under=9.0)[:, None]
    after = np.clip((np.arange(n) / rate - film.ends[-1] - 0.25) / 0.6, 0, 1).astype(np.float32)
    tune *= (1 + 1.3 * after)[:, None]  # once she has finished, the music has the room
    both = voice + 0.75 * effects(film, voice, rate)
    track = tune + np.stack([both + 0.13 * nf.room(voice, rate, 41), both + 0.13 * nf.room(voice, rate, 42)], axis=1)
    edge = int(0.6 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    return track.astype(np.float32), rate


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers (0-21) to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate, cuts, starts, ends = voice_track(args.voices)
    film = ChildFilm(voice, rate, cuts, starts, ends, args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            cv2.imwrite(str(args.stills / f"at_{t:06.2f}.png"), film.frame(t))
        print("stills", [round(t, 2) for t in times])
        print("cuts", [round(c, 2) for c in film.cuts])
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="nanna_child_"))
    work.mkdir(parents=True, exist_ok=True)
    frames = [round(c * FPS) for c in film.cuts[:-1]] + [math.ceil(film.length * FPS)]
    again = {int(x) for x in args.only.split(",") if x}
    mine = {int(x) for x in args.shots.split(",") if x}
    parts = []
    for k, (first, last) in enumerate(itertools.pairwise(frames)):
        parts.append(work / f"shot{k}.mp4")
        if mine and k not in mine:
            continue
        if not parts[-1].exists() or k in again:
            encode(film, first, last, parts[-1])
            print(f"shot {k}: {last - first} frames", flush=True)
    if mine:
        return 0
    (work / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    nf.write_wav(work / "sound.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
