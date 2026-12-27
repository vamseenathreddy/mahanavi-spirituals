"""పెళ్లి యోగం 2027, one Short per rasi, female voice (2026-12-27). Draws and times the film; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.rasi_pelli_film timing|stills|render|cover --rasi mesha --dir DIR [--at hook:0.8,...]

Each rasi has its words and facts in channels/stories/pelli/<rasi>.json. DIR holds voice_raw.wav.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import subprocess
import wave
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories.mangala_vadyam import vadyam
from channels.stories.muhurta_2027_film import mandapam, petal, surface, toran
from channels.stories.ramlalla import ORANGE, RED, YELLOW, dot, gold
from channels.stories.rashi_2027_film import mark_times
from mahanavi.video.rashi_business_anim import SR

GAP, LEAD, TAIL = 0.3, 0.2, 2.0
HOLD = {"time": 0.5, "dates": 1.0, "finale": 2.4}
W, H, FPS = mf.W, mf.H, mf.FPS
TAU = 2 * math.pi
ease, clamp = mf.ease, mf.clamp


def story(rasi: str) -> dict:
    return json.loads((Path(__file__).parent / "pelli" / f"{rasi}.json").read_text(encoding="utf-8"))


def timing(d: Path, st: dict) -> None:
    x, rate = narration.read(str(d / "voice_raw.wav"))
    scenes = st["scenes"]
    spans = narration.scene_spans(x, rate, [s["say"] for s in scenes])
    body = len(scenes) - 2
    for end, last in (("yt", body), ("meta", body + 1)):
        keep = [*range(body), last]
        voice, starts = narration.assemble(x, rate, [spans[i] for i in keep], gap=GAP, lead=LEAD, tail=TAIL)
        parts, at = [], 0
        for k, i in enumerate(keep[:-1]):
            cut = int((starts[k + 1] - GAP / 2) * rate)
            parts += [voice[at:cut], np.zeros(int(HOLD.get(scenes[i]["key"], 0) * rate), np.float32)]
            at = cut
        voice = np.concatenate([*parts, voice[at:]])
        extra = 0
        for k in range(1, len(starts)):
            extra += HOLD.get(scenes[keep[k - 1]]["key"], 0)
            starts[k] += extra
        total = len(voice) / rate
        ends = [s - GAP for s in starts[1:]] + [total - TAIL]
        cues = {"total": round(total, 3), "keys": [scenes[i]["key"] for i in keep], "starts": [round(s, 3) for s in starts]}
        for i, a, b in zip(keep, starts, ends, strict=True):
            s = scenes[i]
            cues[s["key"]] = [round(a + t, 2) for t in mark_times(voice[int(a * rate): int(b * rate)], rate, s["say"], s["marks"])]
            print(f"{end} {s['key']:8} {a:7.2f} {b - a:5.2f}s {[round(c - a, 1) for c in cues[s['key']]]}")
        narration.write(str(d / f"voice_{end}.wav"), voice, rate)
        (d / f"cues_{end}.json").write_text(json.dumps(cues), encoding="utf-8")
        print(end, "total", round(total, 1))


# ---------------------------------------------------------------- drawings

def glow(c, x, y, r, rgb, a=1.0):
    g = mf.cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a)
    g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g)
    c.arc(x, y, r, 0, TAU)
    c.fill()


def constellation(pts, t: float, u: float) -> mf.Sprite:
    """the rasi's stars light one by one and join"""
    s, c = surface(820, 640)
    glow(c, 410, 320, 380, (0.45, 0.20, 0.75), 0.55)
    for k in range(1, len(pts)):
        p = ease((u - 0.3 - 0.45 * k) / 0.5)
        if p > 0:
            (x0, y0), (x1, y1) = pts[k - 1], pts[k]
            c.move_to(x0, y0)
            c.line_to(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p)
            c.set_source_rgba(1, 0.85, 0.45, 0.9)
            c.set_line_width(7)
            c.stroke()
    for k, (x, y) in enumerate(pts):
        on = ease((u - 0.2 - 0.45 * k) / 0.35)
        if on > 0:
            r = (24 if k == 1 else 18) * on * (1 + 0.14 * math.sin(t * 6 + k * 2))
            glow(c, x, y, r * 4.2, (1.0, 0.82, 0.4), 0.9)
            dot(c, x, y, r, (1.0, 0.97, 0.85))
    for x, rgb in ((350, (1.0, 0.80, 0.28)), (470, (1.0, 0.92, 0.6))):  # the two rings
        c.arc(x, 500, 82, 0, TAU)
        c.set_source_rgb(*rgb)
        c.set_line_width(20)
        c.stroke()
    dot(c, 350, 418, 20, (0.85, 0.95, 1.0))
    return mf.Sprite.of(s)


def wheel(t: float, u: float, house: int) -> mf.Sprite:
    """12 houses counted from the rasi; Guru travels into its house"""
    s, c = surface(820, 640)
    cx, cy, R = 410, 320, 300
    arrived = ease((u - 0.3) / 2.0)
    for k in range(12):
        a0 = -TAU / 4 + (k - 0.5) * TAU / 12
        c.move_to(cx, cy)
        c.arc(cx, cy, R, a0, a0 + TAU / 12)
        c.close_path()
        if k == house - 1:
            c.set_source_rgba(1.0, 0.72, 0.15, 0.35 + 0.6 * arrived)
        elif k == 0:
            c.set_source_rgba(0.75, 0.10, 0.20, 0.9)
        else:
            c.set_source_rgba(0.16, 0.05, 0.28, 0.9)
        c.fill_preserve()
        c.set_source_rgba(1, 0.82, 0.4, 0.9)
        c.set_line_width(3)
        c.stroke()
    c.arc(cx, cy, 100, 0, TAU)
    c.set_source(gold(cx - 100, cy - 100, cx + 100, cy + 100))
    c.fill()
    a = -TAU / 4 + (-1 + house * arrived) * TAU / 12
    x, y = cx + 190 * math.cos(a), cy + 190 * math.sin(a)
    glow(c, x, y, 130 + 14 * math.sin(t * 5), (1.0, 0.85, 0.35), 0.9)
    dot(c, x, y, 52, (1.0, 0.76, 0.18))
    return mf.Sprite.of(s)


def lamp(t: float) -> mf.Sprite:
    """a big deepam in a ring of flowers"""
    s, c = surface(820, 640)
    glow(c, 410, 280, 390, (1.0, 0.65, 0.15), 0.8)
    for k in range(28):
        a = k * TAU / 28 + t * 0.25
        dot(c, 410 + 300 * math.cos(a), 320 + 260 * math.sin(a), 22, ORANGE if k % 2 else YELLOW)
    sway = 10 * math.sin(t * 6)
    for size, rgb in ((1.0, (1.0, 0.45, 0.05)), (0.66, (1.0, 0.8, 0.2)), (0.34, (1.0, 0.98, 0.86))):
        top = 370 - 260 * size * (1 + 0.05 * math.sin(t * 9))
        c.move_to(410, 375)
        c.curve_to(410 - 110 * size, 350, 410 - 80 * size, 370 - 140 * size, 410 + sway * size, top)
        c.curve_to(410 + 80 * size, 370 - 140 * size, 410 + 110 * size, 350, 410, 375)
        c.set_source_rgb(*rgb)
        c.fill()
    c.move_to(220, 385)
    c.curve_to(270, 540, 550, 540, 600, 385)
    c.curve_to(490, 420, 330, 420, 220, 385)
    c.set_source(gold(220, 385, 600, 520))
    c.fill()
    for k in range(-4, 5):
        dot(c, 410 + k * 30, 455, 8, RED)
    return mf.Sprite.of(s)


def heart(c, x, y, k):
    c.new_path()
    c.move_to(x, y + 92 * k)
    c.curve_to(x - 62 * k, y + 48 * k, x - 140 * k, y - 8 * k, x - 130 * k, y - 70 * k)
    c.curve_to(x - 120 * k, y - 138 * k, x - 36 * k, y - 148 * k, x, y - 80 * k)
    c.curve_to(x + 36 * k, y - 148 * k, x + 120 * k, y - 138 * k, x + 130 * k, y - 70 * k)
    c.curve_to(x + 140 * k, y - 8 * k, x + 62 * k, y + 48 * k, x, y + 92 * k)
    c.close_path()


def glass_heart(c, x, y, k, t):
    """a glass heart: see-through ruby, a lit core, bright reflections, a moving shine and sparkles"""
    heart(c, x, y, k)
    g = mf.cairo.LinearGradient(x, y - 135 * k, x, y + 92 * k)
    g.add_color_stop_rgba(0, 1.0, 0.55, 0.72, 0.88)
    g.add_color_stop_rgba(0.45, 0.92, 0.07, 0.30, 0.82)
    g.add_color_stop_rgba(1, 0.48, 0.0, 0.22, 0.93)
    c.set_source(g)
    c.fill()
    c.save()
    heart(c, x, y, k)
    c.clip()
    glow(c, x, y + 26 * k, 105 * k, (1.0, 0.62, 0.45), 0.85)  # light caught inside
    heart(c, x, y - 4 * k, k * 0.82)
    c.set_source_rgba(1, 0.82, 0.90, 0.28)
    c.set_line_width(9 * k)
    c.stroke()
    for cx, w, h, a in ((-64, 46, 30, 0.95), (66, 36, 22, 0.55)):  # reflections on the two lobes
        c.save()
        c.translate(x + cx * k, y - 82 * k)
        c.rotate(-0.55 if cx < 0 else 0.55)
        c.scale(w * k, h * k)
        g = mf.cairo.LinearGradient(0, -1, 0, 1)
        g.add_color_stop_rgba(0, 1, 1, 1, a)
        g.add_color_stop_rgba(1, 1, 1, 1, 0.04)
        c.arc(0, 0, 1, 0, TAU)
        c.set_source(g)
        c.fill()
        c.restore()
    dot(c, x - 96 * k, y - 42 * k, 7 * k, (1, 1, 1))
    c.move_to(x + 112 * k, y - 52 * k)
    c.curve_to(x + 108 * k, y - 4 * k, x + 54 * k, y + 36 * k, x + 12 * k, y + 68 * k)
    c.set_source_rgba(1, 0.86, 0.92, 0.7)
    c.set_line_width(7 * k)
    c.stroke()
    sx = x - 260 * k + 520 * k * ((t * 0.55) % 1.0)  # the shine that travels across
    g = mf.cairo.LinearGradient(sx - 40 * k, y - 40 * k, sx + 40 * k, y + 0 * k)
    g.add_color_stop_rgba(0, 1, 1, 1, 0)
    g.add_color_stop_rgba(0.5, 1, 1, 1, 0.42)
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g)
    c.paint()
    c.restore()
    heart(c, x, y, k)
    g = mf.cairo.LinearGradient(x - 130 * k, y - 130 * k, x + 130 * k, y + 90 * k)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.95)
    g.add_color_stop_rgba(0.5, 1, 0.70, 0.82, 0.75)
    g.add_color_stop_rgba(1, 1.0, 0.86, 0.42, 0.95)
    c.set_source(g)
    c.set_line_width(4.5 * k)
    c.stroke()
    for i, (dx, dy, r) in enumerate(((-168, -112, 30), (158, -130, 22), (176, 18, 26), (-152, 40, 18), (8, -152, 20))):
        v = r * k * max(0.0, math.sin(t * 3.2 + i * 1.9))
        if v > 3:
            px, py = x + dx * k, y + dy * k
            c.move_to(px, py - v)
            for qx, qy in ((v, 0), (0, v), (-v, 0), (0, -v)):
                c.curve_to(px, py, px, py, px + qx, py + qy)
            c.set_source_rgb(1, 0.97, 0.90)
            c.fill()


def union(t: float, u: float) -> mf.Sprite:
    """two lights come from either side on golden threads, meet, and the sky bursts"""
    s, c = surface(1000, 700)
    p = ease(u / 3.0)
    for side, rgb in ((-1, (1.0, 0.45, 0.6)), (1, (0.45, 0.8, 1.0))):
        path = []
        for k in range(41):
            q = p * k / 40
            path.append((500 + side * 440 * (1 - q), 380 + side * 170 * math.sin(math.pi * q) * (1 - q * 0.4)))
        c.move_to(*path[0])
        for x, y in path[1:]:
            c.line_to(x, y)
        c.set_source_rgba(1, 0.82, 0.35, 0.9)
        c.set_line_width(7)
        c.stroke()
        x, y = path[-1]
        glow(c, x, y, 90, rgb, 0.95)
        dot(c, x, y, 22, (1, 0.98, 0.92))
    m = ease((u - 2.8) / 0.7)
    if m > 0:
        glow(c, 500, 370, 340 * m, (1.0, 0.42, 0.55), 0.8)
        glass_heart(c, 500, 385, 1.62 * m * (1 + 0.04 * math.sin(t * 6)), t)
    rnd = random.Random(12)
    for b in range(6):  # fireworks
        bx, by = rnd.randrange(130, 870), rnd.randrange(90, 560)
        rgb = rnd.choice(((1, 0.85, 0.3), (1, 0.45, 0.6), (0.55, 0.85, 1), (0.6, 1, 0.55)))
        v = (u - 3.0 - b * 0.35) % 2.2
        if u > 3.0 + b * 0.35 and v < 1.2:
            r = 150 * ease(v / 1.2)
            for k in range(18):
                a = k * TAU / 18
                dot(c, bx + r * math.cos(a), by + r * math.sin(a) + 40 * v * v, 8 * (1 - v / 1.3), rgb)
    return mf.Sprite.of(s)


class Film:
    def __init__(self, cues: dict, st: dict):
        self.c, self.st = cues, st
        r = self.r = st["rasi"]
        sc = {s["key"]: s for s in st["scenes"]}
        self.keys, self.starts, self.total = cues["keys"], cues["starts"], cues["total"]
        self.edges = [0.0, *[s - GAP / 2 for s in self.starts[1:]], self.total]
        self.bg = lf.sky((12, 4, 40), (48, 10, 70), (120, 36, 80), (40, 10, 48), (60, 20, 56), 300, True)
        self.subs = {k: [[mf.words(t, 54, lf.WHITE, 830, edge=(30, 6, 30)) for t in lf.wrap(line, 54, 830)]
                         for line in lf.sentences(sc[k]["say"], sc[k]["marks"])] for k in self.keys}
        self.plate = mf.panel(866, 176, (0.07, 0.01, 0.08, 0.85), 34, 3)
        self.toran = toran()
        self.mandap = mandapam()
        self.petals = [petal(rgb) for rgb in (ORANGE, YELLOW, RED, (1.0, 0.55, 0.65))]
        self.diyas = [mf.diya(k) for k in range(8)]
        self.series = mf.words(f"{r['name']} · పెళ్లి యోగం 2027", 56, mf.CREAM, 860)
        self.name = mf.words(r["name"], 170, mf.GOLD, 900)
        self.sub = mf.words("పెళ్లి యోగం 2027", 96, mf.CREAM, 880)
        self.nums = [mf.words(str(k + 1), 46, mf.GOLD if k + 1 == r["house"] else mf.CREAM, 90) for k in range(12)]
        self.guru = mf.plain("గురు", 44, (70, 20, 0), 96)
        self.sign = mf.plain(r["name"].split()[0], 46, (70, 8, 30), 170)
        self.red = mf.panel(866, 140, (0.66, 0.02, 0.10, 0.96), 40, 5)
        self.ques = mf.words("పెళ్లి బాజాలు మోగేనా?", 84, mf.CREAM, 830)
        self.head = {k: mf.words(v, 92, mf.GOLD, 880) for k, v in (
            ("guru", "గురు బలం!"), ("time", "శుభ సమయం ఎప్పుడు?"), ("dates", "గురుబల ముహూర్తాలు"), ("care", "ఒక జాగ్రత్త"), ("remedy", "శుక్రవారం దీపం"))}
        self.label = {"guru": mf.words(r["guru_line"], 60, mf.CREAM, 830), "care": mf.words("తొందర వద్దు, నిదానం ముద్దు", 60, mf.CREAM, 830),
                      "remedy": mf.words("ఓం ఉమామహేశ్వరాభ్యాం నమః", 56, mf.CREAM, 840)}
        fills = {"plain": (0.13, 0.05, 0.22, 0.94), "stop": (0.50, 0.03, 0.08, 0.96), "gold": (0.98, 0.72, 0.16, 1.0)}
        self.rows = []
        for when, what, kind in r["timeline"]:
            dark = kind == "gold"
            a = mf.plain(when, 56, (70, 8, 30), 800) if dark else mf.words(when, 56, mf.GOLD, 800)
            b = mf.plain(what, 76, (70, 8, 30), 820) if dark else mf.words(what, 66, mf.CREAM, 820)
            self.rows.append((mf.panel(880, 224, fills[kind], 40, 6 if dark else 4), a, b, kind))
        self.leaf = mf.panel(392, 430, (0.99, 0.95, 0.86, 1.0), 44, 8)
        self.band = mf.panel(392, 118, (0.70, 0.03, 0.08, 1.0), 36, 0)
        self.month = mf.words(r["month"], 66, mf.CREAM, 340)
        self.days = [mf.plain(x, 220, (150, 12, 30), 360) for x in r["dates"]]
        self.confirm = mf.words("జాతకం చూసి పురోహితుడు ఖరారు చేయాలి", 46, mf.CREAM, 840)
        self.hearts = union(0.0, 9.0)
        self.bless1 = mf.words("శీఘ్రమేవ", 130, mf.GOLD, 900)
        self.bless2 = mf.words("కళ్యాణ ప్రాప్తిరస్తు!", 100, mf.GOLD, 900)
        self.brave = mf.words("ధైర్యంగా ఉండండి!", 100, mf.CREAM, 900)
        self.next = mf.words(f"తదుపరి: {r['next']}", 110, mf.GOLD, 920)
        self.forwhat = mf.words("తదుపరి రాశి కోసం", 66, mf.CREAM, 830)
        self.soon = mf.words("త్వరలో వస్తుంది!", 66, mf.CREAM, 830)
        self.button = mf.subscribe_button()
        self.press = mf.plain("సబ్‌స్క్రైబ్ చేయండి", 52, (255, 255, 255), 500)
        self.follow = mf.words("తదుపరి రాశి కోసం ఫాలో అవ్వండి", 50, mf.CREAM, 790)
        self.fplate = mf.panel(840, 100, (0.30, 0.02, 0.20, 0.95), 40, 3)

    def draw(self, t: float) -> mf.Frame:
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        out = 1.0 if n == len(self.keys) - 1 else clamp((end - t) / 0.18)
        u, m = t - begin, self.c[key]
        f = mf.Frame(self.bg)
        f.put(self.toran, 540 + 6 * math.sin(t * 1.3), 150 + 3 * math.sin(t * 2.1))
        for k in range(7):
            f.put(self.diyas[(int(t * 10) + k) % 8], k * 175 + 15, 1690 + (k % 2) * 60, 0.6)
        breathe = 1 + 0.016 * math.sin(t * 2.6)

        def pop(at):
            s, a = mf.pop(t, at, 0.6)
            return s, a * out

        if key == "hook":
            f.put(self.name, 540, 410, 1.0, out)
            f.put(self.sub, 540, 580, 1.0, out)
            f.put(constellation(self.r["stars"], t, u + 0.5), 540, 830, breathe, out)
            f.put(self.red, 500, 1190, *pop(m[1]))
            f.put(self.ques, 500, 1190, *pop(m[1]))
        else:
            if not key.startswith("end"):
                f.put(self.series, 540, 325, 1.0, out)
            if key in self.head:
                f.put(self.head[key], 540, 435, *pop(begin + 0.02))
            if key == "guru":
                h = self.r["house"]
                f.put(wheel(t, u, h), 540, 825, 1.0, out)
                cy = 825  # the wheel's centre: the picture is 820x640 with the centre at 410,320
                for k in range(12):
                    a = -TAU / 4 + k * TAU / 12
                    f.put(self.nums[k], 540 + 268 * math.cos(a), cy + 268 * math.sin(a), 1.0, out)
                f.put(self.sign, 540, cy, 1.0, out)
                a = -TAU / 4 + (-1 + h * ease((u - 0.3) / 2.0)) * TAU / 12
                f.put(self.guru, 540 + 190 * math.cos(a), cy + 190 * math.sin(a), *pop(begin + 0.3))
            elif key == "time":
                y = 640
                for i, (panel, a, b, kind) in enumerate(self.rows):
                    at = m[i] if i < len(m) - 1 or kind != "gold" else m[1]
                    at = [begin + 0.2, m[0], m[1]][i]
                    s, al = pop(at)
                    if kind == "gold" and t > at + 0.6:
                        s *= 1 + 0.025 * math.sin((t - at) * 6)
                    cy = y + i * 244
                    f.put(panel, 505, cy, s, al)
                    f.put(a, 505, cy - 50, s, al)
                    f.put(b, 505, cy + 48, s, al)
            elif key == "dates":
                for i, x in enumerate((295, 715)):
                    s, a = pop(begin + 0.25 + i * 0.5)
                    f.put(self.leaf, x, 790, s, a)
                    f.put(self.band, x, 634, s, a)
                    f.put(self.month, x, 634, s, a)
                    f.put(self.days[i], x, 850, s, a)
                f.put(self.confirm, 500, 1140, *pop(begin + 1.4))
            elif key == "care":
                f.put(constellation(self.r["stars"], t, 9.0), 540, 800, breathe, out)
            elif key == "remedy":
                f.put(lamp(t), 540, 815, breathe, out)
            elif key == "finale":
                f.put(self.brave, 540, 440, *pop(m[0]))
                f.put(union(t, u), 540, 800, 1.0, out)
                s, a = pop(m[2])
                f.put(self.bless1, 540, 1035, s, a)
                f.put(self.bless2, 540, 1185, s, a)
            elif key.startswith("end"):
                f.put(self.next, 540, 420, *pop(begin + 0.05))
                f.put(self.mandap, 540, 815, breathe, out)
                f.put(self.soon, 500, 1312, *pop(m[1]))
                if key == "end_yt":
                    f.put(self.forwhat, 500, 1112, *pop(begin + 0.4))
                s, a = pop(begin + 0.4)
                if key == "end_yt":
                    f.put(self.button, 500, 1210, s * (1 + 0.04 * math.sin(t * 7)), a)
                    f.put(self.press, 500, 1210, s * (1 + 0.04 * math.sin(t * 7)), a)
                else:
                    f.put(self.fplate, 500, 1210, s, a)
                    f.put(self.follow, 500, 1210, s, a)
            if key in self.label:
                f.put(self.label[key], 500, 1185, *pop(begin + 0.8))
        for k in range(22):
            x = (30 + (k * 53) % 90) if k % 2 else (W - 30 - (k * 41) % 90)
            y = (k * 173 + t * (130 + 17 * (k % 5))) % 1900 - 40
            f.put(self.petals[k % 4], x + 18 * math.sin(t * 2 + k), y, 0.8 + 0.1 * (k % 4), 0.9)
        now = sum(1 for at in m if t >= at - 0.12) - 1
        if now >= 0 and not key.startswith("end"):
            lines = self.subs[key][now]
            a = ease((t - m[now] + 0.12) / 0.2) * out
            f.put(self.plate, 500, 1374, 1.0, out)
            for k, line in enumerate(lines):
                f.put(line, 500, 1374 + (k - (len(lines) - 1) / 2) * 70, 1.0, a)
        return f


def load(d: Path, end: str, st: dict) -> tuple[Film, dict]:
    cues = json.loads((d / f"cues_{end}.json").read_text(encoding="utf-8"))
    return Film(cues, st), cues


def render(d: Path, st: dict) -> None:
    work = d / "work"
    work.mkdir(exist_ok=True)
    body, cut = work / "body.mp4", 0
    for end, name in (("meta", "meta.mp4"), ("yt", "youtube.mp4")):
        film, cues = load(d, end, st)
        if not cut:
            cut = round(film.edges[-2] * FPS)
            lf.encode(film, 0, cut, body)
        tail = work / f"tail_{end}.mp4"
        lf.encode(film, cut, round(film.total * FPS), tail)
        (work / "list.txt").write_text(f"file '{body.resolve()}'\nfile '{tail.resolve()}'\n", encoding="utf-8")
        silent = work / f"video_{end}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-c", "copy", str(silent)], check=True)
        mix = work / f"mix_{end}.wav"
        keys = cues["keys"]
        bells = {"total": film.total, "remedy": [0, 0, cues[keys[5]][1]], "close": [0, cues["finale"][2]]}
        loud = mf.soundtrack(d / f"voice_{end}.wav", bells, mix, work)
        loud = add_vadyam(mix, work / "voice_hi.wav", cues["starts"][keys.index("finale")] + 2.6, film.total)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(d / name)], check=True)
        print(name, round(film.total, 1), "s", f"{loud:.1f} LUFS")


def add_vadyam(mix: Path, voice: Path, at: float, total: float) -> float:
    """mangala vadyam from the moment the heart forms; it stays under the voice and rises when the voice stops"""
    with wave.open(str(mix)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768
    with wave.open(str(voice)) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    i = int(at * SR)
    m = vadyam(len(x) / SR - i / SR)[: len(x) - i]
    v = np.pad(v[: len(x)], (0, max(0, len(x) - len(v))))
    k = int(0.3 * SR)
    talking = _smooth(np.abs(v), k)
    gain = 0.30 - 0.21 * np.clip(talking / 0.04, 0, 1)
    x[i:i + len(m)] += (m * gain[i:i + len(m)])[:, None]
    x = np.where(np.abs(x) > 0.7, np.sign(x) * (0.7 + 0.19 * np.tanh((np.abs(x) - 0.7) / 0.19)), x)
    with wave.open(str(mix), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
    report = subprocess.run(["ffmpeg", "-nostats", "-i", str(mix), "-af", "ebur128", "-f", "null", "-"],
                            capture_output=True, text=True, check=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", report)[-1])


def _smooth(a: np.ndarray, k: int) -> np.ndarray:
    total = np.cumsum(np.concatenate([[0.0], np.pad(a, (k // 2, k - k // 2 - 1))]))
    return ((total[k:] - total[:-k]) / k).astype(np.float32)


def cover(d: Path, st: dict) -> None:
    """everything inside the middle square (y 420..1500)"""
    film, _ = load(d, "meta", st)
    f = mf.Frame(film.bg)
    f.put(film.toran, 540, 150)
    f.put(mf.words(st["rasi"]["name"], 180, mf.GOLD, 960), 540, 540)
    f.put(mf.words("పెళ్లి యోగం 2027", 112, mf.CREAM, 940), 540, 730)
    f.put(constellation(st["rasi"]["stars"], 1.0, 9.0), 540, 1005, 0.92)
    f.put(mf.panel(920, 170, (0.70, 0.02, 0.10, 0.98), 48, 6), 540, 1380)
    f.put(mf.words("బాజాలు ఎప్పుడు?", 110, mf.CREAM, 860), 540, 1380)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("timing", "stills", "render", "cover"))
    ap.add_argument("--rasi", default="mesha")
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--at", default="hook:0.9")
    a = ap.parse_args()
    st = story(a.rasi)
    if a.what == "timing":
        timing(a.dir, st)
    elif a.what == "render":
        render(a.dir, st)
    elif a.what == "cover":
        cover(a.dir, st)
    else:
        shots = []
        for x in a.at.split(","):
            key, _, share = x.partition(":")
            film, _ = load(a.dir, "yt" if key == "end_yt" else "meta", st)
            n = film.keys.index(key)
            f = film.draw(film.edges[n] + float(share or 0.8) * (film.edges[n + 1] - film.edges[n]))
            for line in mf.unsafe(f.boxes):
                print(x, line)
            shots.append(Image.fromarray(f.img).resize((360, 640), Image.LANCZOS))
        sheet = Image.new("RGB", (360 * 4, 640 * ((len(shots) + 3) // 4)))
        for k, s in enumerate(shots):
            sheet.paste(s, (360 * (k % 4), 640 * (k // 4)))
        sheet.save(a.dir / "sheet.jpg", quality=90)


if __name__ == "__main__":
    main()
