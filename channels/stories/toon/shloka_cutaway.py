"""Two shloka explainers in the cutaway style: Rama nama and the Mrityunjaya mantra (owner, 2 Jan 2027).

    PYTHONPATH=src:. python3 -m channels.stories.toon.shloka_cutaway --name rama --dir out/rama [--platform youtube|meta]

Reads lines.json, take.wav (one line per pause) and chant.wav (the shloka sung) in --dir. Posts nothing.
"""
from __future__ import annotations

import argparse
import functools
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon.engine import Renderer, Soup, ball, box, camera, capsule, lathe, project, rgb, torus, v3
from channels.stories.toon.scenic_film import MUSIC as BED
from channels.stories.toon.temple_cutaway import GOLD, INK, WHITE, ease, linga, offerings, temple
from mahanavi.video.rashi_2027_table import font

W, H, FPS = 1080, 1920, 30
CZ = 1.4  # how far forward the cucumber vine stands, clear of the linga behind
FLAT = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], np.float32)  # turns a ring to face the camera


def lamp(s: Soup, x, y, z=0.6):
    s.add(lathe([(0.02, 0), (0.22, 0.1), (0.28, 0.22), (0.02, 0.22)], c=(x, y, z)), rgb(190, 110, 60))
    s.add(ball((x, y + 0.48, z), (0.08, 0.18, 0.08), detail=(8, 6)), rgb(255, 196, 40))


def lotus(s: Soup, x, y, z, r=1.0, colour=(240, 130, 170)):
    for k in range(12):
        a = k * math.pi / 6
        s.add(ball((x + r * 0.7 * math.cos(a), y + 0.12, z + r * 0.7 * math.sin(a)), (r * 0.34, r * 0.13, r * 0.34),
                   detail=(10, 8)), rgb(*colour))
    s.add(ball((x, y + 0.14, z), (r * 0.62, r * 0.16, r * 0.62)), rgb(250, 200, 70))


def ground(night: bool, mountains: bool) -> Soup:
    s = Soup()
    s.add(box((0, -5.1, -1.0), (16.0, 10.0, 6.0)), rgb(*(96, 84, 120) if night else (150, 96, 62)))
    s.add(box((0, -0.06, -1.0), (16.0, 0.12, 6.0)), rgb(*(232, 236, 248) if night else (188, 160, 120)))
    if mountains:
        for x, h, z in ((-5.0, 5.5, -7.0), (0.6, 7.5, -9.0), (5.4, 5.0, -7.5)):
            s.add(lathe([(h * 0.62, 0), (h * 0.3, h * 0.55), (0.02, h)], c=(x, -0.1, z)), rgb(132, 136, 180))
            s.add(lathe([(h * 0.24, h * 0.62), (0.02, h * 1.02)], c=(x, -0.1, z + 0.05)), rgb(244, 248, 255))
    rng = np.random.default_rng(3)
    for _ in range(320):
        x, y = rng.uniform(-6, 6), rng.uniform(-9, -0.4)
        s.add(ball((x, y, 2.05), v3(1, 0.7, 0.5) * rng.uniform(0.04, 0.12), detail=(8, 6)),
              rgb(*(130, 120, 165) if night else (118, 74, 50)))
    return s


def beads(s: Soup, cx, y0, z, count, spread):
    """a heap of small golden beads: the thousand names"""
    rng = np.random.default_rng(9)
    for k in range(count):
        up = k / max(1, count)
        r = spread * (1 - up) * math.sqrt(rng.uniform(0, 1))
        a = rng.uniform(0, 6.28)
        s.add(ball((cx + r * math.cos(a), y0 + 0.09 + up * spread * 0.9, z + r * math.sin(a) * 0.5), (0.1, 0.1, 0.1),
                   detail=(8, 6)), rgb(*(255, 196, 50) if k % 3 else (236, 150, 40)))


def balance(s: Soup, tilt: float):
    wood = rgb(140, 84, 48)
    s.add(lathe([(0.9, 0), (0.9, 0.2), (0.3, 0.35), (0.16, 0.4), (0.16, 4.2), (0.28, 4.35), (0.02, 4.5)], c=(0, 0, 0)), wood)
    ends = []
    for sign in (-1, 1):
        x, y = sign * 2.1 * math.cos(tilt), 4.1 + sign * 2.1 * math.sin(tilt)
        ends.append((x, y))
        for dx in (-0.85, 0.85):
            s.add(capsule((x, y, 0), (x + dx, y - 2.0, 0), 0.025), rgb(230, 190, 90))
        s.add(lathe([(0.05, 0), (0.95, 0.14), (1.05, 0.3), (0.02, 0.18)], c=(x, y - 2.2, 0)), rgb(222, 166, 60))
    s.add(capsule((ends[0][0], ends[0][1], 0), (ends[1][0], ends[1][1], 0), 0.1), wood)
    return ends


def cucumber(s: Soup, ripe: float, gap: float):
    """a dosakaya on its vine; ripe turns it yellow, gap lets it come away from the stalk and settle"""
    green, gold = np.array((96, 160, 62)), np.array((246, 196, 56))
    colour = rgb(*(green + (gold - green) * ripe).astype(int))
    x, y = 0.2 + 1.1 * gap, 0.9
    s.add(ball((x, y, CZ), (1.15, 0.9, 0.9), detail=(28, 20)), colour)
    for k in range(-2, 3):  # the stripes of a dosakaya
        s.add(torus((x + k * 0.38, y, CZ), 0.9 * math.sqrt(1 - (k * 0.38 / 1.15) ** 2), 0.022,
                    m=np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], np.float32) @ FLAT), rgb(250, 226, 130))
    stalk = rgb(90, 130, 50)
    s.add(capsule((-1.6, 1.25, CZ), (-1.08, 0.98, CZ), 0.1), stalk)
    if gap < 0.05:
        s.add(capsule((-1.12, 1.0, CZ), (-0.9, 0.92, CZ), 0.1), stalk)
    pts = [(-4.6, 0.15), (-3.6, 0.8), (-2.6, 0.75), (-1.6, 1.25)]
    for a, b in zip(pts, pts[1:]):
        s.add(capsule((a[0], a[1], CZ), (b[0], b[1], CZ), 0.1), stalk)
    for lx, ly, r in ((-3.7, 1.35, 0.62), (-2.5, 1.5, 0.5), (-4.4, 0.75, 0.45)):
        s.add(ball((lx, ly, CZ - 0.3), (r, r * 0.75, 0.12)), rgb(72, 140, 66))


def shiva(s: Soup, there: bool = False):
    if there:  # the temple behind already holds the linga
        return
    s.add(box((0, 0.2, -0.4), (2.8, 0.4, 1.8)), rgb(190, 172, 150))
    for part in (linga(0.4),):
        s.items.extend(part.items)


def child(s: Soup, x, shirt, z=1.3):
    """a small child standing with folded hands"""
    skin, hair = rgb(232, 176, 128), rgb(40, 28, 24)
    for dx in (-0.2, 0.2):
        s.add(capsule((x + dx, 0.15, z), (x + dx, 0.7, z), 0.13), rgb(70, 60, 90))
    s.add(lathe([(0.5, 0.0), (0.38, 0.5), (0.24, 1.05), (0.02, 1.1)], c=(x, 0.65, z)), rgb(*shirt))
    s.add(ball((x, 2.15, z), (0.46, 0.48, 0.42), detail=(24, 16)), skin)
    s.add(ball((x, 2.38, z - 0.08), (0.5, 0.36, 0.46), detail=(20, 14)), hair)
    for dx in (-0.16, 0.16):
        s.add(ball((x + dx, 2.14, z + 0.41), (0.055, 0.07, 0.03), detail=(8, 6)), hair)
    s.add(capsule((x - 0.11, 1.9, z + 0.4), (x + 0.11, 1.9, z + 0.4), 0.025), rgb(160, 60, 60))
    for side in (-1, 1):
        s.add(capsule((x + side * 0.33, 1.55, z + 0.1), (x + side * 0.08, 1.35, z + 0.5), 0.1), skin)
    s.add(ball((x, 1.42, z + 0.52), (0.1, 0.18, 0.08), detail=(8, 6)), skin)


def habit(s: Soup, u: float) -> list:
    """the children's habit: before school (the sun) and before sleep (the moon)"""
    child(s, -2.1, (240, 190, 40))
    child(s, 2.1, (220, 70, 130))
    words = []
    if u > 0.2:
        s.add(ball((-2.1, 3.9, 0.3), (0.55, 0.55, 0.4), detail=(24, 16)), rgb(255, 176, 30))
        for k in range(10):
            a = k * math.pi / 5
            s.add(capsule((-2.1 + 0.72 * math.cos(a), 3.9 + 0.72 * math.sin(a), 0.3),
                          (-2.1 + 0.95 * math.cos(a), 3.9 + 0.95 * math.sin(a), 0.3), 0.05), rgb(255, 200, 60))
        words.append(("బడికి ముందు", (-2.1, 5.25, 0.3), 54, GOLD))
    if u > 0.5:
        for k in range(11):  # a crescent
            a = math.radians(75 + k * 21)
            s.add(ball((2.1 + 0.62 * math.cos(a), 3.9 + 0.62 * math.sin(a), 0.3), (0.22 - 0.028 * abs(k - 5),) * 3,
                       detail=(10, 8)), rgb(236, 240, 255))
        words.append(("నిద్రకు ముందు", (2.1, 5.25, 0.3), 54, WHITE))
    return words


def rama_scene(i: int, u: float) -> tuple[Soup, list]:
    s, words = Soup(), []
    if i == 11:
        lotus(s, 0, 0, 0.3, 1.2)
        s.add(ball((0, 2.2, 0.0), (0.8, 0.8, 0.65), detail=(24, 16)), rgb(255, 188, 60))
        words.append(("రామ", (0, 2.2, 0.9), 92, WHITE))
        words += habit(s, u)
    elif i == 0:  # the hook: one name on a lotus, under the snow peaks
        lotus(s, 0, 0, 0.3, 2.1)
        s.add(ball((0, 2.3, 0.3), (1.35, 1.35, 1.0), detail=(28, 20)), rgb(255, 188, 60))
        s.add(torus((0, 2.3, 0.3), 1.65, 0.06, m=FLAT), rgb(255, 232, 150))
        words.append(("రామ", (0, 2.3, 1.6), 150, WHITE))
    elif i == 1:  # the chant
        for x in (-2.4, -1.2, 0, 1.2, 2.4):
            lamp(s, x, 0.0)
        lotus(s, 0, 0.0, -0.8, 1.5)
    elif i in (2, 3):  # the thousand names
        beads(s, 0, 0, 0.2, int(60 + 520 * ease(u / 0.8)) if i == 2 else 580, 2.9)
        words.append(("వేయి నామాలు", (0, 3.5, 0.5), 76, GOLD))
    elif i == 4:  # Shiva's answer: one name
        shiva(s)
        s.add(ball((0, 3.9, 0.0), (0.85, 0.85, 0.7), detail=(24, 16)), rgb(255, 188, 60))
        words.append(("రామ", (0, 3.9, 0.9), 104, WHITE))
    elif i == 5:  # weighed: the thousand against the one
        ends = balance(s, 0.2 * (1 - ease((u - 0.25) / 0.45)))
        (lx, ly), (rx, ry) = ends
        beads(s, lx, ly - 2.05, 0, 150, 0.85)
        s.add(ball((rx, ry - 1.5, 0), (0.6, 0.6, 0.6), detail=(24, 16)), rgb(255, 188, 60))
        words += [("రామ", (rx, ry - 1.5, 0.7), 72, WHITE), ("వేయి నామాలు", (lx, ly - 2.75, 0.6), 48, GOLD),
                  ("ఒక్క నామం", (rx, ry - 2.75, 0.6), 48, GOLD)]
    elif i in (6, 7):  # why every day: three times
        for k, x in enumerate((-2.0, 0.0, 2.0)):
            if i == 7 or u > 0.18 + 0.2 * k:
                y = 3.0 if k == 1 else 2.2
                s.add(ball((x, y, 0.2), (0.75, 0.75, 0.6), detail=(24, 16)), rgb(255, 188, 60))
                words.append(("రామ", (x, y, 1.0), 66, WHITE))
        for x in (-2.0, 0.0, 2.0):
            lamp(s, x, 0.0)
    else:  # morning or night, then the ask
        lotus(s, 0, 0, 0.3, 1.9)
        s.add(ball((0, 2.6, 0.3), (1.2, 1.2, 0.9), detail=(28, 20)), rgb(255, 188, 60))
        words.append(("శ్రీ రామ", (0, 2.6, 1.5), 92, WHITE))
        for x in (-2.8, 2.8):
            lamp(s, x, 0.0)
    return s, words


def mrity_scene(i: int, u: float) -> tuple[Soup, list]:
    s, words = Soup(), []
    if i == 11:
        words += habit(s, u)
    elif i == 0:
        cucumber(s, 1.0, 0.0)
        words.append(("దోసపండు", (0.2, 2.5, 0.8), 88, GOLD))
    elif i in (1, 2):  # the chant, then the three eyed one
        shiva(s, True)
        for x in (-2.5, -1.75, 1.75, 2.5):
            lamp(s, x, 0.0)
        if i == 2:
            for k, (x, y) in enumerate(((-1.25, 3.5), (0.0, 4.3), (1.25, 3.5))):
                if u > 0.2 + 0.18 * k:
                    s.add(ball((x, y, 0), (0.52, 0.3, 0.2), detail=(24, 16)), rgb(248, 244, 232))
                    s.add(ball((x, y, 0.2), (0.2, 0.2, 0.1)), rgb(40, 30, 60) if k != 1 else rgb(230, 80, 30))
            words.append(("త్రినేత్రుడు", (0, 5.25, 0), 64, GOLD))
    elif i == 3:  # fragrance that nourishes
        shiva(s, True)
        rng = np.random.default_rng(4)
        for k in range(16):
            x, y = rng.uniform(-3.0, 3.0), rng.uniform(1.4, 5.0)
            if abs(x) < 1.0 and y < 3.4:
                continue
            if u > 0.04 * k:
                for n in range(5):
                    a = n * 1.256
                    s.add(ball((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a), 0.2), (0.14, 0.14, 0.06), detail=(8, 6)),
                          rgb(*(255, 240, 246) if k % 2 else (255, 150, 60)))
                s.add(ball((x, y, 0.28), (0.09, 0.09, 0.06), detail=(8, 6)), rgb(250, 200, 40))
        words.append(("సుగంధం · పోషణ", (0, 5.6, 0), 64, GOLD))
    elif i == 4:  # ripening, then coming away by itself
        cucumber(s, ease(u / 0.5), ease((u - 0.65) / 0.3))
        words.append(("పండింది" if u > 0.45 else "పండుతోంది", (0.2, 2.5, 0.8), 70, GOLD))
    elif i == 5:  # free of the bond
        cucumber(s, 1.0, 1.0)
        words += [("బంధం నుంచి విముక్తి", (-0.9, 3.1, 0.8), 66, GOLD), ("తొడిమ", (-2.4, 0.35, 0.8), 46, WHITE)]
        s.add(lathe([(0.3, 0), (0.75, 0.25), (0.8, 0.6), (0.35, 0.95), (0.45, 1.15), (0.02, 1.15)], c=(2.9, 2.5, -0.4)),
              rgb(232, 180, 60))
        words.append(("అమృతం", (2.9, 4.1, 0), 54, WHITE))
    elif i in (6, 7, 8):  # why every day
        shiva(s, True)
        for x in (-2.5, -1.75, 1.75, 2.5):
            lamp(s, x, 0.0)
        label = {7: "ధైర్యం · ఆరోగ్యం · ఆయుష్షు", 8: "వైద్యం + ప్రార్థన"}.get(i)
        if label:
            words.append((label, (0, 4.2, 0), 60, GOLD))
    else:  # the rosary of 108
        shiva(s, True)
        n = 108 if i > 9 else int(108 * ease(u / 0.6))
        if i >= 9:
            for k in range(n):
                a = math.pi / 2 - k / 108 * 2 * math.pi
                s.add(ball((2.75 * math.cos(a), 2.4 + 2.75 * math.sin(a), 0.2), (0.075, 0.075, 0.075), detail=(8, 6)),
                      rgb(150, 82, 44))
            words.append(("11 లేదా 108", (0, 4.15, 0.6), 66, GOLD))
    return s, words


VIDEOS = {
    "rama": {
        "scene": rama_scene, "night": True, "mountains": True,
        # one heading for every picture, in order; picture 1 is the sung shloka
        "heads": [("శివుడు చెప్పిన", "రామ నామ రహస్యం"), ("శ్లోకం", "శ్రీ రామ రామేతి"), ("పార్వతి ప్రశ్న", "సులభ మార్గం ఏది?"),
                  ("శివుడి సమాధానం", "రామ రామ రామ"), ("అర్థం", "రామ నామంలో ఆనందం"), ("ఒక్క రామ నామం", "వేయి నామాలతో సమానం"),
                  ("రోజూ ఎందుకు?", "చదవాలి"), ("పెద్దల మాట", "మూడుసార్లు చాలు"), ("ఫలితం", "మనసుకు ప్రశాంతత"),
                  ("ఎప్పుడు?", "ఉదయం లేదా రాత్రి"), ("శ్రీ రామ", "జయ రామ"), ("పిల్లలకు", "అలవాటు చేయండి")],
        "pada": ["శ్రీ రామ రామ రామేతి", "రమే రామే మనోరమే", "సహస్రనామ తత్తుల్యం", "రామ నామ వరాననే"],
        "thumb": ("ఒక్క రామ నామం", "వేయి నామాలా?", "శివుడు ఏం చెప్పాడు?"),
    },
    "mrity": {
        "scene": mrity_scene, "night": False, "mountains": False, "temple": True,
        "heads": [("మృత్యుంజయ మంత్రం", "దోసపండు ఎందుకు?"), ("మంత్రం", "మహా మృత్యుంజయం"), ("త్ర్యంబకం యజామహే", "మూడు కన్నుల శివుడు"),
                  ("సుగంధిం పుష్టివర్ధనం", "పోషించి బలమిచ్చేవాడు"), ("ఉర్వారుకమివ", "పండిన దోసపండులా"),
                  ("మృత్యోర్ముక్షీయ", "బంధం నుంచి విడిపించు"), ("రోజూ ఎందుకు?", "చదవాలి"), ("సంప్రదాయం", "భయం పోయి ధైర్యం"),
                  ("గుర్తుంచుకోండి", "వైద్యం కూడా అవసరం"), ("ఎలా జపించాలి?", "ఉదయం ప్రశాంతంగా"),
                  ("ఓం", "నమః శివాయ"), ("పిల్లలకు", "అలవాటు చేయండి")],
        "pada": ["ఓం త్ర్యంబకం యజామహే", "సుగంధిం పుష్టివర్ధనమ్", "ఉర్వారుకమివ బంధనాన్", "మృత్యోర్ముక్షీయ మాఽమృతాత్"],
        "thumb": ("దోసపండుకీ", "మృత్యువుకీ", "ఏమిటి సంబంధం?"),
    },
}


def picture_for(name: str, line: int) -> int:
    """the picture shown while spoken line number `line` (0 based, the ask counted once) is heard; 1 is the chant"""
    return {"rama": [0, 2, 4, 5, 6, 7, 8, 9, 11, 10], "mrity": [0, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10]}[name][line]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True, choices=sorted(VIDEOS))
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--platform", default="youtube", choices=("youtube", "meta"))
    ap.add_argument("--stills", default="")
    ap.add_argument("--thumb", action="store_true")
    ap.add_argument("--bg", type=Path, help="folder of f0000.png.. with a moving camera, used behind the words")
    a = ap.parse_args(argv)
    v = VIDEOS[a.name]
    lines = json.loads((a.dir / "lines.json").read_text(encoding="utf-8"))
    x, rate = narration.read(str(a.dir / "take.wav"))
    spans = narration.scene_spans(x, rate, lines)
    use = [*range(len(lines) - 2), len(lines) - (2 if a.platform == "youtube" else 1)]
    lines, spans = [lines[k] for k in use], [spans[k] for k in use]
    c, crate = narration.read(str(a.dir / "chant.wav"))
    assert crate == rate
    first, s_first = narration.assemble(x, rate, spans[:1], gap=0.35, lead=0.2, tail=0.4)
    rest, s_rest = narration.assemble(x, rate, spans[1:], gap=0.35, lead=0.4, tail=1.4)
    voice = np.concatenate([first, c, rest])
    t_chant = len(first) / rate
    t_rest = t_chant + len(c) / rate
    starts = [s_first[0], t_chant, *[t_rest + s for s in s_rest]]
    total = len(voice) / rate
    ends = [*starts[1:], total]
    tag = f"{a.platform}_3d" if a.bg else a.platform
    narration.write(str(a.dir / f"{a.platform}.wav"), voice, rate)
    lines = [lines[0], "", *lines[1:]]
    durations = [spans[0][1] - spans[0][0], 0, *[s1 - s0 for s0, s1 in spans[1:]]]

    groups = []
    for line, length, at in zip(lines, durations, starts, strict=True):
        words = line.split()
        weight = np.cumsum([0] + [len(w) + 1 for w in words])
        when = [at + length * k / weight[-1] for k in weight[:-1]]
        groups.append([list(zip(when[j:j + 3], words[j:j + 3])) for j in range(0, len(words), 3)])

    # which picture each stretch shows; picture 1 is the chant
    pics = [picture_for(a.name, 0), 1, *[picture_for(a.name, n) for n in range(1, len(lines) - 1)]]
    if v.get("temple"):
        behind = temple()
        behind.items.extend(offerings(6, 1.0).items + linga(0.0).items)
        still = behind.arrays()
        look = {"top": rgb(255, 150, 70), "low": rgb(255, 226, 160), "fog": rgb(255, 205, 140), "fog_start": 34.0}
    else:
        still = ground(v["night"], v["mountains"]).arrays()
        look = {"top": rgb(52, 36, 92), "low": rgb(246, 150, 112), "fog": rgb(226, 150, 140), "fog_start": 34.0}
    renderer = Renderer(ss=1.6)
    eye, target = v3(0, 3.7, 17.5), v3(0, 2.5, 0)
    vp = camera(eye, target, 40)  # the camera never moves: moving edges shivered

    def text(d, y, words, size, fill, width=860, x=505):
        while font(size, 800).getlength(words) > width:
            size -= 2
        d.text((x, y), words, font=font(size, 800), fill=fill, anchor="mm", stroke_width=max(5, size // 11),
               stroke_fill=INK)

    drawn: dict = {}
    moving = sorted(a.bg.glob("f*.png")) if a.bg else []

    @functools.lru_cache(maxsize=150)
    def still_of(n):
        return Image.open(moving[n]).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")

    def behind_at(t):
        """the film behind the words, forward and back so it never jumps, slowing at each turn"""
        at = (len(moving) - 1) * (1 - math.cos(math.pi * t / 15.0)) / 2
        n = int(at)
        return Image.blend(still_of(n), still_of(min(n + 1, len(moving) - 1)), at - n)

    def scene_image(pic, u):
        soup, labels = v["scene"](pic, u)
        batches = [soup.arrays()] if soup.items else []
        key = b"".join(np.asarray(part).tobytes() for batch in batches for part in batch)
        if drawn.get("key") != key:  # most frames hold a finished picture: draw it once
            img = renderer.render(batches, vp, eye, focus=(0, 1.5, 0), reach=7.5, look=look, still=still)
            drawn.update(key=key, image=Image.fromarray(img[:, :, ::-1].copy()).convert("RGBA"))
        return drawn["image"].copy(), labels

    def frame(t):
        i = max(k for k, s in enumerate(starts) if s - 0.15 <= t or k == 0)
        st = max(0.0, t - starts[i])
        u = st / (ends[i] - starts[i])
        pic = pics[i]
        if moving:  # words only: the drawn props would not sit in this picture
            image = behind_at(t)
            note = {8: "వైద్యం + ప్రార్థన", 9: "11 లేదా 108 సార్లు", 11: "బడికి ముందు · నిద్రకు ముందు"}.get(pic)
            labels = [(note, None, 60, GOLD)] if note else []
        else:
            image, labels = scene_image(pic, u)
        veil = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(veil)
        d.rounded_rectangle([60, 228, 950, 478], 40, fill=(30, 12, 10, 205))
        top = 1150 if moving else 520  # the sung words sit below the linga, not over it
        if i != 1:
            d.rounded_rectangle([70, 1390, 940, 1520], 36, fill=(20, 8, 8, 185))
        else:
            d.rounded_rectangle([60, top, 950, top + 440], 40, fill=(96, 14, 24, 232), outline=GOLD, width=5)
        image = Image.alpha_composite(image, veil)
        d = ImageDraw.Draw(image)
        head = v["heads"][pic]
        text(d, 300, head[0], 66, WHITE)
        text(d, 400, head[1], 96, GOLD)
        if i == 1:  # the shloka, each quarter lighting as it is sung
            now = min(3, int(u * 4))
            for n, pada in enumerate(v["pada"]):
                text(d, top + 75 + n * 97, pada, 66, GOLD if n == now else WHITE, 830)
        else:
            for label, at, size, fill in labels:
                px, py = (505, 570) if at is None else project(vp, at)[:2]
                half = font(size, 800).getlength(label) / 2 + 12
                text(d, max(py, 545), label, size, fill, 900, min(max(px, half + 30), 970 - half))
            group = [g for g in groups[i] if g[0][0] <= t + 0.05]
            group = group[-1] if group else groups[i][0]
            size = 58
            while font(size, 800).getlength(" ".join(w for _, w in group)) > 820:
                size -= 2
            f = font(size, 800)
            left = 505 - f.getlength(" ".join(w for _, w in group)) / 2
            said = [w for when, w in group if when <= t + 0.05]
            for n, (_, word) in enumerate(group):
                d.text((left, 1455), word, font=f, fill=GOLD if n == len(said) - 1 else WHITE, anchor="lm",
                       stroke_width=5, stroke_fill=INK)
                left += f.getlength(word + " ")
        return image.convert("RGB")

    if a.thumb:  # the question big in the middle square, no answer shown
        image = behind_at(12.0) if moving else scene_image(0 if a.name == "mrity" else 1, 1.0)[0]
        veil = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(veil)
        d.rounded_rectangle([50, 440, 1030, 800], 48, fill=(30, 12, 10, 230))
        d.rounded_rectangle([90, 1330, 990, 1470], 36, fill=(132, 16, 30, 240), outline=GOLD, width=6)
        image = Image.alpha_composite(image, veil)
        d = ImageDraw.Draw(image)
        one, two, three = v["thumb"]
        text(d, 540, one, 118, WHITE, 920, 540)
        text(d, 700, two, 156, GOLD, 920, 540)
        text(d, 1400, three, 80, WHITE, 840, 540)
        image.convert("RGB").save(a.dir / ("thumb_3d.jpg" if moving else "thumb.jpg"), quality=92)
        return 0
    if a.stills:
        shots = [frame(float(t)).resize((360, 640)) for t in a.stills.split(",")]
        sheet = Image.new("RGB", (360 * 4, 640 * -(-len(shots) // 4)))
        for n, shot in enumerate(shots):
            sheet.paste(shot, (360 * (n % 4), 640 * (n // 4)))
        sheet.save(a.dir / "sheet.jpg", quality=90)
        print(" ".join(f"{s:.1f}" for s in starts), f"total {total:.1f}")
        return 0
    p = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", str(a.dir / f"{a.platform}.wav"), "-stream_loop", "-1", "-i", str(BED), "-filter_complex",
         "[2:a]volume=0.10[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{total:.3f}", str(a.dir / f"{tag}.mp4")],
        stdin=subprocess.PIPE)
    for k in range(int(round(total * FPS))):
        t = k / FPS
        p.stdin.write(frame(t).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{total:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
