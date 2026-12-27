"""2027 wedding and house-warming muhurtas, female voice (2026-12-27). Draws and times the film; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.muhurta_2027_film timing|stills|render|cover --dir DIR [--at m1:0.8,...]

Dates are the start dates listed by prokerala.com (marriage-muhurat-2027, griha-pravesh-muhurat-2027), less the
ones that fall in months Telugu families avoid: Pushya (8 Jan-6 Feb, from 28 Dec), Ashadha (5 Jul-2 Aug) and, for
house-warming, Bhadrapada (1-30 Sep).
DIR holds voice_raw.wav. "render" writes muhurta_youtube.mp4 and muhurta_meta.mp4.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories.ramlalla import RED, WHITE, YELLOW, ORANGE, beads, dot, garland, gold
from channels.stories.rashi_2027_film import mark_times
from mahanavi.video.rashi_business_anim import SR

STORY = json.loads((Path(__file__).parent / "muhurta_2027.json").read_text(encoding="utf-8"))
SC = {s["key"]: s for s in STORY["scenes"]}
GAP, LEAD, TAIL = 0.35, 0.2, 1.3
HOLD = {"star": 0.5, "sleep": 0.5, "wed": 3.6, "home": 4.2}  # extra seconds to read a table
W, H, FPS = mf.W, mf.H, mf.FPS
TAU = 2 * math.pi
ease, clamp = mf.ease, mf.clamp

WEDDING = [("ఫిబ్రవరి", "11 22 25"), ("మార్చి", "2 4 10 14"), ("ఏప్రిల్", "18 22 23 25 28"), ("మే", "3 7 9 16 23 24 30 31"),
           ("జూన్", "10 13 16 21"), ("నవంబర్", "22 24 29"), ("డిసెంబర్", "2 8 9")]
HOUSE = [("ఫిబ్రవరి", "11 15"), ("మార్చి", "10 15 22"), ("ఏప్రిల్", "20"), ("మే", "7 17 20"), ("జూన్", "14 16"), ("ఆగస్టు", "6 11"),
         ("అక్టోబర్", "1 4 14"), ("నవంబర్", "1 4 10"), ("డిసెంబర్", "2 8 13")]


def timing(d: Path) -> None:
    x, rate = narration.read(str(d / "voice_raw.wav"))
    scenes = STORY["scenes"]
    spans = narration.scene_spans(x, rate, [s["say"] for s in scenes])
    for end, last in (("yt", 7), ("meta", 8)):
        keep = [*range(7), last]
        voice, starts = narration.assemble(x, rate, [spans[i] for i in keep], gap=GAP, lead=LEAD, tail=TAIL)
        extra, parts, last_at = 0, [], 0
        for k, i in enumerate(keep[:-1]):
            cut = int((starts[k + 1] - GAP / 2) * rate)
            hold = int(HOLD.get(scenes[i]["key"], 0) * rate)
            parts += [voice[last_at:cut], np.zeros(hold, np.float32)]
            last_at = cut
        voice = np.concatenate([*parts, voice[last_at:]])
        for k in range(1, len(starts)):
            extra += HOLD.get(scenes[keep[k - 1]]["key"], 0)
            starts[k] += extra
        total = len(voice) / rate
        ends = [s - GAP for s in starts[1:]] + [total - TAIL]
        cues = {"total": round(total, 3), "keys": [scenes[i]["key"] for i in keep], "starts": [round(s, 3) for s in starts]}
        for i, a, b in zip(keep, starts, ends, strict=True):
            s = scenes[i]
            piece = voice[int(a * rate): int(b * rate)]
            cues[s["key"]] = [round(a + t, 2) for t in mark_times(piece, rate, s["say"], s["marks"])]
            print(f"{end} {s['key']:8} {a:7.2f} {b - a:5.2f}s {[round(c - a, 1) for c in cues[s['key']]]}")
        narration.write(str(d / f"voice_{end}.wav"), voice, rate)
        (d / f"cues_{end}.json").write_text(json.dumps(cues), encoding="utf-8")
        print(end, "total", round(total, 1))


# ---------------------------------------------------------------- drawings

def surface(w: int, h: int):
    s, c = mf.canvas(w, h)
    c.set_line_cap(mf.cairo.LINE_CAP_ROUND)
    c.set_line_join(mf.cairo.LINE_JOIN_ROUND)
    return s, c


def kalasham(c, x, y, k=1.0):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    for a in (-1.1, -0.55, 0.0, 0.55, 1.1):  # mango leaves
        c.save()
        c.rotate(a)
        c.move_to(0, -18)
        c.curve_to(-17, -48, -8, -70, 0, -80)
        c.curve_to(8, -70, 17, -48, 0, -18)
        c.set_source_rgb(0.10, 0.48, 0.14)
        c.fill()
        c.restore()
    dot(c, 0, -52, 19, (0.55, 0.26, 0.06))  # coconut
    c.move_to(-22, -22)
    c.line_to(22, -22)
    c.curve_to(56, 8, 40, 46, 0, 46)
    c.curve_to(-40, 46, -56, 8, -22, -22)
    c.set_source(gold(-45, -22, 45, 46))
    c.fill()
    for i in range(-3, 4):
        dot(c, i * 12, 8, 4.5, RED)
    c.restore()


def toran() -> mf.Sprite:
    """mango leaves and marigolds across the top of the screen"""
    s, c = surface(1160, 190)
    for k in range(25):
        x = 10 + k * 47
        c.move_to(x, 30)
        c.curve_to(x - 32, 70, x - 10, 130, x, 160 - 34 * (k % 2))
        c.curve_to(x + 10, 130, x + 32, 70, x, 30)
        c.set_source_rgb(0.07, 0.42 + 0.10 * (k % 2), 0.12)
        c.fill()
    for k in range(73):
        dot(c, 8 + k * 16, 30 + 9 * math.sin(k * 0.8), 15, ORANGE if k % 2 else YELLOW)
    return mf.Sprite.of(s)


def mandapam() -> mf.Sprite:
    rnd = random.Random(4)
    s, c = surface(820, 560)
    g = mf.cairo.RadialGradient(410, 320, 20, 410, 320, 380)
    g.add_color_stop_rgba(0, 1.0, 0.75, 0.25, 0.75)
    g.add_color_stop_rgba(1, 1.0, 0.55, 0.1, 0)
    c.set_source(g)
    c.paint()
    for x in (130, 690):
        c.rectangle(x - 24, 170, 48, 330)
        c.set_source(gold(x - 24, 0, x + 24, 0))
        c.fill()
        for y in (190, 330, 470):
            c.rectangle(x - 36, y, 72, 16)
            c.set_source_rgb(0.72, 0.06, 0.10)
            c.fill()
        kalasham(c, x, 505 - 4, 0.9)
    c.move_to(70, 178)
    c.curve_to(200, 150, 290, 40, 410, 62)
    c.curve_to(530, 40, 620, 150, 750, 178)
    c.close_path()
    c.set_source(gold(70, 40, 750, 180))
    c.fill()
    c.rectangle(80, 170, 660, 30)
    c.set_source_rgb(0.72, 0.06, 0.10)
    c.fill()
    for k in range(22):
        dot(c, 96 + k * 30, 185, 7, (1.0, 0.85, 0.35))
    kalasham(c, 410, 52, 0.62)
    for a, b in ((150, 410), (410, 670)):
        garland(c, ((a, 205), (a + 60, 330), (b - 60, 330), (b, 205)), 22, [ORANGE, WHITE, RED, WHITE, ORANGE], rnd, 420)
    for x, rgb in ((365, (1.0, 0.82, 0.3)), (455, (1.0, 0.92, 0.6))):  # two wedding rings
        c.arc(x, 390, 66, 0, TAU)
        c.set_source_rgb(*rgb)
        c.set_line_width(17)
        c.stroke()
    dot(c, 365, 322, 16, (0.9, 0.95, 1.0))
    c.rectangle(90, 500, 640, 34)
    c.set_source(gold(90, 500, 730, 534))
    c.fill()
    for k in range(32):
        dot(c, 104 + k * 20, 517, 6, RED)
    return mf.Sprite.of(s)


def house() -> mf.Sprite:
    rnd = random.Random(9)
    s, c = surface(820, 560)
    g = mf.cairo.RadialGradient(410, 320, 20, 410, 320, 380)
    g.add_color_stop_rgba(0, 1.0, 0.75, 0.25, 0.75)
    g.add_color_stop_rgba(1, 1.0, 0.55, 0.1, 0)
    c.set_source(g)
    c.paint()
    c.rectangle(170, 230, 480, 280)
    c.set_source_rgb(0.97, 0.88, 0.66)
    c.fill()
    c.move_to(110, 244)
    c.line_to(410, 60)
    c.line_to(710, 244)
    c.close_path()
    c.set_source_rgb(0.76, 0.20, 0.10)
    c.fill()
    for y in (120, 160, 200):
        half = (y - 60) * 300 / 184 - 8
        c.move_to(410 - half, y)
        c.line_to(410 + half, y)
    c.set_source_rgb(0.55, 0.10, 0.07)
    c.set_line_width(6)
    c.stroke()
    c.rectangle(336, 300, 148, 210)
    c.set_source_rgb(0.42, 0.18, 0.06)
    c.fill()
    c.rectangle(352, 316, 116, 194)
    c.set_source_rgb(1.0, 0.80, 0.34)  # the lit doorway
    c.fill()
    for x in (240, 580):
        c.rectangle(x - 46, 330, 92, 86)
        c.set_source_rgb(1.0, 0.76, 0.28)
        c.fill_preserve()
        c.set_source_rgb(0.42, 0.18, 0.06)
        c.set_line_width(10)
        c.stroke()
        c.move_to(x, 330)
        c.line_to(x, 416)
        c.stroke()
    garland(c, ((318, 296), (370, 344), (450, 344), (502, 296)), 16, [ORANGE, YELLOW, ORANGE], rnd, 260)
    kalasham(c, 292, 466, 0.85)
    kalasham(c, 528, 466, 0.85)
    for k in range(-2, 3):
        dot(c, 410 + k * 30, 540, 9 - abs(k), (1.0, 0.95, 0.9))
    c.rectangle(140, 505, 540, 20)
    c.set_source(gold(140, 505, 680, 525))
    c.fill()
    return mf.Sprite.of(s)


def petal(rgb) -> mf.Sprite:
    s, c = surface(36, 36)
    c.move_to(18, 3)
    c.curve_to(34, 12, 30, 30, 18, 33)
    c.curve_to(6, 30, 2, 12, 18, 3)
    c.set_source_rgba(*rgb, 0.92)
    c.fill()
    return mf.Sprite.of(s)


def row_cards(rows):
    """one slim card per month: its name on the left, its dates on the right"""
    out = []
    for month, days in rows:
        days = days.split()
        line = ("  " if len(days) > 4 else "   ").join(days)
        big = len(rows) <= 7
        h = 96 if big else 78
        panel = mf.panel(866, h, (0.09, 0.01, 0.05, 0.90), 26, 3)
        bits = [(mf.words(month, 54 if big else 48, mf.GOLD, 240), -298, 0), (mf.words(line, 68 if big else 60, mf.CREAM, 590), 122, 0)]
        out.append((h, panel, bits))
    return out


def stars(t: float, u: float) -> mf.Sprite:
    """27 stars in a ring; the 11 wedding stars light up one by one"""
    s, c = surface(820, 640)
    good = {3, 4, 9, 11, 12, 14, 16, 18, 20, 25, 26}  # Rohini ... Revati, counted from Ashwini = 0
    lit = 0
    for k in range(27):
        a = k * TAU / 27 - TAU / 4
        x, y = 410 + 290 * math.cos(a), 320 + 290 * math.sin(a)
        if k in good:
            on = ease((u - 0.4 - lit * 0.22) / 0.3)
            lit += 1
            g = mf.cairo.RadialGradient(x, y, 0, x, y, 46)
            g.add_color_stop_rgba(0, 1, 0.9, 0.45, on)
            g.add_color_stop_rgba(1, 1, 0.75, 0.2, 0)
            c.set_source(g)
            c.arc(x, y, 46, 0, TAU)
            c.fill()
            dot(c, x, y, 12 + 8 * on + 1.5 * on * math.sin(t * 5 + k), (1.0, 0.85, 0.35) if on > 0.3 else (0.45, 0.30, 0.42))
        else:
            dot(c, x, y, 10, (0.45, 0.30, 0.42))
    return mf.Sprite.of(s)


def planets(t: float, u: float) -> mf.Sprite:
    """Guru and Shukra drift towards the sun and fade: moudhyami"""
    s, c = surface(820, 640)
    g = mf.cairo.RadialGradient(410, 300, 30, 410, 300, 280)
    g.add_color_stop_rgba(0, 1, 0.85, 0.3, 1)
    g.add_color_stop_rgba(1, 1, 0.6, 0.1, 0)
    c.set_source(g)
    c.arc(410, 300, 280, 0, TAU)
    c.fill()
    dot(c, 410, 300, 92 + 3 * math.sin(t * 3), (1.0, 0.80, 0.22))
    p = ease((u - 2.2) / 2.0)
    for side, rgb, r in ((-1, (0.98, 0.72, 0.30), 54), (1, (0.92, 0.94, 1.0), 40)):
        x, y = 410 + side * (300 - 170 * p), 300 + 10 * math.sin(t * 2 + side)
        c.arc(x, y, r, 0, TAU)
        c.set_source_rgba(*rgb, 1 - 0.5 * p)
        c.fill()
        if side < 0:
            c.save()
            c.translate(x, y)
            c.scale(1.0, 0.32)
            c.arc(0, 0, r + 24, 0, TAU)
            c.restore()
            c.set_source_rgba(1, 0.85, 0.5, 1 - 0.5 * p)
            c.set_line_width(7)
            c.stroke()
    return mf.Sprite.of(s)


def sleeping(t: float) -> mf.Sprite:
    """Vishnu resting on Adishesha on the ocean of milk"""
    s, c = surface(820, 640)
    g = mf.cairo.RadialGradient(410, 290, 20, 410, 290, 400)
    g.add_color_stop_rgba(0, 0.45, 0.65, 1.0, 0.75)
    g.add_color_stop_rgba(1, 0.2, 0.3, 0.8, 0)
    c.set_source(g)
    c.paint()
    for k, x in enumerate((-2, -1, 0, 1, 2)):  # hoods over the head
        hx, hy = 210 + x * 66, 205 + abs(x) * 30 + 4 * math.sin(t * 1.6 + k)
        c.move_to(210 + x * 22, 420)
        c.curve_to(210 + x * 50, 340, hx, hy + 110, hx, hy + 30)
        c.set_source_rgb(0.20, 0.55, 0.42)
        c.set_line_width(30)
        c.stroke()
        c.move_to(hx, hy - 42)
        c.curve_to(hx + 48, hy - 30, hx + 32, hy + 40, hx, hy + 48)
        c.curve_to(hx - 32, hy + 40, hx - 48, hy - 30, hx, hy - 42)
        c.set_source_rgb(0.24, 0.66, 0.48)
        c.fill()
        dot(c, hx - 10, hy - 8, 5, (1.0, 0.85, 0.3))
        dot(c, hx + 10, hy - 8, 5, (1.0, 0.85, 0.3))
    for k, y in enumerate((448, 496)):  # coils as the bed
        c.move_to(120 + 20 * k, y)
        c.curve_to(300, y - 26, 520, y + 26, 710 - 20 * k, y)
        c.set_source_rgb(0.20, 0.55 + 0.08 * k, 0.42)
        c.set_line_width(52)
        c.stroke()
    blue = (0.22, 0.42, 0.85)
    c.move_to(250, 390)  # chest, resting
    c.curve_to(300, 370, 360, 385, 390, 402)
    c.set_source_rgb(*blue)
    c.set_line_width(70)
    c.stroke()
    c.move_to(380, 405)  # yellow silk and legs
    c.curve_to(470, 390, 540, 425, 640, 418)
    c.set_source_rgb(1.0, 0.76, 0.10)
    c.set_line_width(62)
    c.stroke()
    dot(c, 668, 418, 22, blue)
    c.move_to(268, 398)  # arm along the body
    c.curve_to(300, 440, 360, 440, 405, 418)
    c.set_source_rgb(*blue)
    c.set_line_width(22)
    c.stroke()
    dot(c, 222, 352, 46, blue)  # face
    c.move_to(176, 326)
    c.line_to(192, 252)
    c.line_to(222, 292)
    c.line_to(244, 244)
    c.line_to(268, 330)
    c.close_path()
    c.set_source(gold(176, 244, 268, 330))
    c.fill()
    c.set_line_width(5)
    for x in (206, 240):  # closed eyes
        c.arc(x, 346, 11, 0.25, math.pi - 0.25)
        c.set_source_rgb(0.04, 0.04, 0.2)
        c.stroke()
    c.move_to(222, 318)
    c.line_to(222, 338)
    c.set_source_rgb(1, 1, 1)
    c.stroke()
    beads(c, ((262, 380), (300, 430), (340, 440), (368, 400)), 18, 5)
    for k in range(3):  # ocean of milk
        y = 548 + k * 30
        c.move_to(40, y)
        for x in range(40, 800, 20):
            c.line_to(x, y + 11 * math.sin(x / 45 + t * 2 + k * 1.7))
        c.set_source_rgba(0.96, 0.97, 1.0, 0.95 - 0.22 * k)
        c.set_line_width(14)
        c.stroke()
    return mf.Sprite.of(s)


def milk(t: float, u: float) -> mf.Sprite:
    """the pot on the fire, milk rising and spilling over"""
    s, c = surface(820, 640)
    g = mf.cairo.RadialGradient(410, 330, 20, 410, 330, 390)
    g.add_color_stop_rgba(0, 1.0, 0.75, 0.25, 0.8)
    g.add_color_stop_rgba(1, 1.0, 0.55, 0.1, 0)
    c.set_source(g)
    c.paint()
    for k in range(7):  # flames
        x, h = 290 + k * 40, 80 + 24 * math.sin(t * 9 + k * 2)
        for scale, rgb in ((1.0, (1.0, 0.45, 0.05)), (0.55, (1.0, 0.85, 0.25))):
            c.move_to(x - 24 * scale, 560)
            c.curve_to(x - 20 * scale, 520, x, 560 - h * scale, x, 545 - h * scale)
            c.curve_to(x, 560 - h * scale, x + 20 * scale, 520, x + 24 * scale, 560)
            c.set_source_rgb(*rgb)
            c.fill()
    c.rectangle(230, 558, 360, 30)
    c.set_source_rgb(0.45, 0.16, 0.08)
    c.fill()
    c.move_to(300, 230)
    c.line_to(520, 230)
    c.curve_to(610, 300, 620, 500, 410, 500)
    c.curve_to(200, 500, 210, 300, 300, 230)
    c.set_source(gold(220, 230, 600, 500))
    c.fill()
    c.rectangle(280, 212, 260, 28)
    c.set_source(gold(280, 212, 540, 240))
    c.fill()
    for k in range(-5, 6):
        dot(c, 410 + k * 30, 372, 8, RED)
    rise = ease(u / 1.6)
    for k in range(16):  # foam
        dot(c, 292 + k * 16 + 4 * math.sin(t * 5 + k), 214 - rise * (20 + 22 * math.sin(k * 1.9 + t * 4) ** 2), 14 + 16 * rise, WHITE)
    for k, x in enumerate((292, 330, 486, 528)):  # spills
        p = clamp((u - 1.0 - k * 0.25) / 1.6)
        if p > 0:
            c.move_to(x, 226)
            c.curve_to(x + (x - 410) * 0.25, 270, x + (x - 410) * 0.32, 290 + 60 * p, x + (x - 410) * 0.28, 230 + 190 * p)
            c.set_source_rgb(*WHITE)
            c.set_line_width(20)
            c.stroke()
    return mf.Sprite.of(s)


class Film:
    def __init__(self, cues: dict):
        self.c = cues
        self.keys, self.starts, self.total = cues["keys"], cues["starts"], cues["total"]
        self.edges = [0.0, *[s - GAP / 2 for s in self.starts[1:]], self.total]
        self.bg = lf.sky((40, 4, 24), (98, 10, 40), (150, 44, 36), (58, 8, 26), (84, 22, 30), 140, True)
        self.subs = {k: [[mf.words(t, 54, lf.WHITE, 830, edge=(40, 6, 16)) for t in lf.wrap(line, 54, 830)]
                         for line in lf.sentences(SC[k]["say"], SC[k]["marks"])] for k in self.keys}
        self.plate = mf.panel(866, 176, (0.07, 0.01, 0.04, 0.85), 34, 3)
        self.toran = toran()
        self.mandap, self.house = mandapam(), house()
        self.petals = [petal(rgb) for rgb in (ORANGE, YELLOW, RED, (1.0, 0.55, 0.65))]
        self.diyas = [mf.diya(k) for k in range(8)]
        self.cards = {"wed": row_cards(WEDDING), "home": row_cards(HOUSE)}
        self.head = {k: mf.words(v, 86, mf.GOLD, 880) for k, v in (
            ("star", "పెళ్లి నక్షత్రాలు"), ("guru", "గురు, శుక్ర మూఢం"), ("sleep", "స్వామి యోగనిద్ర"), ("wed", "పెళ్లి తేదీలు 2027"),
            ("milk", "పాలు పొంగించడం"), ("home", "గృహప్రవేశం 2027"))}
        self.label = {k: mf.words(v, 56, mf.CREAM, 830) for k, v in (
            ("star", "27 నక్షత్రాల్లో 11 శ్రేష్ఠం"), ("guru", "కనబడకపోతే పెళ్లి ఆగుతుంది"), ("sleep", "14 జూలై నుంచి 10 నవంబర్"),
            ("milk", "సిరి సంపదలు పొంగాలని"))}
        self.note = {k: mf.words(v, 36, mf.CREAM, 830) for k, v in (
            ("wed", "ఆషాఢం, పుష్యం తీసేశాం · ఆధారం: ప్రోకేరళ"), ("home", "ఆషాఢం, భాద్రపదం, పుష్యం తీసేశాం · ఆధారం: ప్రోకేరళ"))}
        self.year = mf.words("2027", 240, mf.GOLD, 800)
        self.what = mf.words("ముహూర్తం రహస్యం", 92, mf.CREAM, 880)
        self.none = mf.words("అన్ని నెలల్లో ఎందుకు ఉండదు?", 72, mf.CREAM, 830)
        self.red = mf.panel(866, 140, (0.62, 0.02, 0.04, 0.96), 40, 5)
        self.guru, self.shukra = mf.words("గురు", 52, mf.GOLD, 200), mf.words("శుక్ర", 52, mf.CREAM, 200)
        self.eleven = mf.words("11", 220, mf.GOLD, 400)
        self.shubham = mf.words("శుభమస్తు!", 170, mf.GOLD, 880)
        self.ask = mf.words("మీ పురోహితుడిని అడగండి", 60, mf.CREAM, 820)
        self.button = mf.subscribe_button()
        self.press = mf.plain("సబ్‌స్క్రైబ్ చేయండి", 52, (255, 255, 255), 500)
        self.follow = mf.words(mf.reels.ASK, 46, mf.CREAM, 790)
        self.fplate = mf.panel(840, 100, (0.30, 0.02, 0.06, 0.95), 40, 3)

    def draw(self, t: float) -> mf.Frame:
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        out = 1.0 if n == len(self.keys) - 1 else clamp((end - t) / 0.18)
        m = self.c[key]
        f = mf.Frame(self.bg)
        f.put(self.toran, 540 + 6 * math.sin(t * 1.3), 150 + 3 * math.sin(t * 2.1))
        for k in range(7):
            f.put(self.diyas[(int(t * 10) + k) % 8], k * 175 + 15, 1690 + (k % 2) * 60, 0.6)
        breathe = 1 + 0.014 * math.sin(t * 2.6)
        if key == "hook":
            f.put(self.year, 540, 390, 1.0, out)
            f.put(self.what, 540, 550, 1.0, out)
            f.put(self.mandap, 540, 870, breathe, out)
            s, a = mf.pop(t, begin + 1.2)
            f.put(self.red, 500, 1190, s, a * out)
            f.put(self.none, 500, 1190, s, a * out)
        elif key.startswith("end"):
            f.put(self.shubham, 540, 400, *self._pop(t, m[1], 0.0, out))
            f.put(self.house, 540, 780, breathe, out)
            f.put(self.ask, 500, 1130, *self._pop(t, begin + 0.4, 0.0, out))
            s, a = mf.pop(t, m[2])
            if key == "end_yt":
                beat = 1 + 0.04 * math.sin(t * 7)
                f.put(self.button, 500, 1230, s * beat, a)
                f.put(self.press, 500, 1230, s * beat, a)
            else:
                f.put(self.fplate, 500, 1230, s, a)
                f.put(self.follow, 500, 1230, s, a)
        else:
            f.put(self.head[key], 540, 345, *self._pop(t, begin + 0.02, 0.0, out))
            if key in self.cards:
                cards = self.cards[key]
                y = 415.0 + (12 if len(cards) <= 7 else 0)
                for i, (h, panel, bits) in enumerate(cards):
                    s, a = mf.pop(t, begin + 0.2 + i * 0.16)
                    cy = y + h / 2
                    f.put(panel, 505, cy, s, a * out)
                    for sprite, dx, dy in bits:
                        f.put(sprite, 505 + dx, cy + dy, s, a * out)
                    y += h + (12 if len(cards) <= 7 else 8)
                f.put(self.note[key], 500, 1238, 1.0, out)
            else:
                u = t - begin
                art = {"star": lambda: stars(t, u), "guru": lambda: planets(t, u), "sleep": lambda: sleeping(t),
                       "milk": lambda: milk(t, u)}[key]()
                f.put(art, 540, 770, breathe, out)
                if key == "guru":
                    for sprite, x in ((self.guru, 230), (self.shukra, 850)):
                        f.put(sprite, x, 910, 1.0, out * (1 - 0.3 * ease((u - 2.2) / 2.0)))
                if key == "star":
                    f.put(self.eleven, 540, 770, *self._pop(t, begin + 2.8, 0.0, out))
                f.put(self.label[key], 500, 1170, *self._pop(t, begin + 0.8, 0.0, out))
        for k in range(22):  # flowers falling at the sides
            x = (30 + (k * 53) % 90) if k % 2 else (W - 30 - (k * 41) % 90)
            y = (k * 173 + t * (130 + 17 * (k % 5))) % 1900 - 40
            f.put(self.petals[k % 4], x + 18 * math.sin(t * 2 + k), y, 0.8 + 0.1 * (k % 4), 0.9)
        now = sum(1 for at in m if t >= at - 0.12) - 1
        if now >= 0 and not (key.startswith("end") and now == 2):
            lines = self.subs[key][now]
            a = ease((t - m[now] + 0.12) / 0.2) * out
            f.put(self.plate, 500, 1374, 1.0, out)
            for k, line in enumerate(lines):
                f.put(line, 500, 1374 + (k - (len(lines) - 1) / 2) * 70, 1.0, a)
        return f

    @staticmethod
    def _pop(t: float, at: float, _unused: float, out: float) -> tuple[float, float]:
        s, a = mf.pop(t, at, 0.6)
        return s, a * out


def load(d: Path, end: str) -> tuple[Film, dict]:
    cues = json.loads((d / f"cues_{end}.json").read_text(encoding="utf-8"))
    return Film(cues), cues


def render(d: Path) -> None:
    work = d / "work"
    work.mkdir(exist_ok=True)
    body = work / "body.mp4"
    cut = 0
    for end, name in (("meta", "muhurta_meta.mp4"), ("yt", "muhurta_youtube.mp4")):
        film, cues = load(d, end)
        split = round(film.edges[-2] * FPS)
        if not cut:
            cut = split
            lf.encode(film, 0, cut, body)
        tail = work / f"tail_{end}.mp4"
        lf.encode(film, cut, round(film.total * FPS), tail)
        (work / "list.txt").write_text(f"file '{body.resolve()}'\nfile '{tail.resolve()}'\n", encoding="utf-8")
        silent = work / f"video_{end}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-c", "copy", str(silent)], check=True)
        mix = work / f"mix_{end}.wav"
        bells = {"total": film.total, "remedy": [0, 0, film.starts[3]], "close": [0, film.starts[-1]]}
        loud = mf.soundtrack(d / f"voice_{end}.wav", bells, mix, work)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(d / name)], check=True)
        print(name, round(film.total, 1), "s", f"{loud:.1f} LUFS")


def cover(d: Path) -> None:
    """everything inside the middle square (y 420..1500) so no app's crop cuts a word"""
    film, _ = load(d, "meta")
    f = mf.Frame(film.bg)
    f.put(film.toran, 540, 150)
    f.put(mf.words("2027", 220, mf.GOLD, 800), 540, 530)
    f.put(mf.words("పెళ్లి · గృహప్రవేశ", 100, mf.CREAM, 920), 540, 700)
    f.put(mf.words("ముహూర్తాలు", 150, mf.GOLD, 920), 540, 850)
    f.put(film.mandap, 540, 1120, 0.72)
    f.put(mf.panel(900, 150, (0.66, 0.02, 0.04, 0.98), 44, 6), 540, 1380)
    f.put(mf.words("ఎందుకో తెలుసా?", 100, mf.CREAM, 840), 540, 1380)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("timing", "stills", "render", "cover"))
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--at", default="hook:0.9")
    a = ap.parse_args()
    if a.what == "timing":
        timing(a.dir)
    elif a.what == "render":
        render(a.dir)
    elif a.what == "cover":
        cover(a.dir)
    else:
        shots = []
        for x in a.at.split(","):
            key, _, share = x.partition(":")
            film, _ = load(a.dir, "yt" if key == "end_yt" else "meta")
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
