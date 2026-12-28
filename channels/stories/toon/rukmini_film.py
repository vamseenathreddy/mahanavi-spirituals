"""Rukmini's love letter to Sri Krishna (Bhagavata Purana 10.52-54) made from our own painted pictures (owner,
2026-12-28): figures cut out (assets/images/cutouts) and moved over living backgrounds, with a glass heart that beats in time with a heartbeat sound. A preview only: nothing here posts anything.

  python3 -m channels.stories.toon.rukmini_film --dir out/rukmini --end meta --out out/rukmini/Rukmini_Premalekha.mp4
"""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from scipy.signal import resample_poly

from channels.stories.rasi_pelli_film import glass_heart, heart, mf
from channels.stories.toon import after_film as af
from channels.stories.toon import trance
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.film import clamp, ease

cairo = mf.cairo
WHITE, YELLOW, GOLD_T = vf.WHITE, vf.YELLOW, vf.GOLD_T
PINK = (255, 190, 215)
TAU = math.tau
# seconds between heartbeats in the scenes where the heart is heard
BEATS = {"hook": 0.85, "letter1": 1.05, "letter2": 1.0, "wait": 0.56, "moral": 1.0, "end_meta": 0.85}


CUT = Path(__file__).resolve().parents[3] / "assets" / "images" / "cutouts"
H, WIDE = 1920, 1080


# ------------------------------------------------ the pictures
@lru_cache(maxsize=None)
def backdrop(name: str) -> np.ndarray:
    """a painting that fills the screen, a little larger than it so that the camera can drift"""
    a = cv2.imread(str(CUT / f"bg_{name}.jpg"))
    k = max(1160 / a.shape[1], 2060 / a.shape[0])
    a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    y, x = (a.shape[0] - 2060) // 2, (a.shape[1] - 1160) // 2
    return a[y:y + 2060, x:x + 1160]


def scenery(name: str, t: float, k: float, *, water: int = 0, dim: float = 1.0, tint=None, pan: float = 0.0,
            blur: float = 0.0) -> np.ndarray:
    """the background: the camera drifts in, water ripples, the colours breathe"""
    a = backdrop(name)
    z = 1.0 + 0.07 * k
    m = np.float32([[z, 0, WIDE / 2 - z * (580 + pan) + 8 * math.sin(t * 0.4)], [0, z, H / 2 - z * 1030]])
    image = cv2.warpAffine(a, m, (WIDE, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if water:
        part = image[water:].copy()
        ys, xs = np.mgrid[0:part.shape[0], 0:WIDE].astype(np.float32)
        xs += 5.0 * np.sin(ys * 0.11 + t * 3.1) + 2.5 * np.sin(ys * 0.029 - t * 1.7)
        ys += 2.0 * np.sin(xs * 0.021 + t * 2.3)
        image[water:] = cv2.remap(part, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if blur:
        small = cv2.resize(image, (270, 480), interpolation=cv2.INTER_AREA)
        image = cv2.resize(cv2.GaussianBlur(small, (0, 0), blur), (WIDE, H), interpolation=cv2.INTER_LINEAR)
    level = dim * (1.0 + 0.04 * math.sin(t * 1.6))
    image = cv2.convertScaleAbs(image, alpha=level, beta=0)
    if tint is not None:
        image = cv2.addWeighted(image, 0.68, np.full_like(image, tint[::-1]), 0.32, 0)
    return image


@lru_cache(maxsize=None)
def figure(name: str, height: int, flip: bool = False) -> np.ndarray:
    a = cv2.imread(str(CUT / f"{name}.png"), cv2.IMREAD_UNCHANGED)
    k = height / a.shape[0]
    a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    if flip:
        a = a[:, ::-1]
    a = a.astype(np.float32)
    if name != "horses":  # no hard line where the painting was cut off at the bottom
        rows = a.shape[0] // 5 if name == "rukmini_face" else max(8, a.shape[0] // 25)
        a[-rows:, :, 3] *= np.linspace(1, 0, rows)[:, None]
    a[..., :3] *= a[..., 3:] / 255.0
    return cv2.copyMakeBorder(a.astype(np.uint8), 40, 4, 60, 60, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))


def actor(image, t: float, name: str, x: float, feet: float, height: int, *, flip: bool = False, sway: float = 1.0,
          ripple: float = 3.0, bob: float = 0.0, lean: float = 0.0, glow=None, shade=None, fade: float = 1.0,
          phase: float = 0.0) -> None:
    """a cut-out figure that breathes and sways, its cloth and hair stirring in the wind"""
    a = figure(name, int(height), flip)
    h, w = a.shape[:2]
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    up = 1.0 - ys / h  # 0 at the feet, 1 at the crown
    xs -= sway * 10.0 * math.sin(t * 1.5 + phase) * up**1.6 + lean * up
    xs -= ripple * np.sin(ys * 0.035 - t * 4.2 + phase) * np.clip(np.abs(xs - w / 2) / (w / 2), 0, 1) * np.clip(1 - up, 0, 1)
    ys += up * h * 0.007 * math.sin(t * 2.1 + phase)  # breathing
    a = cv2.remap(a, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    x0, y0 = int(x - w / 2), int(feet - h + bob)
    left, top, right, low = max(0, x0), max(0, y0), min(WIDE, x0 + w), min(H, y0 + h)
    if right <= left or low <= top or fade <= 0:
        return
    patch = a[top - y0:low - y0, left - x0:right - x0].astype(np.float32) * fade
    under = image[top:low, left:right].astype(np.float32)
    alpha = patch[..., 3:] / 255.0
    if glow is not None:  # light around the figure
        small = cv2.resize(a[..., 3], (w // 4, h // 4), interpolation=cv2.INTER_AREA)
        halo = cv2.resize(cv2.GaussianBlur(cv2.dilate(small, np.ones((5, 5), np.uint8)), (0, 0), 6), (w, h))
        halo = halo[top - y0:low - y0, left - x0:right - x0, None].astype(np.float32) / 255.0
        under += halo * np.array(glow[::-1], np.float32) * (0.62 + 0.14 * math.sin(t * 2.4)) * fade
    colour = patch[..., :3]
    if shade is not None:  # a shadow of a person: who it is stays unseen
        colour = np.array(shade[::-1], np.float32) * alpha + colour * 0.10
    image[top:low, left:right] = np.clip(colour + under * (1 - alpha), 0, 255).astype(np.uint8)


def drifting(image, t: float, colours, n: int = 26, fall: float = 120.0, size: float = 13.0) -> None:
    """petals and sparks on the wind"""
    for i in range(n):
        x = int((i * 211 + 46 * math.sin(t * 1.1 + i)) % WIDE)
        y = int((i * 331 + t * fall * (1 + 0.12 * (i % 4))) % (H + 80)) - 40
        turn = (t * 80 + i * 47) % 360
        cv2.ellipse(image, (x, y), (int(size), max(2, int(size * 0.45 * abs(math.sin(t * 2 + i))))), turn, 0, 360,
                    colours[i % len(colours)][::-1], -1, cv2.LINE_AA)


def twinkle(image, t: float, n: int = 22, low: int = 900) -> None:
    for i in range(n):
        k = max(0.0, math.sin(t * 2.7 + i * 1.9)) ** 3
        if k < 0.05:
            continue
        x, y = (i * 397 + 53) % WIDE, (i * 211 + 97) % low
        r = int(4 + 15 * k)
        for a, b in (((x - r, y), (x + r, y)), ((x, y - r), (x, y + r))):
            cv2.line(image, a, b, (225, 245, 255), 2, cv2.LINE_AA)
        cv2.circle(image, (x, y), max(2, r // 4), (255, 255, 255), -1, cv2.LINE_AA)


PETALS = ((255, 96, 140), (255, 170, 60), (255, 210, 90))
GOLDLIGHT, ROSE, BLUE = (255, 196, 90), (255, 110, 170), (110, 180, 255)


def pulse(u: float, period: float) -> float:
    ph = u % period
    return 1.0 + 0.15 * math.exp(-((ph - 0.06) / 0.07) ** 2) + 0.09 * math.exp(-((ph - 0.34) / 0.08) ** 2)


def paint_on(image: np.ndarray, x: int, y: int, w: int, h: int, draw) -> None:
    """draw with cairo on a clear patch, then lay the patch over the picture at (x, y)"""
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    draw(cairo.Context(surface))
    surface.flush()
    patch = np.frombuffer(surface.get_data(), np.uint8).reshape(h, surface.get_stride() // 4, 4)[:, :w]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(image.shape[1], x + w), min(image.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    patch = patch[y0 - y:y1 - y, x0 - x:x1 - x]
    under = image[y0:y1, x0:x1]
    keep = 255 - patch[..., 3:4].astype(np.uint16)
    under[:] = np.clip(patch[..., :3] + (under * keep + 127) // 255, 0, 255).astype(np.uint8)


def beating_heart(image, t: float, u: float, period: float, cx: int, cy: int, k: float) -> None:
    size = int(620 * k)

    def draw(c):
        m = size / 2
        ph = u % period
        for lag in (0.0, 0.28):  # a ring goes out on each beat
            age = (ph - lag) % period
            if age < 0.6:
                c.arc(m, m, (110 + 300 * age) * k, 0, TAU)
                c.set_source_rgba(1, 0.75, 0.88, 0.55 * (1 - age / 0.6))
                c.set_line_width(7 * k)
                c.stroke()
        glass_heart(c, m, m + 20 * k, k * pulse(u, period), t)

    paint_on(image, cx - size // 2, cy - size // 2, size, size, draw)


def rising_hearts(image, t: float, n: int = 14, strength: float = 0.8) -> None:
    for i in range(n):
        speed, col = 70 + 9 * (i % 5), 60 + (i * 397) % 960
        y = int(1980 - (t * speed + i * 173) % 2100)
        x = int(col + 34 * math.sin(t * 1.3 + i))
        k = 0.11 + 0.05 * (i % 3)
        colour = ((1.0, 0.35, 0.55), (1.0, 0.62, 0.78), (1.0, 0.80, 0.36))[i % 3]

        def draw(c, k=k, colour=colour):
            heart(c, 40, 46, k)
            c.set_source_rgba(*colour, strength)
            c.fill()

        paint_on(image, x - 40, y - 46, 80, 92, draw)


def dream(t: float, top, low, spot) -> np.ndarray:
    """a rich colour wash with slow soft lights"""
    ramp = np.linspace(0, 1, 1920, dtype=np.float32)[:, None, None]
    image = np.empty((1920, 1080, 3), np.uint8)
    image[:] = (np.array(top[::-1], np.float32) * (1 - ramp) + np.array(low[::-1], np.float32) * ramp).astype(np.uint8)
    small = np.zeros((480, 270, 3), np.uint8)
    for i in range(16):
        x = int((i * 71 + 26 * math.sin(t * 0.5 + i)) % 270)
        y = int((i * 131 - t * (5 + i % 4)) % 480)
        level = 0.22 + 0.14 * math.sin(t * 1.4 + i * 2)
        cv2.circle(small, (x, y), 7 + (i * 5) % 17, [int(c * level) for c in spot[::-1]], -1, cv2.LINE_AA)
    small = cv2.GaussianBlur(small, (0, 0), 3.0)
    return cv2.add(image, cv2.resize(small, (1080, 1920), interpolation=cv2.INTER_LINEAR))


def parchment(image: np.ndarray) -> None:
    def draw(c):
        def box(x, y, w, h, r):
            c.new_path()
            c.arc(x + w - r, y + r, r, -TAU / 4, 0)
            c.arc(x + w - r, y + h - r, r, 0, TAU / 4)
            c.arc(x + r, y + h - r, r, TAU / 4, TAU / 2)
            c.arc(x + r, y + r, r, TAU / 2, TAU * 3 / 4)
            c.close_path()

        box(20, 40, 862, 880, 34)
        g = cairo.LinearGradient(0, 40, 0, 920)
        g.add_color_stop_rgb(0, 1.0, 0.95, 0.80)
        g.add_color_stop_rgb(1, 0.98, 0.84, 0.62)
        c.set_source(g)
        c.fill_preserve()
        c.set_source_rgb(0.85, 0.60, 0.18)
        c.set_line_width(10)
        c.stroke()
        for y in (6, 872):  # the rollers of the scroll
            box(0, y, 902, 66, 33)
            g = cairo.LinearGradient(0, y, 0, y + 66)
            g.add_color_stop_rgb(0, 0.98, 0.80, 0.36)
            g.add_color_stop_rgb(1, 0.55, 0.30, 0.08)
            c.set_source(g)
            c.fill()

    paint_on(image, 61, 440, 902, 940, draw)


def ink(lines) -> vf.Overlay:
    """writing on the scroll: (words, y, size, colour)"""
    def paint(d):
        for text, y, size, colour in lines:
            vf.stroked(d, (512, y), text, size, colour, 780, edge=(255, 244, 214))

    return vf.layer(paint)


INK_RED, INK_DARK = (150, 16, 50), (64, 22, 40)


def chariot_body(image, x: float, y: float) -> None:
    """the golden front of the chariot, with its red panel and pillars"""
    x, y = int(x), int(y)
    body = np.array([(x - 430, y), (x + 430, y), (x + 370, y + 230), (x - 370, y + 230)], np.int32)
    cv2.fillPoly(image, [body], (30, 24, 168), cv2.LINE_AA)
    cv2.polylines(image, [body], True, (60, 196, 250), 14, cv2.LINE_AA)
    for dx in range(-320, 321, 160):
        cv2.circle(image, (x + dx, y + 112), 46, (50, 180, 245), 8, cv2.LINE_AA)
        cv2.circle(image, (x + dx, y + 112), 15, (150, 240, 255), -1, cv2.LINE_AA)
    cv2.line(image, (x - 445, y), (x + 445, y), (130, 232, 255), 20, cv2.LINE_AA)


def wheel_at(image, x: float, y: float, r: int, turn: float) -> None:
    c = (int(x), int(y))
    cv2.circle(image, c, r, (20, 110, 190), 30, cv2.LINE_AA)
    cv2.circle(image, c, r, (110, 222, 255), 10, cv2.LINE_AA)
    for i in range(10):
        a = turn + i * math.tau / 10
        cv2.line(image, c, (int(x + r * math.cos(a)), int(y + r * math.sin(a))), (60, 190, 245), 10, cv2.LINE_AA)
    cv2.circle(image, c, r // 5, (30, 24, 168), -1, cv2.LINE_AA)
    cv2.circle(image, c, r // 5, (130, 232, 255), 7, cv2.LINE_AA)


class Film(vf.Film):
    def __init__(self, voice: np.ndarray, rate: int, cues: dict, ss: float = 1.5):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        self.order = tuple(cues["order"])
        self.cuts = [0.0] + [s - 0.2 for s in cues["starts"][1:]] + [self.length]
        self.words: list = []
        self.texts()

    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title
        say("hook", 0.0, None, vf.caption("శ్రీకృష్ణుడికి వచ్చిన\nప్రేమలేఖ!", 96, YELLOW, 420), 0.0)
        chain("hook", [(0.0, "ఆ లేఖలో\nఏముంది?", 112, WHITE), (m("hook", 1) - 0.1, "రాసింది ఎవరు?", 112, PINK),
                       (m("hook", 2) - 0.1, "పెళ్ళికి ముందు రోజు\nఏం జరిగింది?", 84, WHITE), (m("hook", 3) - 0.1, "చివరి వరకు\nచూడండి!", 112, YELLOW)])
        say("princess", 0.0, None, title("విదర్భ రాకుమారి"))
        chain("princess", [(0.0, "భీష్మకుడి కుమార్తె", 92, WHITE), (m("princess", 0) - 0.1, "రుక్మిణి", 150, YELLOW),
                           (m("princess", 1) - 0.1, "కృష్ణుడిని\nఎప్పుడూ చూడలేదు!", 92, WHITE),
                           (m("princess", 2) - 0.1, "గుణాలు విని\nమనసిచ్చింది", 100, PINK)])
        say("twist", 0.0, None, title("మొదటి మలుపు!"))
        chain("twist", [(m("twist", 1) - 0.1, "అన్న రుక్మి\nఒప్పుకోలేదు!", 108, WHITE),
                        (m("twist", 2) - 0.1, "శిశుపాలుడితో\nపెళ్ళి ఖాయం!", 108, YELLOW)])
        say("send", 0.0, None, title("రహస్య సందేశం"))
        chain("send", [(0.0, "ఏడుస్తూ\nకూర్చోలేదు!", 108, YELLOW), (m("send", 1) - 0.1, "నమ్మకమైన\nబ్రాహ్మణుడు", 100, WHITE),
                       (m("send", 2) - 0.1, "ద్వారకకు\nప్రేమలేఖ!", 112, PINK)])

        head = ink([("రుక్మిణి ప్రేమలేఖ", 560, 76, INK_RED)])
        for name in ("letter1", "letter2"):
            say(name, 0.0, None, head, 0.0)
        say("letter1", 0.0, None, title("లేఖలో ఏముంది?"))
        say("letter1", m("letter1", 1) - 0.1, None, ink([("ఓ భువన సుందరా!", 710, 90, INK_RED)]), 0.3)
        say("letter1", m("letter1", 2) - 0.1, None, ink([("మీ గుణాలు", 870, 74, INK_DARK), ("విన్నప్పటి నుంచి,", 975, 74, INK_DARK)]), 0.3)
        say("letter1", m("letter1", 3) - 0.1, None, ink([("నా మనసు మీ మీదే", 1140, 78, INK_RED), ("నిలిచిపోయింది.", 1250, 78, INK_RED)]), 0.3)
        say("letter2", 0.0, None, title("ఆమె కోరిక"))
        say("letter2", m("letter2", 0) - 0.1, None, ink([("సింహానికి చెందవలసినది", 690, 66, INK_DARK),
                                                       ("నక్కకు దక్కనివ్వకండి!", 785, 70, INK_RED)]), 0.3)
        say("letter2", m("letter2", 1) - 0.1, None, ink([("పెళ్ళికి ముందు రోజు", 935, 70, INK_DARK),
                                                       ("గౌరీదేవి గుడికి వస్తాను.", 1030, 66, INK_DARK)]), 0.3)
        say("letter2", m("letter2", 2) - 0.1, None, ink([("అక్కడి నుంచి", 1180, 80, INK_RED), ("నన్ను తీసుకెళ్ళండి!", 1285, 80, INK_RED)]), 0.3)

        say("krishna", 0.0, None, title("ద్వారకలో"))
        chain("krishna", [(0.0, "లేఖ విన్న\nకృష్ణుడు...", 100, WHITE), (m("krishna", 1) - 0.1, "నాకూ రాత్రి\nనిద్ర పట్టడం లేదు!", 96, PINK),
                          (m("krishna", 2) - 0.1, "వెంటనే\nరథం ఎక్కాడు!", 112, YELLOW)])
        say("wait", 0.0, None, title("ఉత్కంఠ!"))
        chain("wait", [(0.0, "రుక్మిణి గుండె\nవేగంగా...", 100, PINK), (m("wait", 1) - 0.1, "రేపే పెళ్ళి!", 130, WHITE),
                       (m("wait", 2) - 0.1, "బ్రాహ్మణుడు\nఇంకా రాలేదు", 100, WHITE), (m("wait", 3) - 0.1, "కృష్ణుడు\nవస్తాడా?", 130, YELLOW)])
        say("news", 0.0, None, title("శుభవార్త"))
        chain("news", [(0.0, "ఎడమ కన్ను\nఅదిరింది", 100, WHITE), (m("news", 1) - 0.1, "శుభశకునం!", 130, YELLOW),
                       (m("news", 2) - 0.1, "బ్రాహ్మణుడు\nవచ్చాడు", 100, WHITE), (m("news", 3) - 0.1, "కృష్ణుడు\nవచ్చేశాడు!", 120, YELLOW)])
        say("rescue", 0.0, None, title("గౌరీ గుడి వద్ద"))
        chain("rescue", [(0.0, "గౌరీ పూజ\nముగిసింది", 100, WHITE), (m("rescue", 1) - 0.1, "రాజులందరూ\nచూస్తుండగానే...", 92, WHITE),
                         (m("rescue", 2) - 0.1, "రథం ఎక్కించుకుని\nసాగిపోయాడు!", 92, YELLOW)])
        say("fight", 0.0, None, title("అసలు మలుపు!"))
        chain("fight", [(0.0, "రుక్మి\nవెంటపడ్డాడు", 108, WHITE), (m("fight", 1) - 0.1, "కృష్ణుడు\nకత్తి ఎత్తాడు!", 108, WHITE),
                        (m("fight", 2) - 0.1, "బాధపెట్టిన\nఅన్న కోసమే...", 100, PINK), (m("fight", 3) - 0.1, "రుక్మిణి\nప్రాణభిక్ష వేడింది!", 92, YELLOW)])
        say("wedding", 0.0, None, title("శుభం!"))
        say("wedding", 0.0, None, vf.caption("రుక్మిణీ కృష్ణుల\nకల్యాణం", 108, YELLOW))
        say("moral", 0.0, None, title("కథలోని నీతి"))
        say("moral", m("moral", 0) - 0.1, None, vf.caption("నిజమైన ప్రేమకు", 92, PINK, 1040))
        for i, (word, y) in enumerate((("నమ్మకం", 1170), ("ధైర్యం", 1290), ("క్షమించే మనసు", 1410)), start=1):
            say("moral", m("moral", i) - 0.1, None, vf.caption(word, 104, YELLOW if i < 3 else WHITE, y))
        say("source", 0.0, None, self.source_card(), 0.25)
        say("end_meta", 0.0, None, title("ప్రేమతో చెప్పండి"))
        say("end_meta", 0.0, m("end_meta", 2) - 0.1, vf.caption("ఇలాంటి పురాణ\nప్రేమకథల కోసం", 96, WHITE))
        say("end_meta", m("end_meta", 1) - 0.1, m("end_meta", 2) - 0.1, vf.caption("ఫాలో అవ్వండి", 120, YELLOW, 1130))
        say("end_meta", m("end_meta", 2) - 0.1, None, vf.caption("జై శ్రీకృష్ణ!", 165, YELLOW, 1330))

    def source_card(self):
        def paint(d):
            d.rounded_rectangle([60, 520, 932, 1330], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
            for text, y, size, colour in (("ఆధారం", 640, 110, YELLOW), ("శ్రీమద్భాగవతం", 830, 92, WHITE),
                                          ("10వ స్కంధం", 960, 76, GOLD_T), ("52, 53, 54 అధ్యాయాలు", 1100, 62, WHITE),
                                          ("రుక్మిణీ కల్యాణ ఘట్టం", 1230, 54, GOLD_T)):
                vf.stroked(d, (496, y), text, size, colour, 810)
            d.line([(130, 1030), (862, 1030)], fill=GOLD_T, width=4)

        return vf.layer(paint)

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.order)) if t >= self.cuts[i] - 1e-6)
        name = self.order[k]
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        image = getattr(self, f"shot_{name}")(t, u, d)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        hsv[..., 1] = cv2.LUT(hsv[..., 1], np.clip(np.arange(256) * 1.12, 0, 255).astype(np.uint8))
        image = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        for start, end, words, fade in self.words:
            if start <= t < end:
                words.over(image, ease((t - start) / fade) if fade else 1.0)
        if k and u < 0.16:  # a flash of light across each cut
            image = cv2.addWeighted(image, 1.0, np.full_like(image, 255), 0.55 * (1 - u / 0.16), 0)
        return image

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        image = scenery("sunset", t, u / d, dim=0.62, tint=(150, 20, 110), water=1350, blur=1.0)
        actor(image, t, "rukmini_face", 500, 1650, int(1060 + 60 * ease(u / d)), glow=ROSE, sway=0.7, ripple=2.0)
        beating_heart(image, t, u, BEATS["hook"], 870, 700, 0.78)
        rising_hearts(image, t)
        twinkle(image, t)
        return image

    def shot_princess(self, t, u, d):
        k = ease(u / d)
        image = scenery("palace", t, k, water=1380)
        actor(image, t, "rukmini", 540 - 30 * k, 1680, int(1120 + 90 * k), glow=GOLDLIGHT)
        drifting(image, t, PETALS)
        if u > self.mark("princess", 2) - 0.2:
            rising_hearts(image, t, 16)
        twinkle(image, t)
        return image

    def shot_twist(self, t, u, d):
        fixed = self.mark("twist", 2)
        image = scenery("palace", t, u / d, tint=(140, 8, 20), dim=0.8, water=1380)
        come = ease((u - 0.1) / 0.8)
        actor(image, t, "warrior", 230 - 260 * (1 - come), 1700, 1150, flip=False, shade=(46, 4, 14), glow=(255, 40, 30), sway=0.5)
        if u > fixed - 0.2:
            k = ease((u - fixed + 0.2) / 0.6)
            actor(image, t, "king", 880 + 300 * (1 - k), 1330, 700, flip=True, shade=(30, 0, 44), glow=(190, 60, 255), sway=0.6)
        actor(image, t, "rukmini", 690, 1780, 900, glow=ROSE, sway=1.6, phase=2.0)
        drifting(image, t, ((255, 60, 40), (255, 140, 40)), 30, -140.0, 6)
        return image

    def shot_send(self, t, u, d):
        go = self.mark("send", 2)
        walk = ease((u - go + 0.2) / max(0.8, d - go))
        image = scenery("sunset", t, u / d, water=1250, pan=60 * walk)
        actor(image, t, "rukmini", 300, 1700, 1060, glow=ROSE)
        step = abs(math.sin(u * 6.0)) * 16 * (walk > 0.02)
        actor(image, t, "brahmin", 790 + 420 * walk, 1710 - 60 * walk, int(1040 - 170 * walk), sway=0.6, bob=-step)
        if go - 0.4 < u:  # the letter passes from her hand to him
            k = ease((u - go + 0.4) / 0.9)
            x, y = int(420 + 340 * k + 420 * walk), int(1070 - 150 * math.sin(math.pi * k))
            beating_heart(image, t, u, 0.8, x, y, 0.28)
        drifting(image, t, PETALS, 16)
        return image

    def letter(self, t, u, d, name):
        image = scenery("temple", t, u / d, dim=0.55, tint=(110, 20, 130), blur=2.2)
        twinkle(image, t, 30, 1900)
        parchment(image)
        rising_hearts(image, t, 10, 0.55)
        beating_heart(image, t, u, BEATS[name], 540, 1500, 0.50)
        return image

    def shot_letter1(self, t, u, d):
        return self.letter(t, u, d, "letter1")

    def shot_letter2(self, t, u, d):
        return self.letter(t, u, d, "letter2")

    def shot_krishna(self, t, u, d):
        ride = self.mark("krishna", 2)
        if u < ride - 0.2:
            image = scenery("temple", t, u / ride, water=1300, dim=0.78, tint=(30, 30, 140))
            actor(image, t, "kr_flute", 540, 1780, int(1180 + 60 * ease(u / ride)), glow=BLUE, sway=1.3)
            twinkle(image, t)
            if u > self.mark("krishna", 1) - 0.2:
                rising_hearts(image, t, 14)
            return image
        return self.chariot(t, u - ride + 0.2, d - ride, bride=False)

    def chariot(self, t, v, span, bride: bool):
        image = scenery("sunset", t, v / max(1.0, span), pan=-60 + 120 * ease(v / max(1.0, span)))
        come = ease(v / 0.9)
        x = 540 + 700 * (1 - come)
        jolt = 12 * abs(math.sin(t * 9.0))
        if bride:
            actor(image, t, "rukmini", x + 190, 1560, 880, glow=ROSE, bob=-jolt * 0.6, ripple=8.0, lean=-18)
        actor(image, t, "kr_stand", x - (170 if bride else 0), 1540, 960 if bride else 1040, glow=GOLDLIGHT,
              bob=-jolt * 0.6, ripple=8.0, lean=-18)
        chariot_body(image, x, 1430 - jolt * 0.6)
        actor(image, t, "horses", x, 1800, 520, bob=-jolt, sway=0.3, ripple=6.0)
        for side in (-1, 1):
            wheel_at(image, x + side * 430, 1650 - jolt * 0.4, 150, t * 9)
        dust = image.copy()
        for i in range(34):  # dust thrown up behind the hooves
            age = (t * 1.6 + i * 0.137) % 1.0
            cv2.circle(dust, (int(x - 300 + (i * 97) % 600 + 260 * age), int(1800 - 130 * age + (i % 5) * 18)),
                       int(10 + 34 * age), (130, 200, 250), -1, cv2.LINE_AA)
        image = cv2.addWeighted(dust, 0.35, image, 0.65, 0)
        for i in range(12):  # the wind of speed
            y, sx = 500 + (i * 173) % 1100, int((i * 307 + t * 2100) % 1500) - 300
            cv2.line(image, (sx, y), (sx + 170, y), (220, 244, 255), 3, cv2.LINE_AA)
        drifting(image, t, PETALS, 18, 180.0)
        return image

    def shot_wait(self, t, u, d):
        image = scenery("temple", t, u / d, water=1300, dim=0.6, tint=(40, 16, 110))
        pace = 46 * math.sin(u * 1.7)
        actor(image, t, "rukmini_face", 500 + pace, 1660, int(1080 + 100 * ease(u / d)), glow=BLUE, sway=1.4)
        beating_heart(image, t, u, BEATS["wait"], 860, 610, 0.62)
        twinkle(image, t)
        return image

    def shot_news(self, t, u, d):
        came = self.mark("news", 2)
        image = scenery("palace", t, u / d, water=1380, dim=1.08)
        happy = u > came - 0.2
        come = ease((u - came + 0.2) / 0.9)
        actor(image, t, "rukmini", 540 - 210 * come, 1700, 1120, glow=GOLDLIGHT, bob=-12 * abs(math.sin(t * 5)) * happy)
        if happy:
            actor(image, t, "brahmin", 820 + 460 * (1 - come), 1710, 1040, sway=0.6, bob=-14 * abs(math.sin(u * 6)) * (come < 0.95))
            drifting(image, t, PETALS, 34, 220.0)
        twinkle(image, t)
        return image

    def shot_rescue(self, t, u, d):
        watch, ride = self.mark("rescue", 1), self.mark("rescue", 2)
        if u < ride - 0.2:
            image = scenery("gopuram", t, u / ride, dim=1.05)
            if u > watch - 0.2:
                k = ease((u - watch + 0.2) / 0.8)
                for i, (name, x, flip) in enumerate((("warrior", 110, False), ("warrior", 970, True))):
                    actor(image, t, name, x, 1560, int(760 * (0.9 + 0.1 * k)), flip=flip, shade=(50, 10, 40),
                          glow=(255, 120, 40), fade=k, phase=i * 2.0)
            actor(image, t, "rukmini", 540, 1720, 1080, glow=GOLDLIGHT)
            drifting(image, t, PETALS, 20)
            return image
        return self.chariot(t, u - ride + 0.2, d - ride, bride=True)

    def shot_fight(self, t, u, d):
        sword, plead = self.mark("fight", 1), self.mark("fight", 2)
        calm = u > plead - 0.2
        image = scenery("sunset" if calm else "gopuram", t, u / d, tint=None if calm else (150, 20, 10), dim=1.0 if calm else 0.8)
        shake = 0 if calm or u < sword - 0.2 else 14 * math.sin(t * 40) * max(0.0, 1 - (u - sword) / 0.7)
        actor(image, t, "kr_stand", 260 + shake, 1700, 1110, glow=GOLDLIGHT)
        if u < sword - 0.2:
            actor(image, t, "warrior", 860 + 320 * (1 - ease(u / sword)), 1700, 1100, flip=True, shade=(46, 4, 14), glow=(255, 40, 30))
        else:
            actor(image, t, "king", 830 + shake, 1720, 800, flip=True, glow=None, sway=0.4, fade=1.0)
        if calm:
            k = ease((u - plead + 0.2) / 0.8)
            actor(image, t, "rukmini", 560, 1880 + 260 * (1 - k), 900, glow=ROSE, fade=k, lean=-40)
            rising_hearts(image, t, 10)
        else:
            drifting(image, t, ((255, 80, 30), (255, 180, 60)), 34, -200.0, 6)
        return image

    def shot_wedding(self, t, u, d):
        k = ease(u / d)
        image = scenery("palace", t, k, water=1380, dim=1.1, tint=(255, 120, 60))
        actor(image, t, "kr_stand", 330 + 40 * k, 1700, 1140, glow=GOLDLIGHT)
        actor(image, t, "rukmini", 760 - 40 * k, 1710, 1070, glow=ROSE, phase=1.6)
        for x0 in (-40, 1120):  # strings of marigold
            for i in range(30):
                x = int(x0 + (1 if x0 < 0 else -1) * (i * 4 + 70) + 10 * math.sin(t * 1.8 + i * 0.3))
                cv2.circle(image, (x, 260 + i * 46), 24, (0, 150 + 70 * (i % 2), 250), -1, cv2.LINE_AA)
        drifting(image, t, PETALS, 46, 240.0, 16)
        rising_hearts(image, t, 14)
        return image

    def shot_moral(self, t, u, d):
        image = scenery("temple", t, u / d, dim=0.5, tint=(30, 50, 150), water=1300)
        actor(image, t, "couple", 540, 1900, 900, glow=ROSE, sway=0.6)
        beating_heart(image, t, u, BEATS["moral"], 540, 640, 0.85)
        twinkle(image, t, 30, 900)
        return image

    def shot_source(self, t, u, d):
        image = scenery("temple", t, u / d, water=1300, dim=0.8)
        actor(image, t, "kr_flute", 540, 1900, 1100, glow=BLUE)
        drifting(image, t, PETALS, 18)
        return image

    def shot_end_meta(self, t, u, d):
        image = scenery("sunset", t, u / d, water=1250)
        actor(image, t, "kr_stand", 320, 1720, 1100, glow=GOLDLIGHT)
        actor(image, t, "rukmini", 770, 1730, 1030, glow=ROSE, phase=1.6)
        beating_heart(image, t, u, BEATS["end_meta"], 540, 470, 0.45)
        drifting(image, t, PETALS, 22)
        rising_hearts(image, t, 14)
        return image


def score(film: Film, seconds: float) -> np.ndarray:
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p, theme, lift = trance.Part, trance.THEME, trance.LIFT
    parts = [
        p(0.0, cut("princess"), ("Dm",), pad=1.0, bright=(0.15, 0.55), arp=0.3, step=2),
        p(cut("princess"), cut("twist"), bright, pad=1.1, bright=(0.45, 0.65), arp=0.45, step=2, tune=theme, lead=0.4),
        p(cut("twist"), cut("send"), dark, pad=1.0, bright=(0.2, 0.7), arp=0.55, bass=0.6, kick=0.7, beat="half"),
        p(cut("send"), cut("letter1"), minor, pad=1.1, bright=(0.3, 0.55), arp=0.4),
        p(cut("letter1"), cut("krishna"), bright, pad=1.2, bright=(0.3, 0.55), arp=0.3, step=2, tune=lift, lead=0.35),
        p(cut("krishna"), cut("wait"), bright, pad=1.1, bright=(0.4, 0.7), arp=0.5, bass=0.4, tune=theme, lead=0.3),
        p(cut("wait"), cut("news"), dark, pad=0.9, bright=(0.15, 0.7), arp=0.5, bass=0.5, beat="build"),
        p(cut("news"), cut("rescue"), bright, pad=0.9, bright=(0.45, 0.75), arp=0.7, bass=0.5),
        p(cut("rescue"), cut("fight"), bright, pad=0.7, bright=(0.5, 0.8), arp=0.8, bass=0.7, kick=0.8, hats=0.5),
        p(cut("fight"), cut("wedding"), dark, pad=1.0, bright=(0.25, 0.65), arp=0.55, bass=0.6, kick=0.6, beat="half"),
        p(cut("wedding"), cut("moral"), bright, pad=1.1, bright=(0.55, 0.85), arp=0.75, bass=0.6, kick=0.6, hats=0.4, tune=theme, lead=0.4),
        p(cut("moral"), cut("end_meta"), bright, pad=1.2, bright=(0.3, 0.5), arp=0.3, step=2),
        p(cut("end_meta"), seconds, ("D",), pad=1.3, bright=(0.7, 1.0), arp=0.7, bass=0.6, beat="half"),
    ]
    hits = [("impact", 0.02, 0.6), ("swell", cut("princess"), 1.4), ("crash", cut("twist"), 0.5), ("swell", cut("letter1"), 1.4),
            ("impact", cut("wait"), 0.5), ("swell", cut("rescue"), 1.6), ("impact", cut("fight"), 0.6), ("crash", cut("wedding"), 0.6)]
    return trance.render(seconds, parts, hits)


def thump(rate: int, pitch: float) -> np.ndarray:
    """one beat of a heart, pitched high enough for a phone speaker to carry"""
    x = np.arange(int(0.24 * rate)) / rate
    phase = TAU * pitch * (x - 1.6 * x * x)
    body = np.sin(phase) + 0.55 * np.sin(2 * phase) + 0.25 * np.sin(3 * phase)
    return (body * np.exp(-x * 24) * np.minimum(1.0, x / 0.006)).astype(np.float32) / 1.5


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= af.ducking(tune, voice, rate, under=10.0)[:, None]
    extra = np.zeros(n, np.float32)

    def lay(at: float, piece: np.ndarray, level: float) -> None:
        a = int(max(0.0, at) * rate)
        if a < n:
            extra[a: a + len(piece)] += piece[: n - a] * level

    for name, period in BEATS.items():
        start, span = film.cut(name), film.span(name)
        level = 0.34 if name in ("hook", "wait") else 0.17
        beat = 0.0
        while beat < span - 0.2:
            lay(start + beat + 0.03, thump(rate, 104), level)
            lay(start + beat + 0.31, thump(rate, 128), level * 0.7)
            beat += period
    for name, marks in (("letter1", (1, 2, 3)), ("letter2", (0, 1, 2)), ("moral", (1, 2, 3))):
        for order, i in enumerate(marks):  # a glass chime as each line appears
            lay(film.cues[name][i] - 0.12, vf.chime(rate, (880.0, 1174.66, 1479.98)[order]), 0.07)
    both = voice + extra
    track = tune + np.stack([both + 0.10 * af.room(voice, rate, 41), both + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


af.Film, af.score, af.soundtrack = Film, score, soundtrack

if __name__ == "__main__":
    raise SystemExit(af.main())
