"""Rukmini's love letter to Sri Krishna (Bhagavata Purana 10.52-54) as a toon cartoon (owner, 2026-12-28),
with a glass heart that beats in time with a heartbeat sound. A preview only: nothing here posts anything.

  python3 -m channels.stories.toon.rukmini_film --dir out/rukmini --end meta --out out/rukmini/Rukmini_Premalekha.mp4
"""
from __future__ import annotations

import math

import cv2
import numpy as np
from scipy.signal import resample_poly

from channels.stories.rasi_pelli_film import glass_heart, heart, mf
from channels.stories.toon import after_film as af
from channels.stories.toon import cast, family, trance, wedding
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import srivaru_cast
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.cast import FLAT
from channels.stories.toon.engine import Renderer, Soup, ball, box, capsule, rgb, rx, torus, v3
from channels.stories.toon.film import Shot, clamp, ease, mix, put
from channels.stories.toon.shore import DAY, DUSK

cairo = mf.cairo
WHITE, YELLOW, GOLD_T = vf.WHITE, vf.YELLOW, vf.GOLD_T
PINK = (255, 190, 215)
TAU = math.tau
# seconds between heartbeats in the scenes where the heart is heard
BEATS = {"hook": 0.85, "letter1": 1.05, "letter2": 1.0, "wait": 0.56, "moral": 1.0, "end_yt": 0.85, "end_meta": 0.85}
CHR_RED, CHR_GOLD = rgb(190, 32, 46), rgb(248, 196, 60)


# ------------------------------------------------ the chariot, seen from its side; it travels to the left
def side_wheel(at, r: float, turn: float) -> Soup:
    s = Soup()
    at = np.asarray(at, np.float32)
    s.add(torus(at, r, 0.040, rx(math.pi / 2), n=40, k=8), CHR_GOLD)
    s.add(torus(at, r * 0.80, 0.014, rx(math.pi / 2), n=40, k=6), CHR_RED)
    for i in range(8):
        a = turn + i * TAU / 8  # growing angle: the top of the wheel moves left, as the chariot does
        s.add(capsule(at, at + v3(math.cos(a) * r, math.sin(a) * r, 0), 0.022, 0.016, sides=6), CHR_GOLD)
    s.add(ball(at, (0.075, 0.075, 0.055)), CHR_RED)
    return s


def side_chariot(t: float) -> Soup:
    """the car is about 1.3 long; riders stand at y = 0.62; its front is towards -x"""
    s = Soup()
    s.add(box((0.05, 0.55, 0.0), (1.30, 0.12, 0.60)), CHR_GOLD)
    for z in (-0.29, 0.29):
        high = 0.34 if z < 0 else 0.20  # the near side is low, so that the riders are seen
        s.add(box((0.05, 0.61 + high / 2, z), (1.20, high, 0.04)), CHR_RED)
        s.add(box((0.05, 0.61 + high, z), (1.24, 0.045, 0.06)), CHR_GOLD)
    s.add(box((-0.60, 0.82, 0.0), (0.07, 0.46, 0.60)), CHR_GOLD)  # the high front
    s.add(ball((-0.60, 1.07, 0.29), (0.07, 0.07, 0.07)), CHR_RED)
    s.add(capsule((-0.60, 0.52, 0.0), (-1.45, 0.70, 0.0), 0.030, 0.030, sides=8), CHR_GOLD)  # the pole to the horses
    s.add(capsule((0.58, 0.60, -0.26), (0.58, 2.05, -0.26), 0.025, 0.022, sides=8), CHR_GOLD)
    s.extend(vc.flag(t, (0.58, 1.55, -0.26), 0.75, vc.SAFFRON, 1.0))
    for z in (-0.38, 0.38):
        s.extend(side_wheel((0.12, 0.34, z), 0.34, t * 9.0))
    return s


def road(t: float, speed: float) -> Soup:
    """milestones and bushes that slide to the right, so that the chariot is seen to go left"""
    s = Soup()
    for i in range(14):
        x = (i * 0.9 + t * speed) % 12.6 - 6.3
        z = -1.6 - 0.9 * (i % 3)
        s.add(ball((x, 0.14, z), (0.30, 0.20, 0.24)), rgb(70, 132, 66))
        s.add(ball((x + 0.2, 0.28, z), (0.20, 0.18, 0.18)), rgb(92, 160, 78))
        s.add(box(((x + 0.45) % 12.6 - 6.3, 0.012, 0.75), (0.34, 0.02, 0.07)), rgb(250, 226, 170), FLAT)
    return s


def Soup_ball(r: float) -> Soup:
    s = Soup()
    s.add(ball((0, 0, 0), (r, r, r), detail=(8, 6)), rgb(226, 190, 140))
    return s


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


class Film(vf.Film):
    def __init__(self, voice: np.ndarray, rate: int, cues: dict, ss: float = 1.5):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        self.order = tuple(cues["order"])
        self.cuts = [0.0] + [s - 0.2 for s in cues["starts"][1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.words: list = []
        self.cache: dict = {}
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
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("ప్రేమతో చెప్పండి"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nపురాణ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, m(end, 2) - 0.1, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))
            say(end, m(end, 2) - 0.1, None, vf.caption("జై శ్రీకృష్ణ!", 165, YELLOW, 1330))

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
        image = super().frame(t)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        hsv[..., 1] = cv2.LUT(hsv[..., 1], np.clip(np.arange(256) * 1.16, 0, 255).astype(np.uint8))
        return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    # ------------------------------------------------ pieces
    def rukmini(self, t, x=0.0, z=0.3, left="down", right="down", yaw=0.0, size=1.0, **kw):
        return put(family.woman(t, left, right, outfit="bride", **kw), (x, 0, z), yaw, size)

    def palace(self, shot: Shot) -> None:
        shot.add(self.kept("city", vc.city))

    def temple(self, shot: Shot) -> None:
        self.palace(shot)
        shot.add(self.kept("temple", lambda: srivaru_cast.gopuram(0.0, -3.4, 0.9)))

    def journey(self, t, v, span, bride: bool) -> Shot:
        """side view: the horses lead to the left, the chariot follows them"""
        come = ease(v / 1.0)
        x = 0.78 + 1.6 * (1 - come) - 0.25 * ease(v / max(1.0, span))
        jolt = 0.025 * abs(math.sin(t * 9.0))
        shot = Shot((0.0, 1.7, 7.5), (0.0, 0.92, 0.0), 40, focus=(0, 0.9, 0), reach=5.0)
        shot.look = vf.GOLDEN
        self.palace(shot)
        shot.add(road(t, 3.4))
        for z, phase in ((-0.30, 1.9), (0.30, 0.0)):
            shot.add(put(vc.horse(t, gallop=1.0, phase=phase), (x - 1.45, 0.02, z), -math.pi / 2, 0.92))
        shot.add(put(side_chariot(t), (x, jolt, 0.0), 0.0, 1.0))
        if bride:
            shot.add(put(kc.krishna(t, "bless"), (x - 0.24, 0.62 + jolt, 0.02), -0.45, 0.80),
                     put(family.woman(t, "chest", "down", outfit="bride", smile=1.0), (x + 0.30, 0.62 + jolt, 0.0), -0.45, 0.80))
            shot.add(cast.petals(v * 1.1))
        else:
            shot.add(put(kc.krishna(t, "bless"), (x - 0.02, 0.62 + jolt, 0.02), -0.5, 0.88))
        for i in range(16):  # dust behind
            age = (t * 1.7 + i * 0.173) % 1.0
            shot.add(put(Soup_ball(0.035 + 0.075 * age), (x + 0.35 + 1.5 * age, 0.08 + 0.22 * age * (1 + i % 3), 0.35), 0.0, 1.0))
        return shot

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        image = dream(t, (86, 10, 78), (196, 24, 92), (255, 150, 200))
        beating_heart(image, t, u, BEATS["hook"], 540, 900, 1.35)
        rising_hearts(image, t)
        return image

    def shot_princess(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-0.7, 1.5, 5.6), (0.3, 1.3, 4.4), k), (0.0, 1.0, 0.0), 40, focus=(0, 0.8, 0.3), reach=4.0)
        shot.look = vf.GOLDEN
        self.palace(shot)
        dreaming = u > self.mark("princess", 2) - 0.2
        shot.add(self.rukmini(t, 0.0, 0.5, "chest", "chest" if dreaming else "down", smile=1.0, closed=dreaming,
                              nod=0.12 if dreaming else 0.0))
        for i, x in enumerate((-1.0, 1.0)):
            shot.add(put(cast.diya(t, i * 1.7), (x, 0, 0.9), 0.0, 1.2))
        shot.add(cast.petals(u * 0.8))
        return shot

    def over_princess(self, image, t, u, d):
        if u > self.mark("princess", 2) - 0.2:
            rising_hearts(image, t, 16)

    def shot_twist(self, t, u, d) -> Shot:
        fixed = self.mark("twist", 2)
        shot = Shot(mix((0.4, 1.7, 6.4), (-0.3, 1.5, 5.6), ease(u / d)), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.BLOOD
        self.palace(shot)
        brother = vc.person(t, "point", "out", dhoti=rgb(120, 30, 40), sash=rgb(250, 196, 60),
                            open_mouth=0.3 + 0.3 * abs(math.sin(t * 8)))
        shot.add(put(brother, (-0.72, 0, 0.3), 0.4, 1.02))
        shot.add(self.rukmini(t, 0.55, 0.6, "chest", "chest", yaw=-0.3, sad=0.9, smile=0.0, tears=0.8, nod=0.15))
        if u > fixed - 0.2:
            groom = vc.person(t, "hold", "bless", dhoti=rgb(100, 40, 140), sash=rgb(250, 196, 60), garland=True)
            shot.add(put(groom, (0.05, 0, -0.9), 0.0, 1.12 * max(0.05, vf.pop(u - fixed + 0.2))))
        return shot

    def shot_send(self, t, u, d) -> Shot:
        go = self.mark("send", 2)
        walk = ease((u - go + 0.2) / max(0.8, d - go))
        shot = Shot(mix((-0.3, 1.5, 5.4), (0.3, 1.7, 6.2), ease(u / d)), (0.0, 1.0, 0.0), 40, focus=(0, 0.8, 0.3), reach=4.0)
        shot.look = DUSK
        self.palace(shot)
        shot.add(self.rukmini(t, -0.55, 0.5, "chest", "give", yaw=0.5, smile=0.5))
        sage = vc.rishi(t, "hold", "hold", dhoti=rgb(240, 180, 40))
        shot.add(put(sage, (0.55 + 1.3 * walk, 0, 0.4 - 0.5 * walk), -0.5 + 1.9 * ease(walk * 3), 0.98))
        for i, x in enumerate((-1.2, 1.2)):
            shot.add(put(cast.diya(t, i * 1.7), (x, 0, 0.9), 0.0, 1.2))
        return shot

    def letter(self, t, u, name):
        image = dream(t, (44, 14, 96), (200, 40, 110), (255, 180, 120))
        parchment(image)
        rising_hearts(image, t, 10, 0.55)
        beating_heart(image, t, u, BEATS[name], 540, 1500, 0.50)
        return image

    def shot_letter1(self, t, u, d):
        return self.letter(t, u, "letter1")

    def shot_letter2(self, t, u, d):
        return self.letter(t, u, "letter2")

    def shot_krishna(self, t, u, d) -> Shot:
        ride = self.mark("krishna", 2)
        if u < ride - 0.2:
            shot = Shot(mix((0.5, 1.5, 5.2), (-0.3, 1.45, 4.3), ease(u / ride)), (0.0, 1.15, 0.0), 40, focus=(0, 0.9, 0.2), reach=4.0)
            shot.look = vf.NIGHT
            self.palace(shot)
            shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
            shot.add(kc.moon(t, (1.3, 2.7, -3.0), 0.5))
            thinking = u > self.mark("krishna", 1) - 0.2
            shot.add(put(kc.krishna(t, "bless", closed=thinking, nod=0.10 if thinking else 0.0), (0, 0, 0.3), 0.0, 1.05),
                     vc.halo(t, (0.0, 1.70, -0.45), 0.70))
            return shot
        return self.journey(t, u - ride + 0.2, d - ride, bride=False)

    def shot_wait(self, t, u, d) -> Shot:
        shot = Shot(mix((-0.3, 1.45, 5.0), (0.2, 1.35, 3.6), ease(u / d)), (0.0, 1.05, 0.2), 40, focus=(0, 0.9, 0.4), reach=3.5)
        shot.look = vf.NIGHT
        self.palace(shot)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        pace = 0.10 * math.sin(u * 2.6)
        shot.add(self.rukmini(t, pace, 0.5, "chest", "chest", sad=0.7, smile=0.1, turn=0.35 * math.sin(u * 1.7)))
        for i, x in enumerate((-0.9, 0.9)):
            shot.add(put(cast.diya(t * 2, i * 1.7), (x, 0, 0.9), 0.0, 1.2))
        return shot

    def over_wait(self, image, t, u, d):
        beating_heart(image, t, u, BEATS["wait"], 830, 600, 0.62)

    def shot_news(self, t, u, d) -> Shot:
        came = self.mark("news", 2)
        shot = Shot(mix((0.3, 1.45, 4.4), (-0.2, 1.7, 5.8), ease(u / d)), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0.3), reach=4.0)
        shot.look = vf.GOLDEN
        self.palace(shot)
        happy = u > came - 0.2
        shot.add(self.rukmini(t, -0.45 if happy else 0.0, 0.5, "chest", "raise" if happy else "down", yaw=0.3 if happy else 0.0,
                              smile=1.0 if happy else 0.5))
        if happy:
            come = ease((u - came + 0.2) / 0.9)
            sage = vc.rishi(t, "bless", "hold", dhoti=rgb(240, 180, 40))
            shot.add(put(sage, (1.7 - 1.15 * come, 0, 0.4), -0.45, 0.98))
            shot.add(cast.petals((u - came) * 0.9))
        return shot

    def shot_rescue(self, t, u, d) -> Shot:
        watch, ride = self.mark("rescue", 1), self.mark("rescue", 2)
        if u < ride - 0.2:
            shot = Shot(mix((0.0, 1.7, 6.6), (0.3, 1.6, 5.8), ease(u / ride)), (0.0, 1.15, -0.3), 40, focus=(0, 0.8, 0.3), reach=4.5)
            shot.look = DAY
            self.temple(shot)
            shot.add(self.rukmini(t, 0.0, 0.7, "hold", "hold", smile=0.8))
            if u > watch - 0.2:
                for i, (x, cloth) in enumerate(((-1.35, (150, 30, 110)), (-0.8, (46, 76, 160)), (0.8, (40, 120, 90)),
                                                (1.35, (190, 60, 40)))):
                    king = vc.person(t + i, "down", "out", dhoti=rgb(*cloth), sash=rgb(250, 196, 60), open_mouth=0.3)
                    shot.add(put(king, (x, 0, -0.3 - 0.3 * (abs(x) < 1)), -x * 0.25, 0.86))
            return shot
        return self.journey(t, u - ride + 0.2, d - ride, bride=True)

    def shot_fight(self, t, u, d) -> Shot:
        sword, plead = self.mark("fight", 1), self.mark("fight", 2)
        shot = Shot(mix((0.4, 1.7, 6.6), (-0.2, 1.4, 5.0), ease((u - plead + 0.6) / 1.2)), (0.0, 1.0, 0.1), 40,
                    focus=(0, 0.8, 0.3), reach=4.5)
        shot.look = vf.BLOOD if u < plead - 0.2 else vf.GOLDEN
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)), self.kept("broken", self.broken))
        raised = sword - 0.2 < u < plead - 0.2
        shot.add(put(kc.krishna(t, "teach" if raised else "bless"), (-0.75, 0, 0.1), 0.45, 1.0))
        if u < sword - 0.2:
            brother = vc.person(t, "point", "hold", dhoti=rgb(120, 30, 40), sash=rgb(250, 196, 60), open_mouth=0.5)
            shot.add(put(brother, (0.95 - 0.35 * ease(u / sword), 0, 0.2), -0.6, 1.0))
        else:
            beaten = vc.person(t, "fold", "fold", dhoti=rgb(120, 30, 40), sash=rgb(250, 196, 60), crown_k=0, closed=True, nod=0.3)
            shot.add(put(beaten, (0.85, -0.28, 0.1), -0.5, 0.92))
        if u > plead - 0.2:
            come = ease((u - plead + 0.2) / 0.7)
            shot.add(self.rukmini(t, 0.05, 1.2 - 0.4 * come, "hug", "hug", yaw=-0.5, legs="kneel", sad=0.8, smile=0.1, tears=0.7,
                                  size=0.95))
        return shot

    def shot_wedding(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.6, 1.8, 6.4), (-0.3, 1.6, 5.2), k), (0.0, 1.1, -0.2), 40, focus=(0, 0.9, 0), reach=4.5)
        shot.look = vf.GOLDEN
        shot.add(self.kept("mandapam", wedding.mandapam_set))
        up = v3(0, wedding.STAGE, -0.3)
        shot.add(put(kc.krishna(t, "bless"), up + v3(-0.38, 0, 0), 0.2, 0.98))
        shot.add(put(family.woman(t, "chest", "down", outfit="bride", smile=1.0, wreath=True), up + v3(0.40, 0, 0.0), -0.2, 1.02))
        shot.add(cast.petals(u * 1.3))
        return shot

    def over_wedding(self, image, t, u, d):
        rising_hearts(image, t, 14)

    def shot_moral(self, t, u, d):
        image = dream(t, (16, 40, 104), (130, 24, 120), (130, 220, 255))
        beating_heart(image, t, u, BEATS["moral"], 540, 660, 0.95)
        rising_hearts(image, t, 10, 0.55)
        return image

    def shot_source(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.0, 2.0, 7.6), (0.0, 1.6, 6.2), k), (0.0, 1.25, -0.2), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(put(kc.krishna(t, "flute"), (0, 0, 0.2), 0.0, 1.05))
        shot.add(cast.petals(u * 0.8))
        return shot

    def ending(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.0, 2.0, 7.4), (0.0, 1.5, 5.8), k), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0.2), reach=4.5)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud9", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(put(kc.krishna(t, "flute"), (-0.40, 0, 0.1), 0.15, 0.98), vc.halo(t, (0.0, 1.55, -0.6), 0.95))
        shot.add(self.rukmini(t, 0.46, 0.2, "chest", "down", yaw=-0.2, smile=1.0))
        shot.add(cast.petals(u * 0.9))
        return shot

    shot_end_yt = shot_end_meta = ending

    def over_end_meta(self, image, t, u, d):
        beating_heart(image, t, u, BEATS["end_meta"], 540, 470, 0.45)
        rising_hearts(image, t, 14)

    over_end_yt = over_end_meta


def score(film: Film, seconds: float) -> np.ndarray:
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name if name in film.order else "end_yt")]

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
        if name not in film.order:
            continue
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
