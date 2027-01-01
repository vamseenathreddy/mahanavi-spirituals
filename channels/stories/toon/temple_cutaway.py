"""Cutaway sample: what lies under a Shiva linga at its installation (owner asked for an example, 2 Jan 2027).

    PYTHONPATH=src:. python3 -m channels.stories.toon.temple_cutaway --dir out/temple [--stills 1,9]

Reads lines.json and take.wav in --dir. Posts nothing.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import engine
from channels.stories.toon.engine import (
    Renderer,
    Soup,
    ball,
    box,
    camera,
    capsule,
    lathe,
    project,
    rgb,
    torus,
    v3,
)
from mahanavi.video.rashi_2027_table import font

W, H, FPS = 1080, 1920, 30  # the upright frame; --wide turns it on its side
from channels.stories.toon.scenic_film import MUSIC as BED
GOLD, WHITE, INK = (255, 214, 64), (255, 255, 255), (28, 10, 8)
HEADS = [("శివలింగం కింద", "ఏముంటుంది?"), ("ప్రతిష్ఠకు ముందు", "పీఠం కింద స్థలం"), ("మొదట", "నవరత్నాలు"),
         ("తర్వాత", "లోహాలు, నవధాన్యాలు"), ("వాటిపైన", "పూజించిన యంత్రం"), ("ఆ తర్వాతే", "శివలింగ ప్రతిష్ఠ"),
         ("అష్టబంధనం అంటే", "ఎనిమిది పదార్థాల బంధం"), ("మంత్రాలతో", "ప్రాణ ప్రతిష్ఠ"),
         ("పంచాక్షరి", "న · మ · శి · వా · య"), ("భక్తితో నమస్కరించండి", "ఓం నమః శివాయ"),
         ("భక్తితో నమస్కరించండి", "ఓం నమః శివాయ")]
ELEMENTS = [("న", "భూమి", (170, 110, 60)), ("మ", "నీరు", (40, 130, 230)), ("శి", "అగ్ని", (235, 80, 40)),
            ("వా", "వాయువు", (150, 210, 220)), ("య", "ఆకాశం", (110, 90, 200))]
GEMS = [(220, 40, 60), (40, 180, 90), (50, 110, 230), (250, 200, 40), (240, 240, 250), (160, 70, 200),
        (250, 120, 50), (60, 200, 210), (240, 140, 170)]


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def temple(wide: bool = False) -> Soup:
    """everything that never moves; a wide frame needs ground out to the sides and something standing on it"""
    s = Soup()
    soil, dark = rgb(168, 94, 52), rgb(74, 40, 30)
    half = 14.0 if wide else 6.5  # how far out the ground goes
    for sign in (-1, 1):
        x, w = sign * (1.9 + half) / 2, half - 1.9
        s.add(box((x, -5.0, -0.6), (w, 10.0, 1.6)), soil)
        s.add(box((x, 0.05, -1.2), (w, 0.16, 3.0)), rgb(188, 170, 140))
    s.add(box((0, -8.4, -0.6), (3.8, 10.0, 1.6)), rgb(132, 72, 42))
    s.add(box((0, -1.7, -1.7), (3.8, 3.4, 0.6)), dark)
    rng = np.random.default_rng(5)
    for _ in range(950 if wide else 420):
        x, y = rng.uniform(-half + 0.5, half - 0.5), rng.uniform(-10, -0.3)
        if abs(x) < 2.05 and y > -3.6:
            continue
        s.add(ball((x, y, 0.2), v3(1, 0.7, 0.5) * rng.uniform(0.04, 0.13), detail=(8, 6)),
              rgb(*(190, 130, 82) if rng.random() < 0.6 else (112, 68, 46)))
    stone = rgb(206, 186, 156)
    for x in (-1.9, 1.9):  # the pit's stone lining
        s.add(box((x, -1.65, -0.46), (0.22, 3.3, 1.4)), stone)
    s.add(box((0, -3.36, -0.45), (4.0, 0.2, 1.4)), stone)
    # the sanctum: back wall, pillars, and the tower above
    s.add(box((0, 1.5, -2.1), (4.6, 3.0, 0.3)), rgb(116, 58, 44))
    for x in (-2.25, 2.25):
        s.add(box((x, 1.45, -0.6), (0.36, 2.8, 0.36)), stone)
        s.add(box((x, 2.9, -0.6), (0.62, 0.2, 0.62)), rgb(222, 166, 60))
    s.add(box((0, 3.15, -1.0), (5.2, 0.36, 2.0)), rgb(214, 190, 150))
    for i in range(6):
        w = 4.4 - i * 0.62
        s.add(box((0, 3.6 + i * 0.52, -1.3), (w, 0.4, 1.0)), rgb(*(226, 150, 70) if i % 2 else (240, 214, 170)))
        s.add(box((0, 3.84 + i * 0.52, -1.3), (w + 0.18, 0.09, 1.1)), rgb(176, 58, 44))
    s.add(ball((0, 6.85, -1.3), (0.24, 0.4, 0.24)), rgb(250, 196, 50))
    if wide:  # a lamp tower and a tree on each side of the sanctum
        for sign in (-1, 1):
            x = sign * 4.3
            s.add(box((x, 0.28, -1.0), (0.8, 0.3, 0.8)), stone)
            s.add(capsule((x, 0.3, -1.0), (x, 2.9, -1.0), 0.16), stone)
            for k, y in enumerate((1.1, 1.8, 2.5)):
                r = 0.55 - 0.1 * k
                s.add(lathe([(0.05, 0), (r, 0.08), (r, 0.16), (0.05, 0.17)], c=(x, y, -1.0)), rgb(222, 166, 60))
                for dx in (-r + 0.08, r - 0.08):
                    s.add(ball((x + dx, y + 0.3, -1.0), (0.07, 0.15, 0.07), detail=(8, 6)), rgb(255, 196, 40))
            x = sign * 7.4
            s.add(capsule((x, 0.1, -1.6), (x, 2.4, -1.6), 0.26), rgb(120, 76, 44))
            for dx, dy, r in ((0, 3.4, 1.25), (-0.9, 2.8, 0.85), (0.9, 2.8, 0.85)):
                s.add(ball((x + dx, dy, -1.6 + 0.07 * dx), (r, r * 0.9, r * 0.8)), rgb(74, 138, 66))
    return s


def linga(lift: float) -> Soup:
    s = Soup()
    y = lift
    black, stone = rgb(38, 38, 52), rgb(92, 88, 100)
    s.add(lathe([(1.05, 0.08), (1.05, 0.26), (0.78, 0.34), (0.78, 0.5), (1.0, 0.6), (1.0, 0.72), (0.02, 0.74)],
                c=(0, y, -0.4)), stone)
    s.add(capsule((0, y + 0.7, -0.4), (0, y + 1.4, -0.4), 0.42, sides=28), black)
    for dy in (1.12, 1.24, 1.36):  # the three lines of ash and the mark
        s.add(torus((0, y + dy, -0.4), 0.425, 0.022, m=np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], np.float32)),
              rgb(240, 236, 224))
    s.add(ball((0, y + 1.24, 0.04), (0.07, 0.1, 0.05)), rgb(210, 30, 40))
    return s


def offerings(i: int, u: float) -> Soup:
    """what has been laid in the pit by scene i, u of the way through it; each thing drops into place"""
    s = Soup()

    def drop(scene, k, n):
        if i < scene:
            return None
        if i > scene:
            return 0.0
        return 2.6 * (1 - ease((u - 0.55 * k / n) / 0.3))

    for k, colour in enumerate(GEMS):  # navaratnas
        d = drop(2, k, 9)
        if d is not None and d < 2.55:
            x = -1.44 + k * 0.36
            s.add(ball((x, -3.08 + d, -0.1), (0.15, 0.19, 0.15), detail=(6, 4)), rgb(*colour))
    metals = [(250, 196, 50), (214, 222, 232), (202, 112, 62)]  # gold, silver, copper
    for k, colour in enumerate(metals):
        d = drop(3, k, 6)
        if d is not None and d < 2.55:
            x = -1.3 + k * 0.62
            s.add(lathe([(0.05, 0), (0.26, 0.08), (0.28, 0.3), (0.12, 0.42), (0.18, 0.52), (0.02, 0.53)],
                        c=(x, -2.78 + d, -0.15)), rgb(*colour))
    rng = np.random.default_rng(11)
    for k, colour in enumerate([(232, 190, 90), (110, 160, 60), (150, 60, 44)]):  # grains
        d = drop(3, k + 3, 6)
        if d is not None and d < 2.55:
            cx = 0.55 + k * 0.46
            for _ in range(46):
                r, a = rng.uniform(0, 0.21), rng.uniform(0, 6.28)
                s.add(ball((cx + r * math.cos(a), -2.76 + (0.21 - r) * rng.uniform(0.2, 1.4) + d, -0.1 + r * math.sin(a)),
                           (0.05, 0.035, 0.035), detail=(6, 4)), rgb(*colour))
    s_y = drop(4, 0, 1)
    if s_y is not None and s_y < 2.55:  # the yantra: a copper plate with its drawing
        y = -1.5 + s_y
        s.add(box((0, y, -0.4), (2.3, 1.15, 0.08)), rgb(196, 104, 56))
        face = np.eye(3, dtype=np.float32)
        gold = rgb(255, 214, 80)
        for w, h in ((2.1, 0.98),):
            for dy in (-h / 2, h / 2):
                s.add(box((0, y + dy, -0.34), (w, 0.04, 0.03)), gold)
            for dx in (-w / 2, w / 2):
                s.add(box((dx, y, -0.34), (0.04, h, 0.03)), gold)
        s.add(torus((0, y, -0.33), 0.4, 0.025, m=face), gold)
        for sign in (1, -1):
            pts = [v3(0.36 * math.cos(a), y + sign * 0.36 * math.sin(a), -0.32)
                   for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)]
            for a, b in zip(pts, pts[1:] + pts[:1]):
                s.add(capsule(a, b, 0.022), gold)
        s.add(ball((0, y, -0.3), (0.06, 0.06, 0.04)), rgb(210, 30, 40))
    if i >= 5:  # the stone that closes it, then the binding paste
        k = 1.0 if i > 5 else ease(u / 0.3)
        s.add(box((0, -0.45 + 2.6 * (1 - k), -0.45), (3.6, 0.5, 1.2)), rgb(178, 160, 136))
        if i > 5 or u > 0.45:
            s.add(box((0, -0.12, -0.35), (2.3, 0.14, 1.1)), rgb(120, 62, 40))
    return s


def lift_at(i: int, u: float) -> float:
    if i == 0:
        return 0.0
    if i == 1:
        return 5.5 * ease(u / 0.5)
    if i < 5:
        return 5.5
    return 5.5 * (1 - ease((u - 0.4) / 0.45)) if i == 5 else 0.0


def orb_at(k: int) -> tuple[float, float]:
    a = math.radians(165 - k * 37.5)
    return 1.85 * math.cos(a), 0.9 + 1.75 * math.sin(a)


def rites(i: int, u: float) -> Soup:
    """the lamps of the installation, then the five elements of the five-letter mantra"""
    s = Soup()
    if i >= 7:
        for k, x in enumerate((-1.75, -1.35, 1.35, 1.75)):
            if i > 7 or u > 0.08 * k:
                s.add(lathe([(0.02, 0), (0.2, 0.1), (0.24, 0.2), (0.02, 0.2)], c=(x, 0.1, 0.1)), rgb(190, 110, 60))
                s.add(ball((x, 0.45, 0.1), (0.07, 0.16, 0.07), detail=(8, 6)), rgb(255, 196, 40))
    if i == 8:
        for k, (_, _, colour) in enumerate(ELEMENTS):
            if u > 0.12 + 0.13 * k:
                x, y = orb_at(k)
                s.add(ball((x, y, 0.2), (0.34, 0.34, 0.34), detail=(20, 14)), rgb(*colour))
    return s


# camera: (height looked at, distance) per scene
VIEW = [(-0.7, 15.0), (-1.2, 13.0), (-2.4, 10.5), (-2.2, 11.0), (-1.5, 11.0), (-0.5, 14.0), (0.1, 9.5), (0.5, 12.0), (0.9, 13.5), (0.0, 17.0), (0.0, 17.0)]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--stills", default="")
    ap.add_argument("--thumb", action="store_true")
    ap.add_argument("--wide", action="store_true", help="16:9, a normal YouTube video and not a Short")
    ap.add_argument("--platform", default="youtube", choices=("youtube", "meta"))
    a = ap.parse_args(argv)
    lines = json.loads((a.dir / "lines.json").read_text(encoding="utf-8"))
    x, rate = narration.read(str(a.dir / "take.wav"))
    spans = narration.scene_spans(x, rate, lines)
    # the last two lines are each platform's own ask; one of them is used
    use = [*range(len(lines) - 2), len(lines) - (2 if a.platform == "youtube" else 1)]
    lines, spans = [lines[k] for k in use], [spans[k] for k in use]
    if a.wide:
        engine.W, engine.H = 1920, 1080
    w, h = engine.W, engine.H
    voice, starts = narration.assemble(x, rate, spans, gap=0.35, lead=0.2, tail=1.4)
    total = len(voice) / rate
    ends = [*starts[1:], total]
    narration.write(str(a.dir / f"{a.platform}.wav"), voice, rate)

    groups = []  # per line: [(from, to, [(time, word)])]
    for line, (s0, s1), at in zip(lines, spans, starts, strict=True):
        words = line.split()
        weight = np.cumsum([0] + [len(w) + 1 for w in words])
        when = [at + (s1 - s0) * k / weight[-1] for k in weight[:-1]]
        groups.append([list(zip(when[j:j + 3], words[j:j + 3])) for j in range(0, len(words), 3)])

    still = temple(a.wide).arrays()
    renderer = Renderer(ss=1.6)
    look = {"top": rgb(255, 150, 70), "low": rgb(255, 226, 160), "fog": rgb(255, 205, 140), "fog_start": 30.0}

    def text(d, y, words, size, fill, width=860, x=505):
        while font(size, 800).getlength(words) > width:
            size -= 2
        d.text((x, y), words, font=font(size, 800), fill=fill, anchor="mm", stroke_width=max(5, size // 11),
               stroke_fill=INK)

    def frame(t):
        i = max(k for k, s in enumerate(starts) if s - 0.15 <= t or k == 0)
        st = max(0.0, t - starts[i])
        u = st / (ends[i] - starts[i])
        (ya, da), (yb, db) = VIEW[max(0, i - 1)], VIEW[i]
        k = ease(st / 0.9) if i else 1.0
        dist = da + (db - da) * k
        # wide: look a little lower so the pit stays above the caption
        target = v3(0, ya + (yb - ya) * k - (0.045 * dist if a.wide else 0), 0)
        # the camera moves only between scenes and then stays put: a creeping camera made the edges shiver
        eye = target + v3(0, 1.2, dist)
        vp = camera(eye, target, 40)
        moving = [linga(lift_at(i, u)), offerings(i, u), rites(i, u)]
        img = renderer.render([m.arrays() for m in moving if m.items], vp, eye, focus=(0, -0.8, 0), reach=7.5,
                              look=look, still=still)
        image = Image.fromarray(img[:, :, ::-1].copy())
        veil = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(veil)
        if a.wide:  # the title sits top left so the middle stays clear
            d.rounded_rectangle([40, 40, 640, 270], 36, fill=(30, 12, 10, 205))
            d.rounded_rectangle([360, 915, 1560, 1020], 32, fill=(20, 8, 8, 185))
        else:
            d.rounded_rectangle([60, 228, 950, 478], 40, fill=(30, 12, 10, 200))
            d.rounded_rectangle([70, 1390, 940, 1520], 36, fill=(20, 8, 8, 175))
        image = Image.alpha_composite(image.convert("RGBA"), veil)
        d = ImageDraw.Draw(image)
        if a.wide:
            text(d, 105, HEADS[i][0], 56, WHITE, 560, 340)
            text(d, 200, HEADS[i][1], 84, GOLD, 560, 340)
            middle, row, room = 960, 967, 1150
        else:
            text(d, 300, HEADS[i][0], 66, WHITE)
            text(d, 400, HEADS[i][1], 100, GOLD)
            middle, row, room = 505, 1455, 820
        group = [g for g in groups[i] if g[0][0] <= t + 0.05]
        group = group[-1] if group else groups[i][0]
        size = 58
        while font(size, 800).getlength(" ".join(w for _, w in group)) > room:
            size -= 2
        f = font(size, 800)
        left = middle - f.getlength(" ".join(w for _, w in group)) / 2
        said = [w for when, w in group if when <= t + 0.05]
        for n, (_, word) in enumerate(group):
            d.text((left, row), word, font=f, fill=GOLD if n == len(said) - 1 else WHITE, anchor="lm",
                   stroke_width=5, stroke_fill=INK)
            left += f.getlength(word + " ")
        label = {2: ("నవరత్నాలు", -3.28), 3: ("లోహాలు · నవధాన్యాలు", -2.2), 4: ("యంత్రం", -0.75),
                 5: ("అష్టబంధనం", -0.45), 6: ("అష్టబంధనం", -0.35)}.get(i)
        if label and u > 0.45:
            px, py, _ = project(vp, (0, label[1], 0.2))
            d.text((px, py), label[0], font=font(56, 800), fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=INK)
        if i == 8:
            for k, (letter, element, _) in enumerate(ELEMENTS):
                if u > 0.12 + 0.13 * k:
                    ox, oy = orb_at(k)
                    px, py, _ = project(vp, (ox, oy, 0.55))
                    d.text((px, py), letter, font=font(62, 800), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
                    d.text((px, py + 92), element, font=font(40, 800), fill=GOLD, anchor="mm", stroke_width=5, stroke_fill=INK)
        text(d, 1052 if a.wide else 1585, "సంప్రదాయం ఆగమాన్ని, గుడిని బట్టి మారవచ్చు", 30 if a.wide else 34, WHITE,
             x=middle)
        return image.convert("RGB")

    if a.thumb and a.wide:  # the question on the left, the linga on the right, no answer shown
        vp = camera(v3(-2.6, 2.0, 9), v3(-2.6, 0.9, 0), 40)
        img = renderer.render([linga(0.0).arrays()], vp, v3(-2.6, 2.0, 9), focus=(0, -0.8, 0), reach=7.5, look=look,
                              still=still)
        image = Image.fromarray(img[:, :, ::-1].copy()).convert("RGBA")
        veil = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(veil)
        d.rounded_rectangle([50, 150, 1160, 930], 50, fill=(30, 12, 10, 228))
        image = Image.alpha_composite(image, veil)
        d = ImageDraw.Draw(image)
        for y, words, size, fill in ((330, "శివలింగం కింద", 160, WHITE), (560, "ఏముంటుంది?", 200, GOLD),
                                     (790, "భూమి లోపల చూడండి", 96, WHITE)):
            text(d, y, words, size, fill, 1020, 605)
        image.convert("RGB").resize((1280, 720), Image.LANCZOS).save(a.dir / "thumb_wide.jpg", quality=92)
        return 0
    if a.thumb:  # the question big in the middle square, the linga under it, no answer shown
        vp = camera(v3(0, 2.1, 15), v3(0, 0.9, 0), 40)
        img = renderer.render([linga(0.0).arrays()], vp, v3(0, 2.1, 15), focus=(0, -0.8, 0), reach=7.5, look=look,
                              still=still)
        image = Image.fromarray(img[:, :, ::-1].copy()).convert("RGBA")
        veil = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(veil)
        d.rounded_rectangle([50, 440, 1030, 780], 48, fill=(30, 12, 10, 225))
        d.rounded_rectangle([110, 1320, 970, 1460], 36, fill=(132, 16, 30, 240), outline=GOLD, width=6)
        image = Image.alpha_composite(image, veil)
        d = ImageDraw.Draw(image)
        for y, words, size, fill in ((535, "శివలింగం కింద", 118, WHITE), (690, "ఏముంటుంది?", 170, GOLD),
                                     (1390, "భూమి లోపల చూడండి", 76, WHITE)):
            f = font(size, 800)
            while f.getlength(words) > 920:
                size -= 4
                f = font(size, 800)
            d.text((540, y), words, font=f, fill=fill, anchor="mm", stroke_width=max(6, size // 12), stroke_fill=INK)
        image.convert("RGB").save(a.dir / "thumb.jpg", quality=92)
        return 0
    if a.stills:
        tw, th = (640, 360) if a.wide else (360, 640)
        shots = [frame(float(t)).resize((tw, th)) for t in a.stills.split(",")]
        across = 2 if a.wide else len(shots)
        sheet = Image.new("RGB", (tw * across, th * -(-len(shots) // across)))
        for n, shot in enumerate(shots):
            sheet.paste(shot, (tw * (n % across), th * (n // across)))
        sheet.save(a.dir / "sheet.jpg", quality=90)
        print(" ".join(f"{s:.1f}" for s in starts), f"total {total:.1f}")
        return 0
    p = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
         "-i", str(a.dir / f"{a.platform}.wav"), "-stream_loop", "-1", "-i", str(BED), "-filter_complex",
         "[2:a]volume=0.10[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{total:.3f}", str(a.dir / ("wide.mp4" if a.wide else f"{a.platform}.mp4"))],
        stdin=subprocess.PIPE)
    for k in range(int(round(total * FPS))):
        p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{total:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
