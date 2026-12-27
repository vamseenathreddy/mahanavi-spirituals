"""Twelve rashis, one thing each can gently let go (2026-12-27). Draws and times the film; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.letgo_film timing --takes DIR
    PYTHONPATH=src:. python3 -m channels.stories.letgo_film stills --dir DIR --end yt --at 3,20
    PYTHONPATH=src:. python3 -m channels.stories.letgo_film render --dir DIR

DIR holds the voice clips aoede_a.wav, aoede_b.wav, aoede_c.wav. "render" writes letgo_youtube.mp4 and
letgo_meta.mp4; the part before the ending is drawn once and shared.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories.rashi_2027_film import mark_times
from mahanavi.video.rashi_2027_table import font
from mahanavi.video.rashi_business_anim import SR

STORY = json.loads((Path(__file__).parent / "rashi_letgo.json").read_text(encoding="utf-8"))
SC = {s["key"]: s for s in STORY["scenes"]}
TRAITS = STORY["traits"]
SIGNS = "♈♉♊♋♌♍♎♏♐♑♒♓"
GAP, LEAD, TAIL = 0.42, 0.2, 1.4
W, H, FPS = mf.W, mf.H, mf.FPS
CX = 500  # words sit a little left of the middle, clear of the app's buttons
WHITE = ((255, 255, 255), (232, 238, 255))
ROSE = ((255, 226, 214), (255, 150, 120))


def timing(d: Path) -> None:
    body = [s for s in STORY["scenes"] if not s["key"].startswith("end_")]
    joined, spans, offset, rate = [], {}, 0.0, 0
    for take in "abc":
        x, rate = narration.read(str(d / f"aoede_{take}.wav"))
        scenes = [s for s in STORY["scenes"] if s["take"] == take]
        for s, (a, b) in zip(scenes, narration.scene_spans(x, rate, [s["say"] for s in scenes]), strict=True):
            spans[s["key"]] = (a + offset, b + offset)
        joined += [x, np.zeros(int(0.8 * rate), np.float32)]
        offset += (len(x) + int(0.8 * rate)) / rate
    x = np.concatenate(joined)
    for end in ("yt", "meta"):
        scenes = [*body, SC[f"end_{end}"]]
        voice, starts = narration.assemble(x, rate, [spans[s["key"]] for s in scenes], gap=GAP, lead=LEAD, tail=TAIL)
        total = len(voice) / rate
        ends = [s - GAP for s in starts[1:]] + [total - TAIL]
        cues = {"total": round(total, 3), "keys": [s["key"] for s in scenes], "starts": [round(s, 3) for s in starts]}
        for s, a, b in zip(scenes, starts, ends, strict=True):
            piece = voice[int(a * rate): int(b * rate)]
            cues[s["key"]] = [round(a + t, 2) for t in mark_times(piece, rate, s["say"], s["marks"])]
            pace = len(narration.words_only(s["say"])) / (b - a)
            print(f"{end} {s['key']:8} {a:7.2f} {b - a:5.2f}s {pace:4.1f}/s {[round(c - a, 1) for c in cues[s['key']]]}")
        narration.write(str(d / f"voice_{end}.wav"), voice, rate)
        (d / f"cues_{end}.json").write_text(json.dumps(cues), encoding="utf-8")
        print(end, "total", round(total, 1))


# ---------------------------------------------------------------- pictures

def sky(top, mid, low, hill, water, stars: int, sun: bool) -> np.ndarray:
    ys = np.arange(H, dtype=float)
    img = np.zeros((H, 3))
    for c in range(3):
        img[:, c] = np.interp(ys, [0, 800, 1360, H], [top[c], mid[c], low[c], low[c]])
    img = np.repeat(img[:, None, :], W, axis=1).astype(np.uint8)
    img = np.ascontiguousarray(img)
    rng = random.Random(7)
    for _ in range(stars):
        cv2.circle(img, (rng.randrange(W), rng.randrange(1100)), rng.choice((1, 1, 2)), (235, 232, 255), -1, cv2.LINE_AA)
    if sun:
        glow = np.zeros_like(img)
        cv2.circle(glow, (540, 1370), 260, (255, 180, 80), -1, cv2.LINE_AA)
        glow = cv2.GaussianBlur(glow, (0, 0), 90)
        img = cv2.add(img, glow)
    for k, (base, amp, shade) in enumerate(((1360, 90, 1.25), (1420, 60, 1.0))):
        pts = [(x, int(base - amp * abs(math.sin(x / (230 - 60 * k) + 1.3 * k)))) for x in range(0, W + 60, 60)]
        cv2.fillPoly(img, [np.array([*pts, (W + 60, 1520), (0, 1520)], np.int32)],
                     [min(255, int(v * shade)) for v in hill], cv2.LINE_AA)
    river = np.linspace(1.0, 0.45, H - 1500)[:, None, None]
    img[1500:] = (np.array(water, float)[None, None, :] * river).astype(np.uint8)
    return img


def glyph(ch: str, size: int, colour) -> mf.Sprite:
    f = ImageFont.truetype(mf.DEJAVU, size)
    im = Image.new("RGBA", (size + 30, size + 30), (0, 0, 0, 0))
    ImageDraw.Draw(im).text(((size + 30) / 2, (size + 30) / 2), ch, font=f, fill=(*colour, 255), anchor="mm")
    return mf.Sprite.pil(im)


def disc(r: int) -> mf.Sprite:
    s, c = mf.canvas(2 * r + 120, 2 * r + 120)
    m = r + 60
    g = mf.cairo.RadialGradient(m, m, r * 0.7, m, m, r + 58)
    g.add_color_stop_rgba(0, 1.0, 0.78, 0.30, 0.55)
    g.add_color_stop_rgba(1, 1.0, 0.70, 0.20, 0.0)
    c.set_source(g)
    c.arc(m, m, r + 58, 0, 2 * math.pi)
    c.fill()
    g = mf.cairo.RadialGradient(m - r * 0.3, m - r * 0.4, 10, m, m, r)
    g.add_color_stop_rgb(0, 0.55, 0.10, 0.16)
    g.add_color_stop_rgb(1, 0.24, 0.02, 0.10)
    c.set_source(g)
    c.arc(m, m, r, 0, 2 * math.pi)
    c.fill_preserve()
    c.set_source_rgb(1.0, 0.80, 0.30)
    c.set_line_width(9)
    c.stroke()
    c.arc(m, m, r - 18, 0, 2 * math.pi)
    c.set_line_width(2)
    c.stroke()
    return mf.Sprite.of(s)


def lantern(w: int, h: int) -> mf.Sprite:
    """a paper sky lantern"""
    s, c = mf.canvas(w + 120, h + 130)
    m = (w + 120) / 2
    c.save()
    c.translate(m, 40 + h * 0.6)
    c.scale((w + 120) / 2, (h + 40) / 2 * 0.9)
    g = mf.cairo.RadialGradient(0, 0, 0.2, 0, 0, 1)
    g.add_color_stop_rgba(0, 1.0, 0.70, 0.25, 0.55)
    g.add_color_stop_rgba(1, 1.0, 0.55, 0.10, 0.0)
    c.set_source(g)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.fill()
    c.restore()

    def body():
        c.move_to(m - w * 0.34, 40 + h)
        c.curve_to(m - w * 0.60, 40 + h * 0.35, m - w * 0.46, 40, m, 40)
        c.curve_to(m + w * 0.46, 40, m + w * 0.60, 40 + h * 0.35, m + w * 0.34, 40 + h)
        c.close_path()
    g = mf.cairo.LinearGradient(0, 40, 0, 40 + h)
    g.add_color_stop_rgb(0, 0.66, 0.16, 0.10)
    g.add_color_stop_rgb(1, 0.95, 0.45, 0.10)
    body()
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgb(1.0, 0.82, 0.40)
    c.set_line_width(5)
    c.stroke()
    mf.rounded(c, m - w * 0.30, 40 + h - 4, w * 0.60, 18, 8)
    c.set_source_rgb(0.45, 0.20, 0.06)
    c.fill()
    c.arc(m, 40 + h + 34, max(8, w * 0.05), 0, 2 * math.pi)
    c.set_source_rgb(1.0, 0.90, 0.45)
    c.fill()
    return mf.Sprite.of(s)


def lotus(w: int) -> mf.Sprite:
    s, c = mf.canvas(w, int(w * 0.52))
    bx, by = w / 2, w * 0.46
    for ang, ln, shade in ((-1.25, 0.40, 0), (1.25, 0.40, 0), (-0.85, 0.42, 1), (0.85, 0.42, 1), (-0.42, 0.42, 0),
                           (0.42, 0.42, 0), (0.0, 0.43, 1)):
        c.save()
        c.translate(bx, by)
        c.rotate(ang)
        length = w * ln
        c.move_to(0, 0)
        c.curve_to(-length * 0.34, -length * 0.35, -length * 0.20, -length * 0.82, 0, -length)
        c.curve_to(length * 0.20, -length * 0.82, length * 0.34, -length * 0.35, 0, 0)
        g = mf.cairo.LinearGradient(0, 0, 0, -length)
        g.add_color_stop_rgb(0, 1.0, 0.80, 0.55)
        g.add_color_stop_rgb(1, *((0.96, 0.36, 0.55) if shade else (0.86, 0.24, 0.46)))
        c.set_source(g)
        c.fill_preserve()
        c.set_source_rgb(1.0, 0.86, 0.60)
        c.set_line_width(2.5)
        c.stroke()
        c.restore()
    return mf.Sprite.of(s)


def dot(r: int, colour) -> mf.Sprite:
    s, c = mf.canvas(2 * r + 6, 2 * r + 6)
    c.arc(r + 3, r + 3, r, 0, 2 * math.pi)
    c.set_source_rgba(*colour)
    c.fill()
    return mf.Sprite.of(s)


def wrap(text: str, size: int, maxw: float) -> list[str]:
    f = font(size, 900)
    if f.getlength(text) <= maxw:
        return [text]
    w = text.split()
    k = min(range(1, len(w)), key=lambda k: max(f.getlength(" ".join(w[:k])), f.getlength(" ".join(w[k:]))))
    return [" ".join(w[:k]), " ".join(w[k:])]


def sentences(say: str, marks: list[str]) -> list[str]:
    """the line cut where each mark starts: these are the subtitles"""
    at = [say.index(m) for m in marks]
    return [say[a:b].strip(" ,") for a, b in zip(at, [*at[1:], len(say)], strict=True)]


# ---------------------------------------------------------------- the film

class Film:
    def __init__(self, cues: dict):
        self.c = cues
        self.keys, self.starts, self.total = cues["keys"], cues["starts"], cues["total"]
        self.edges = [0.0, *[s - GAP / 2 for s in self.starts[1:]], self.total]
        self.night = sky((8, 8, 40), (38, 24, 84), (104, 52, 112), (30, 18, 58), (40, 40, 100), 260, False)
        self.dawn = sky((38, 40, 104), (150, 76, 126), (246, 148, 92), (76, 34, 74), (150, 90, 120), 60, True)
        self.subs = {}
        for k in self.keys:
            self.subs[k] = []
            for line in sentences(SC[k]["say"], SC[k]["marks"]):
                self.subs[k].append([mf.words(t, 56, WHITE, 830, edge=(30, 8, 40)) for t in wrap(line, 56, 830)])
        self.plate = mf.panel(866, 176, (0.07, 0.02, 0.10, 0.80), 34, 3)
        self.header = mf.words("మీ రాశి · మెల్లగా వదిలేయండి", 52, mf.GOLD, 800)
        self.disc = disc(150)
        self.disc_big = disc(250)
        self.signs = [glyph(ch, 150, (255, 222, 120)) for ch in SIGNS]
        self.small = [glyph(ch, 58, (255, 232, 170)) for ch in SIGNS]
        self.names = [mf.words(n, 118, mf.GOLD, 760) for n, _, _ in TRAITS]
        self.drop = mf.words("వదిలేయండి", 46, mf.CREAM, 340)
        self.keep = mf.words("మిగిలేది", 48, mf.CREAM, 400)
        self.bad = [mf.words(x, 78, WHITE, 470, edge=(90, 20, 0)) for _, x, _ in TRAITS]
        self.good = [mf.words(y, 104, mf.GOLD, 780) for _, _, y in TRAITS]
        self.lant = lantern(520, 300)
        self.lant_small = lantern(58, 70)
        self.lotus = lotus(440)
        self.lit, self.unlit = dot(11, (1.0, 0.80, 0.28, 1)), dot(8, (1, 1, 1, 0.35))
        self.glint = dot(5, (1.0, 0.95, 0.75, 0.9))
        self.diyas = [mf.diya(k) for k in range(8)]
        self.q1 = mf.words("మీ బలమే", 140, mf.CREAM, 850)
        self.q2 = mf.words("బరువు అవుతోందా?", 118, mf.GOLD, 880)
        self.pick = mf.words("మీ రాశి ఏది?", 84, mf.CREAM, 800)
        self.wait = mf.words("చివర్లో ఒక రహస్యం", 70, ROSE, 800)
        self.secret = mf.words("ఆ రహస్యం", 150, mf.GOLD, 850)
        self.s1 = mf.words("చెడ్డ గుణం కాదు", 92, mf.CREAM, 840)
        self.s2 = mf.words("ఎక్కువైన బలం!", 118, mf.GOLD, 860)
        self.pairs = [(mf.words(f"{a} తగ్గితే", 70, ROSE, 700), mf.words(b, 110, mf.GOLD, 760))
                      for a, b in (("కోపం", "ధైర్యం"), ("మొండితనం", "పట్టుదల"), ("ఆందోళన", "ప్రేమ"))]
        self.all12 = mf.words("12 రాశులకూ ఒకటే", 90, mf.CREAM, 850)
        self.cannot = mf.words("“నేను మారలేను”", 70, WHITE, 470, edge=(90, 20, 0))
        self.can = mf.words("నేను మారగలను", 104, mf.GOLD, 820)
        self.bless = mf.words("శుభం కలగాలి", 150, mf.GOLD, 860)
        self.calm = mf.words("నేను ప్రశాంతంగా ఉంటాను", 76, mf.CREAM, 850)
        self.ask = mf.words("మీరు ఏది వదులుతున్నారు?", 72, mf.CREAM, 850)
        self.cmt = mf.words("కామెంట్‌లో చెప్పండి", 60, ROSE, 800)
        self.button = mf.subscribe_button()
        self.press = mf.plain("సబ్‌స్క్రైబ్ చేయండి", 52, (255, 255, 255), 500)
        self.follow = mf.words(mf.reels.ASK, 46, mf.CREAM, 790)
        self.fplate = mf.panel(840, 100, (0.16, 0.04, 0.06, 0.92), 40, 3)
        rng = random.Random(3)
        self.glints = [(rng.randrange(40, 1040), rng.randrange(120, 1300), rng.random() * 6, 1.2 + rng.random() * 2) for _ in range(26)]
        self.flow = [(rng.randrange(W), 1590 + rng.randrange(230), 0.45 + rng.random() * 0.3, 12 + rng.random() * 26) for _ in range(6)]
        self.homes = [(x, y) for y in (340, 450, 560, 670, 780, 890) for x in (88, 992)]

    # -- shared pieces
    def background(self, t: float) -> mf.Frame:
        begin = self.edges[self.keys.index("secret")]
        a = mf.clamp((t - begin) / 6.0)
        if a <= 0:
            base = self.night
        elif a >= 1:
            base = self.dawn
        else:
            base = cv2.addWeighted(self.night, 1 - a, self.dawn, a, 0)
        f = mf.Frame(base)
        for x, y, ph, sp in self.glints:
            f.put(self.glint, x, y, 1.0, max(0.0, math.sin(t * sp + ph)) * (1 - 0.7 * a))
        for k, (x, y, size, speed) in enumerate(self.flow):
            f.put(self.diyas[(int(t * 10) + k) % 8], (x + speed * t) % (W + 200) - 100, y + 6 * math.sin(t * 1.4 + k), size)
        return f

    def released(self, f: mf.Frame, t: float, count: int, fade: float = 1.0) -> None:
        """the lanterns already let go, resting in the sky at the sides"""
        for k in range(count):
            x, y = self.homes[k]
            f.put(self.lant_small, x, y + 8 * math.sin(t * 1.3 + k), 1.0, 0.9 * fade)

    def subtitle(self, f: mf.Frame, key: str, t: float, out: float) -> None:
        cues = self.c[key]
        now = sum(1 for at in cues if t >= at - 0.12) - 1
        if now < 0 or (key == "end_meta" and now == 2):  # the follow line has its own plate
            return
        o = mf.ease((t - cues[now] + 0.12) / 0.25) * out
        lines = self.subs[key][now]
        f.put(self.plate, CX, 1374, 1.0, out)
        for n, line in enumerate(lines):
            f.put(line, CX, 1374 + (n - (len(lines) - 1) / 2) * 72, 1.0, o)

    def wheel(self, f: mf.Frame, t: float, cy: float, r: float, o: float, current: int = -1) -> None:
        for k, s in enumerate(self.small):
            a = -math.pi / 2 + k * math.pi / 6 + t * 0.12
            f.put(s, 540 + r * math.cos(a), cy + r * math.sin(a), 1.35 if k == current else 1.0, o * (1.0 if current < 0 or k == current else 0.45))

    # -- scenes
    def rashi(self, f: mf.Frame, i: int, key: str, t: float, begin: float, end: float, out: float) -> None:
        _, drop_at, gain_at = self.c[key]
        self.released(f, t, i, out)
        f.put(self.header, 540, 318, 1.0, out)
        s, o = mf.pop(t, begin + 0.08)
        self.wheel(f, t, 570, 205, o * out, i)
        breathe = 1 + 0.02 * math.sin(t * 2.6)
        f.put(self.disc, 540, 570, s * breathe, o * out)
        f.put(self.signs[i], 540, 570, s * breathe, o * out)
        fly = mf.clamp((t - gain_at + 0.15) / 1.5)
        s, o = mf.pop(t, drop_at - 0.1, 0.55)
        if o > 0 and fly < 0.3:
            y = 1080 + 9 * math.sin(t * 2) - 90 * fly
            fade = (1 - fly / 0.3) * out
            f.put(self.lant, CX, y, s, o * fade)
            f.put(self.drop, CX, y - 70, s, o * fade)
            f.put(self.bad[i], CX, y + 22, s, o * fade)
        if fly > 0:
            p = fly * fly * (3 - 2 * fly)
            hx, hy = self.homes[i]
            x = CX + (hx - CX) * p
            y = 1050 + (hy - 1050) * p
            f.put(self.lant_small, x, y, 1 + 3.4 * (1 - p), min(1.0, fly * 4) * out)
        s, o = mf.pop(t, begin + 0.25)
        f.put(self.names[i], 540, 850, s, o * out)
        if fly > 0:
            s, o = mf.pop(t, gain_at + 0.2, 0.6)
            f.put(self.lotus, CX, 1170, s, o * out)
            f.put(self.keep, CX, 956, 1.0, mf.ease((t - gain_at - 0.3) / 0.4) * out)
            f.put(self.good[i], CX, 1050, s * (1 + 0.02 * math.sin(t * 3)), o * out)
        for k in range(12):
            f.put(self.lit if k <= i else self.unlit, 540 + (k - 5.5) * 52, 1484, 1.0, out)

    def hook(self, f, t, key, begin, end, out):
        _, pick, last = self.c[key]
        spin = mf.ease((t - begin) / 0.6)
        self.wheel(f, t * 3, 870, 270, spin * out)
        f.put(self.disc_big, 540, 870, 0.72 + 0.015 * math.sin(t * 3), out)
        f.put(self.signs[int(t * 2.2) % 12], 540, 870, 1.3, out)
        f.put(self.q1, 540, 350, 1.0, out)  # on screen from the first frame
        s, o = mf.pop(t, begin + 0.35)
        f.put(self.q2, 540, 484, s, o * out)
        s, o = mf.pop(t, pick)
        f.put(self.pick, CX, 1180, s, o * out * (1 - mf.ease((t - last + 0.2) / 0.25)))
        s, o = mf.pop(t, last)
        f.put(self.wait, CX, 1180, s * (1 + 0.04 * math.sin(t * 6)), o * out)

    def secret_scene(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.released(f, t, 12, out)
        s, o = mf.pop(t, begin + 0.1, 0.6)
        f.put(self.disc_big, 540, 690, s * 0.9, o * out)
        f.put(self.lotus, 540, 710, s * 0.8, o * out)
        f.put(self.secret, 540, 390, s, o * out)
        s, o = mf.pop(t, b)
        f.put(self.s1, CX, 990, s, o * out)
        s, o = mf.pop(t, c, 0.55)
        f.put(self.s2, CX, 1140, s * (1 + 0.03 * math.sin(t * 4)), o * out)

    def turn(self, f, t, key, begin, end, out):
        self.released(f, t, 12, out)
        for k, ((a, b), at) in enumerate(zip(self.pairs, self.c[key], strict=True)):
            s, o = mf.pop(t, at)
            y = 380 + 300 * k
            f.put(a, CX, y, s, o * out)
            f.put(b, CX, y + 118, s, o * out)

    def one(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        s, o = mf.pop(t, b - 0.2)
        f.put(self.all12, 540, 360, s, o * out)
        self.wheel(f, t * 2, 760, 330, out)
        fly = mf.clamp((t - c - 0.7) / 1.0)
        s, o = mf.pop(t, b - 0.1)
        if fly < 1:
            y = 760 - 620 * fly * fly
            f.put(self.lant, 540, y, s * (1 - 0.5 * fly), o * (1 - fly) * out)
            f.put(self.cannot, 540, y + 20, s * (1 - 0.5 * fly), o * (1 - fly) * mf.ease((t - c + 0.2) / 0.3) * out)
        s, o = mf.pop(t, c + 1.2, 0.5)
        f.put(self.lotus, 540, 830, s, o * out)
        f.put(self.can, CX, 1080, s, o * out)

    def end_common(self, f, t, begin):
        self.released(f, t, 12)
        s, o = mf.pop(t, begin + 0.15, 0.6)
        f.put(self.disc_big, 540, 660, s, o)
        f.put(self.lotus, 540, 680, s * 0.85, o)

    def end_yt(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.end_common(f, t, begin)
        f.put(self.ask, CX, 360, 1.0, mf.ease((t - begin) / 0.4))
        s, o = mf.pop(t, b)
        f.put(self.cmt, CX, 955, s, o)
        s, o = mf.pop(t, b + 1.0)
        beat = 1 + 0.035 * math.sin(t * 7)
        f.put(self.button, CX, 1065, s * beat, o)
        f.put(self.press, CX + 48, 1067, s * beat, o)
        s, o = mf.pop(t, c, 0.55)
        f.put(self.bless, CX, 1205, s * 0.7, o)

    def end_meta(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.end_common(f, t, begin)
        f.put(self.bless, 540, 350, 0.85, mf.ease((t - begin) / 0.5))
        s, o = mf.pop(t, b)
        f.put(self.calm, CX, 1060, s, o)
        s, o = mf.pop(t, c)
        f.put(self.fplate, CX, 1190, s, o)
        f.put(self.follow, CX, 1190, s, o)

    def draw(self, t: float) -> mf.Frame:
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        last = n == len(self.keys) - 1
        out = 1.0 if last else mf.clamp((end - t) / 0.22)
        f = self.background(t)
        if key.startswith("r"):
            self.rashi(f, int(key[1:]), key, t, begin, end, out)
        else:
            {"hook": self.hook, "secret": self.secret_scene, "turn": self.turn, "one": self.one,
             "end_yt": self.end_yt, "end_meta": self.end_meta}[key](f, t, key, begin, end, out)
        self.subtitle(f, key, t, out)
        return f


def load(d: Path, end: str) -> tuple[Film, dict]:
    cues = json.loads((d / f"cues_{end}.json").read_text(encoding="utf-8"))
    return Film(cues), cues


def encode(film: Film, first: int, last: int, out: Path) -> None:
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p", str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    hidden: dict[str, float] = {}
    for i in range(first, last):
        f = film.draw(i / FPS)
        if i % 10 == 0:
            for line in mf.unsafe(f.boxes):
                hidden.setdefault(line, i / FPS)
        enc.stdin.write(f.img.data)
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg failed")
    for line, t in list(hidden.items())[:10]:
        print(f"check t={t:.2f}: {line}")


def render(d: Path) -> None:
    work = d / "work"
    work.mkdir(exist_ok=True)
    body = work / "body.mp4"
    cut = 0
    for end, name in (("yt", "letgo_youtube.mp4"), ("meta", "letgo_meta.mp4")):
        film, cues = load(d, end)
        split = round(film.edges[-2] * FPS)
        if not cut:
            cut = split
            encode(film, 0, cut, body)
        assert split == cut
        tail = work / f"tail_{end}.mp4"
        encode(film, cut, round(film.total * FPS), tail)
        (work / "list.txt").write_text(f"file '{body.resolve()}'\nfile '{tail.resolve()}'\n")
        mix = work / f"mix_{end}.wav"
        secret = cues["starts"][cues["keys"].index("secret")]
        bells = {"total": film.total, "remedy": [0, 0, secret], "close": [0, cues["starts"][-1]]}
        print(f"sound {mf.soundtrack(d / f'voice_{end}.wav', bells, mix, work):.1f} LUFS")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-i", str(mix),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest",
                        "-movflags", "+faststart", str(d / name)], check=True)
        print(name, round(film.total, 1), "s")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("timing", "stills", "render"))
    ap.add_argument("--dir", "--takes", dest="dir", required=True, type=Path)
    ap.add_argument("--end", default="yt")
    ap.add_argument("--at", default="1")
    a = ap.parse_args()
    if a.what == "timing":
        timing(a.dir)
    elif a.what == "render":
        render(a.dir)
    else:
        film, _ = load(a.dir, a.end)
        shots = []
        for x in a.at.split(","):
            key, _, share = x.partition(":")
            n = film.keys.index(key)
            t = film.edges[n] + float(share or 0.8) * (film.edges[n + 1] - film.edges[n])
            f = film.draw(t)
            for line in mf.unsafe(f.boxes):
                print(x, line)
            shots.append(Image.fromarray(f.img).resize((360, 640), Image.LANCZOS))
        sheet = Image.new("RGB", (360 * min(4, len(shots)), 640 * ((len(shots) + 3) // 4)))
        for k, s in enumerate(shots):
            sheet.paste(s, (360 * (k % 4), 640 * (k // 4)))
        sheet.save(a.dir / "sheet.jpg", quality=90)


if __name__ == "__main__":
    main()


def cover(out: Path) -> None:
    """the thumbnail: what it asks, the lantern and the twelve signs"""
    total = 20.0
    film = Film({"total": total, "keys": ["hook"], "starts": [0.0], "hook": [0, 1, 2]})
    f = mf.Frame(cv2.addWeighted(film.night, 0.45, film.dawn, 0.55, 0))
    for text, size, colours, y in (("మీ రాశి ప్రకారం", 108, mf.CREAM, 390), ("వదిలేయాల్సింది", 150, mf.GOLD, 545),
                                   ("ఏంటి?", 180, WHITE, 730)):
        f.put(mf.words(text, size, colours, 900), 540, y)
    f.put(film.lant, 540, 1120, 0.95)
    f.put(mf.words("?", 190, mf.CREAM, 300), 540, 1125)
    film.wheel(f, 0.0, 1150, 325, 1.0)
    Image.fromarray(f.img).save(out, quality=92)
