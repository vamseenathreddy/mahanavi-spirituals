"""2026 devotion and heritage recap for Instagram (2026-12-27). Draws and times the film; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.recap_film timing|stills|render --dir DIR [--at moon:0.5,...]

DIR holds voice_raw.wav. "render" writes recap.mp4.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories.rashi_2027_film import mark_times
from mahanavi.video.rashi_business_anim import SR

STORY = json.loads((Path(__file__).parent / "recap_2026.json").read_text(encoding="utf-8"))
SC = {s["key"]: s for s in STORY["scenes"]}
GAP, LEAD, TAIL = 0.4, 0.2, 1.4
W, H, FPS = mf.W, mf.H, mf.FPS
TAU = 2 * math.pi
ease, clamp = mf.ease, mf.clamp


def timing(d: Path) -> None:
    x, rate = narration.read(str(d / "voice_raw.wav"))
    scenes = STORY["scenes"]
    spans = narration.scene_spans(x, rate, [s["say"] for s in scenes])
    voice, starts = narration.assemble(x, rate, spans, gap=GAP, lead=LEAD, tail=TAIL)
    total = len(voice) / rate
    ends = [s - GAP for s in starts[1:]] + [total - TAIL]
    cues = {"total": round(total, 3), "keys": [s["key"] for s in scenes], "starts": [round(s, 3) for s in starts]}
    for s, a, b in zip(scenes, starts, ends, strict=True):
        piece = voice[int(a * rate): int(b * rate)]
        cues[s["key"]] = [round(a + t, 2) for t in mark_times(piece, rate, s["say"], s["marks"])]
        print(f"{s['key']:8} {a:7.2f} {b - a:5.2f}s {[round(c - a, 1) for c in cues[s['key']]]}")
    narration.write(str(d / "voice.wav"), voice, rate)
    (d / "cues.json").write_text(json.dumps(cues), encoding="utf-8")
    print("total", round(total, 1))


# ---------------------------------------------------------------- drawings (900 x 620, centred on 450, 310)

def disc(c, x, y, r, rgb, a=1.0):
    c.arc(x, y, r, 0, TAU)
    c.set_source_rgba(*rgb, a)
    c.fill()


def glow(c, x, y, r, rgb, a=0.7):
    g = mf.cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a)
    g.add_color_stop_rgba(1, *rgb, 0)
    c.set_source(g)
    c.arc(x, y, r, 0, TAU)
    c.fill()


def mix(a, b, p):
    return tuple(u + (v - u) * p for u, v in zip(a, b, strict=True))


def moon(c, p, r=210, x=450, y=310):
    """p runs 0..1: the earth's shadow crosses the moon and it turns copper red"""
    red = clamp((p - 0.35) / 0.5)
    glow(c, x, y, r * 1.45, mix((1, 0.97, 0.82), (1, 0.35, 0.15), red), 0.6)
    disc(c, x, y, r, mix((0.97, 0.94, 0.82), (0.86, 0.34, 0.14), red))
    for dx, dy, k in ((-0.35, -0.25, 0.20), (0.30, 0.10, 0.27), (-0.10, 0.45, 0.14), (0.40, -0.45, 0.10), (-0.55, 0.20, 0.09)):
        disc(c, x + dx * r, y + dy * r, k * r, (0.3, 0.1, 0.05), 0.20)
    c.save()
    c.arc(x, y, r, 0, TAU)
    c.clip()
    g = mf.cairo.RadialGradient(x - r * 2.2 * (1 - p), y, r * 0.8, x - r * 2.2 * (1 - p), y, r * 1.5)
    g.add_color_stop_rgba(0, 0.10, 0.02, 0.05, 0.40)
    g.add_color_stop_rgba(1, 0.10, 0.02, 0.05, 0)
    c.set_source(g)
    c.paint()
    c.restore()


def surya(c, p):
    """the sun's ray goes mirror to mirror and becomes the tilak"""
    glow(c, 110, 90, 140, (1, 0.8, 0.2), 0.9)
    disc(c, 110, 90, 55, (1.0, 0.85, 0.30))
    for k in range(12):
        a = k * TAU / 12 + p * 1.5
        c.move_to(110 + 68 * math.cos(a), 90 + 68 * math.sin(a))
        c.line_to(110 + 92 * math.cos(a), 90 + 92 * math.sin(a))
    c.set_source_rgb(1.0, 0.8, 0.25)
    c.set_line_width(7)
    c.stroke()
    fx, fy = 450, 390
    # arch of the sanctum
    c.set_line_width(14)
    c.set_source_rgb(0.95, 0.72, 0.28)
    c.move_to(250, 610)
    c.line_to(250, 400)
    c.curve_to(250, 190, 650, 190, 650, 400)
    c.line_to(650, 610)
    c.stroke()
    glow(c, fx, fy, 170, (1, 0.75, 0.3), 0.5)
    disc(c, fx, fy + 30, 92, (0.20, 0.10, 0.16))
    c.move_to(fx - 80, fy - 30)
    for x, y in ((-95, -115), (-45, -90), (0, -160), (45, -90), (95, -115), (80, -30)):
        c.line_to(fx + x, fy + y)
    c.close_path()
    c.set_source_rgb(1.0, 0.80, 0.30)
    c.fill()
    c.rectangle(130 + 190, 600, 260, 16)
    c.fill()
    pts = [(160, 120), (760, 80), (760, 250), (560, 130), (fx, fy)]
    lengths = [math.dist(a, b) for a, b in zip(pts, pts[1:], strict=False)]
    left = sum(lengths) * clamp(p)
    c.move_to(*pts[0])
    for a, b, n in zip(pts, pts[1:], lengths, strict=False):
        k = min(1.0, left / n)
        c.line_to(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        left -= n
        if left <= 0:
            break
    c.set_line_join(mf.cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(1.0, 0.85, 0.35, 0.35)
    c.set_line_width(22)
    c.stroke_preserve()
    c.set_source_rgb(1.0, 0.97, 0.75)
    c.set_line_width(7)
    c.stroke()
    for x, y in pts[1:-1]:
        c.save()
        c.translate(x, y)
        c.rotate(0.7)
        c.rectangle(-34, -7, 68, 14)
        c.set_source_rgb(0.75, 0.90, 1.0)
        c.fill()
        c.restore()
    if p >= 1:
        glow(c, fx, fy, 110, (1, 0.95, 0.6), 0.95)
        c.set_line_width(12)
        c.set_source_rgb(1, 1, 1)
        for dx in (-22, 22):
            c.move_to(fx + dx, fy - 30)
            c.line_to(fx + dx * 0.55, fy + 32)
        c.stroke()
        c.set_source_rgb(0.90, 0.12, 0.08)
        c.set_line_width(9)
        c.move_to(fx, fy - 30)
        c.line_to(fx, fy + 30)
        c.stroke()


def gopuram(c, x, base):
    for k in range(5):
        w, h, y = 250 - 38 * k, 58, base - 62 * k
        c.move_to(x - w / 2, y)
        c.line_to(x - w / 2 + 16, y - h)
        c.line_to(x + w / 2 - 16, y - h)
        c.line_to(x + w / 2, y)
        c.close_path()
        c.set_source_rgb(0.93, 0.55 + 0.05 * k, 0.22)
        c.fill()
    disc(c, x, base - 325, 18, (1, 0.85, 0.35))
    c.rectangle(x - 28, base - 70, 56, 70)
    c.set_source_rgb(0.25, 0.08, 0.10)
    c.fill()


def museum(c, x, base):
    c.set_source_rgb(0.80, 0.82, 0.90)
    c.move_to(x - 135, base - 190)
    c.line_to(x, base - 270)
    c.line_to(x + 135, base - 190)
    c.close_path()
    c.fill()
    for k in range(4):
        c.rectangle(x - 112 + 68 * k, base - 180, 26, 160)
    c.rectangle(x - 135, base - 22, 270, 22)
    c.fill()


def bronze(c, x, y, s=1.0):
    """a small temple bronze on its pedestal"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    glow(c, 0, -30, 130, (1, 0.8, 0.35), 0.7)
    c.set_source_rgb(0.72, 0.45, 0.16)
    disc(c, 0, -92, 27, (0.82, 0.54, 0.20))
    c.set_source_rgb(0.82, 0.54, 0.20)
    c.move_to(-16, -122)
    c.line_to(0, -158)
    c.line_to(16, -122)
    c.fill()
    c.move_to(-34, -62)
    c.line_to(34, -62)
    c.line_to(20, 10)
    c.line_to(34, 62)
    c.line_to(-34, 62)
    c.line_to(-20, 10)
    c.close_path()
    c.fill()
    c.set_line_width(12)
    c.set_line_cap(mf.cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        c.move_to(32 * side, -52)
        c.line_to(52 * side, -18)
        c.line_to(4 * side, -28)
    c.stroke()
    c.rectangle(-55, 62, 110, 24)
    c.set_source_rgb(0.55, 0.32, 0.12)
    c.fill()
    c.restore()


def idols(c, p):
    museum(c, 165, 580)
    gopuram(c, 735, 580)
    c.set_dash([4, 18])
    c.set_line_width(7)
    c.set_line_cap(mf.cairo.LINE_CAP_ROUND)
    c.set_source_rgb(1, 0.9, 0.6)
    c.move_to(165, 280)
    c.curve_to(300, 20, 600, 20, 735, 220)
    c.stroke()
    c.set_dash([])
    q = p * p * (3 - 2 * p)
    bez = lambda a, b, d, e: (1 - q) ** 3 * a + 3 * (1 - q) ** 2 * q * b + 3 * (1 - q) * q * q * d + q ** 3 * e
    bronze(c, bez(165, 300, 600, 735), bez(300, 80, 80, 420), 1.0)


def plates(c, p, spin):
    """copper plates on their ring, fanning open"""
    for k in range(7):
        a = (k - 3) * 0.17 * ease(p * 1.6)
        c.save()
        c.translate(450, 640)
        c.rotate(a + 0.012 * math.sin(spin * 2 + k))
        mf.rounded(c, -88, -520, 176, 440, 18)
        g = mf.cairo.LinearGradient(-88, -520, 88, -80)
        g.add_color_stop_rgb(0, 0.86, 0.52, 0.28)
        g.add_color_stop_rgb(0.5, 0.62, 0.32, 0.15)
        g.add_color_stop_rgb(1, 0.45, 0.24, 0.14)
        c.set_source(g)
        c.fill_preserve()
        c.set_source_rgb(1.0, 0.76, 0.45)
        c.set_line_width(4)
        c.stroke()
        c.set_source_rgba(0.22, 0.08, 0.03, 0.75)
        c.set_line_width(6)
        for row in range(11):
            x = -68
            y = -480 + 33 * row
            j = 0
            while x < 60:
                n = 10 + (row * 7 + j * 5 + k) % 17
                c.move_to(x, y)
                c.curve_to(x + n * 0.3, y - 11, x + n * 0.8, y + 9, min(68, x + n), y - 2)
                x += n + 9
                j += 1
        c.stroke()
        c.restore()
    c.arc(450, 540, 62, 0, TAU)
    c.set_source_rgb(0.95, 0.70, 0.34)
    c.set_line_width(20)
    c.stroke()
    disc(c, 450, 602, 30, (0.86, 0.55, 0.26))


def sarnath(c, spin, p):
    cx = 290
    c.set_source_rgb(0.72, 0.40, 0.25)
    c.rectangle(cx - 190, 560, 380, 40)
    c.fill()
    g = mf.cairo.LinearGradient(cx - 150, 0, cx + 150, 0)
    g.add_color_stop_rgb(0, 0.60, 0.32, 0.20)
    g.add_color_stop_rgb(0.45, 0.90, 0.60, 0.36)
    g.add_color_stop_rgb(1, 0.55, 0.28, 0.18)
    c.set_source(g)
    c.rectangle(cx - 150, 360, 300, 200)
    c.fill()
    c.move_to(cx - 112, 360)
    c.line_to(cx - 112, 220)
    c.curve_to(cx - 110, 90, cx + 110, 90, cx + 112, 220)
    c.line_to(cx + 112, 360)
    c.close_path()
    c.fill()
    c.set_source_rgb(0.35, 0.15, 0.10)
    c.set_line_width(7)
    for y in (232, 268, 360, 440):
        half = 112 if y < 360 else 150
        c.move_to(cx - half, y)
        c.line_to(cx + half, y)
    c.stroke()
    for k in range(-2, 3):
        c.arc(cx + 58 * k, 405, 17, math.pi, TAU)
        c.rectangle(cx + 58 * k - 17, 405, 34, 26)
        c.fill()
    wx, wy, r = 680, 320, 165 * ease(p * 2)
    if r > 5:
        glow(c, wx, wy, r * 1.4, (1, 0.8, 0.3), 0.55)
        c.set_source_rgb(1.0, 0.82, 0.32)
        c.set_line_width(20)
        c.arc(wx, wy, r, 0, TAU)
        c.stroke()
        c.set_line_width(7)
        for k in range(24):
            a = k * TAU / 24 + spin * 0.5
            c.move_to(wx, wy)
            c.line_to(wx + r * math.cos(a), wy + r * math.sin(a))
        c.stroke()
        disc(c, wx, wy, r * 0.17, (1.0, 0.82, 0.32))


def hook_art(c, t, marks):
    for k, (x, y) in enumerate(((180, 190), (720, 190), (450, 430))):
        s = ease((t - marks[k] + 0.1) / 0.4)
        if s <= 0:
            continue
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        glow(c, 0, 0, 175, (1, 0.75, 0.3), 0.5)
        disc(c, 0, 0, 145, (0.24, 0.03, 0.11))
        c.arc(0, 0, 145, 0, TAU)
        c.set_source_rgb(1, 0.8, 0.3)
        c.set_line_width(9)
        c.stroke()
        if k == 0:
            moon(c, clamp(0.35 + (t - marks[0]) * 0.4), 88, 0, 0)
        elif k == 1:
            glow(c, 0, 0, 120, (1, 0.8, 0.2), 0.9)
            disc(c, 0, 0, 58, (1.0, 0.85, 0.30))
            for j in range(12):
                a = j * TAU / 12 + t
                c.move_to(74 * math.cos(a), 74 * math.sin(a))
                c.line_to(108 * math.cos(a), 108 * math.sin(a))
            c.set_line_width(9)
            c.set_source_rgb(1, 0.8, 0.25)
            c.stroke()
        else:
            bronze(c, 0, 35, 0.9)
        c.restore()


def end_art(c, t):
    glow(c, 450, 300, 330, (1, 0.72, 0.3), 0.6)
    for k in range(24):
        a = k * TAU / 24 + t * 0.15
        c.move_to(450 + 215 * math.cos(a), 300 + 215 * math.sin(a))
        c.line_to(450 + 290 * math.cos(a), 300 + 290 * math.sin(a))
    c.set_source_rgba(1, 0.85, 0.4, 0.7)
    c.set_line_width(8)
    c.stroke()


def framed_photo(path: Path, height: int = 600) -> mf.Sprite:
    """the owner's Surya Tilak photo in a gold frame (not committed; kept in the work folder)"""
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    w, h = im.size
    im = im.crop((0, int(h * 0.03), w, int(h * 0.90)))
    im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    card = Image.new("RGBA", (im.width + 24, im.height + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, card.width - 1, card.height - 1), 34, fill=(236, 180, 62, 255))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 24, fill=255)
    card.paste(im, (12, 12), mask)
    return mf.Sprite.pil(card)


class Film:
    def __init__(self, cues: dict, d: Path):
        self.c = cues
        self.photo = framed_photo(d / "tilak.jpg")
        self.file_photo = mf.words("అయోధ్య సూర్య తిలకం · ఫైల్ ఫోటో", 50, mf.CREAM, 800)
        self.keys, self.starts, self.total = cues["keys"], cues["starts"], cues["total"]
        self.edges = [0.0, *[s - GAP / 2 for s in self.starts[1:]], self.total]
        self.bg = lf.sky((8, 8, 40), (38, 24, 84), (104, 52, 112), (30, 18, 58), (40, 40, 100), 260, False)
        self.subs = {k: [[mf.words(t, 54, lf.WHITE, 830, edge=(30, 8, 40)) for t in lf.wrap(line, 54, 830)]
                         for line in lf.sentences(SC[k]["say"], SC[k]["marks"])] for k in self.keys}
        self.plate = mf.panel(866, 176, (0.07, 0.02, 0.10, 0.82), 34, 3)
        self.head = {k: mf.words(v, 100, mf.GOLD, 860) for k, v in (
            ("moon", "ఎర్ర చంద్రుడు"), ("surya", "సూర్య తిలకం"), ("idols", "ఇంటికి వచ్చిన దేవుళ్ళు"),
            ("plates", "చోళుల రాగి శాసనాలు"), ("sarnath", "సారనాథ్"), ("end", "మన భారతదేశం"))}
        self.date = {k: mf.words(v, 50, mf.CREAM, 700) for k, v in (
            ("moon", "3 మార్చి 2026"), ("surya", "27 మార్చి 2026 · శ్రీరామ నవమి"), ("idols", "2026"), ("plates", "16 మే 2026"),
            ("sarnath", "25 జూలై 2026"), ("end", "2026 జ్ఞాపకాలు"))}
        self.year = mf.words("2026", 230, mf.GOLD, 800)
        self.true = mf.words("ఇవన్నీ నిజమే!", 104, mf.CREAM, 840)
        self.proud = mf.words("గర్వపడే క్షణాలు", 88, mf.CREAM, 840)
        self.rahu = mf.words("పురాణం: రాహువు", 66, lf.ROSE, 760)
        self.shadow = mf.words("సైన్స్: భూమి నీడ", 66, mf.CREAM, 760)
        self.tech = mf.words("అద్దాలు + కటకాలు", 70, mf.CREAM, 760)
        self.from_ = mf.words("ఆక్స్‌ఫర్డ్ · అమెరికా నుంచి", 60, mf.CREAM, 800)
        self.count = mf.words("21 పెద్ద + 3 చిన్న రేకులు", 64, mf.CREAM, 820)
        self.no45 = mf.words("భారత్ 45వ యునెస్కో సంపద", 66, mf.CREAM, 820)
        self.follow = mf.words(mf.reels.ASK, 46, mf.CREAM, 790)
        self.fplate = mf.panel(840, 100, (0.16, 0.04, 0.06, 0.92), 40, 3)
        self.lotus = lf.lotus(440)
        self.diyas = [mf.diya(k) for k in range(8)]
        self.glint = lf.dot(5, (1.0, 0.95, 0.75, 0.9))

    def art(self, key: str, t: float, begin: float, end: float) -> mf.Sprite:
        s, c = mf.canvas(900, 660)
        m = self.c[key]
        u = t - begin
        if key == "hook":
            hook_art(c, t, [begin, m[1], m[2]])
        elif key == "moon":
            moon(c, clamp(u / (end - begin - 0.8)))
        elif key == "surya":
            surya(c, clamp((t - begin - 0.3) / max(1.0, m[1] + 2.2 - begin)))
        elif key == "idols":
            idols(c, clamp((t - m[1] + 0.3) / max(1.0, m[2] - m[1] + 1.0)))
        elif key == "plates":
            plates(c, clamp((u - 0.2) / 1.6), t)
        elif key == "sarnath":
            sarnath(c, t, clamp((u - 0.4) / 1.5))
        else:
            end_art(c, t)
        return mf.Sprite.of(s)

    def draw(self, t: float) -> mf.Frame:
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        out = 1.0 if n == len(self.keys) - 1 else clamp((end - t) / 0.2)
        m = self.c[key]
        f = mf.Frame(self.bg)
        for k in range(24):
            f.put(self.glint, 60 + (k * 397) % 960, 130 + (k * 271) % 1150, 1.0, max(0.0, math.sin(t * (1.2 + k % 3) + k)))
        for k in range(7):
            f.put(self.diyas[(int(t * 10) + k) % 8], (k * 190 + 34 * t) % 1280 - 100, 1620 + (k * 67) % 190, 0.6)
        breathe = 1 + 0.012 * math.sin(t * 2.4)
        pop, o = mf.pop(t, begin + 0.02, 0.7)
        if key == "hook":
            f.put(self.year, 540, 362, 0.92, out)  # there from the first frame
            f.put(self.art(key, t, begin, end), 540, 830, breathe, out)
            s, a = mf.pop(t, m[3])
            f.put(self.true, 500, 1200, s, a * out)
            f.put(self.proud, 540, 528, 1.0, out * ease((t - 0.4) / 0.4) * (1 - ease((t - m[1] + 0.2) / 0.2)))
        else:
            f.put(self.date[key], 540, 320, 1.0, o * out)
            f.put(self.head[key], 540, 420, pop, o * out)
            swap = ease((t - m[1] - 2.3) / 0.4) if key == "surya" else 0.0  # drawing, then the real photo
            if swap < 1:
                f.put(self.art(key, t, begin, end), 540, 810, breathe, o * out * (1 - swap))
            if swap > 0:
                f.put(self.photo, 540, 815, breathe, swap * out)
        if key == "moon":
            for sprite, at, y in ((self.rahu, m[1], 1100), (self.shadow, m[2], 1195)):
                s, a = mf.pop(t, at)
                f.put(sprite, 500, y, s, a * out)
        for name, sprite, at in (("surya", self.tech, begin + 1.0), ("idols", self.from_, m[1]),
                                 ("plates", self.count, m[1]), ("sarnath", self.no45, m[1])):
            if key == name:
                s, a = mf.pop(t, at)
                if name == "surya" and t >= m[1] + 2.4:
                    sprite, s, a = self.file_photo, 1.0, ease((t - m[1] - 2.4) / 0.3)
                f.put(sprite, 500, 1180, s, a * out)
        if key == "end":
            s, a = mf.pop(t, begin + 0.2, 0.6)
            f.put(self.lotus, 540, 800, s, a)
            s, a = mf.pop(t, m[2])
            f.put(self.fplate, 500, 1180, s, a)
            f.put(self.follow, 500, 1180, s, a)
        now = sum(1 for at in m if t >= at - 0.12) - 1
        if now >= 0 and not (key == "end" and now == 2):
            lines = self.subs[key][now]
            a = ease((t - m[now] + 0.12) / 0.2) * out
            f.put(self.plate, 500, 1374, 1.0, out)
            for k, line in enumerate(lines):
                f.put(line, 500, 1374 + (k - (len(lines) - 1) / 2) * 70, 1.0, a)
        return f


def render(d: Path) -> None:
    cues = json.loads((d / "cues.json").read_text(encoding="utf-8"))
    film = Film(cues, d)
    work = d / "work"
    work.mkdir(exist_ok=True)
    silent = work / "video.mp4"
    lf.encode(film, 0, round(film.total * FPS), silent)
    mix_wav = work / "mix.wav"
    bells = {"total": film.total, "remedy": [0, 0, film.starts[1]], "close": [0, film.starts[-1]]}
    print(f"sound {mf.soundtrack(d / 'voice.wav', bells, mix_wav, work):.1f} LUFS")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(mix_wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart",
                    str(d / "recap.mp4")], check=True)
    print("recap.mp4", round(film.total, 1), "s")


def cover(d: Path) -> None:
    film = Film(json.loads((d / "cues.json").read_text(encoding="utf-8")), d)
    f = mf.Frame(film.bg)
    f.put(mf.words("2026లో", 170, mf.CREAM, 900), 540, 420)
    f.put(mf.words("ఇవన్నీ జరిగాయా?", 130, mf.GOLD, 920), 540, 590)
    s, c = mf.canvas(900, 660)
    hook_art(c, 20.0, [0, 0, 0])
    f.put(mf.Sprite.of(s), 540, 990)
    f.put(mf.words("భక్తి · సైన్స్ · గర్వం", 80, mf.CREAM, 880), 540, 1390)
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
        film = Film(json.loads((a.dir / "cues.json").read_text(encoding="utf-8")), a.dir)
        shots = []
        for x in a.at.split(","):
            key, _, share = x.partition(":")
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
