"""Scenic voiced videos (owner, 2026-12-25): no standing reader. Muhurtas over a living pond at sunrise, a life-advice
video in a family home, and the Gita on Kurukshetra with Krishna and Arjuna. Nothing here posts anything.

  python3 -m channels.stories.toon.scenic_film --kind pond --wav a.wav --cues a.json --story s.json --take muhurta --stills DIR --at 1,8
  python3 -m channels.stories.toon.scenic_film --kind kuru --wav a.wav --cues a.json --story s.json --take gita --out film.mp4
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import ImageFont
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.toon import cast, family, homes, trance
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Renderer, Soup, ball, bead, box, camera, capsule, place, rgb, rx, torus, tube, v3
from channels.stories.toon.film import FPS, Shot, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon import space_sky as space
from mahanavi.content import rashi_daily
from mahanavi.video.rashi_2027_table import font

W, H = 1080, 1920
WHITE, YELLOW, INK = (255, 255, 255, 255), (255, 220, 70, 255), (34, 8, 6, 255)

DAWN = vf.look((86, 112, 200), (255, 196, 150), (250, 196, 170), sun=(0.60, 0.50, 0.36), sky=(0.68, 0.64, 0.74),
               ground=(0.56, 0.48, 0.44), start=12.0)
MORNING = vf.look((64, 150, 232), (206, 240, 255), (190, 224, 232), sun=(0.60, 0.54, 0.42), sky=(0.68, 0.72, 0.78),
                  ground=(0.56, 0.52, 0.44), start=14.0)
EVENING = vf.look((86, 40, 110), (255, 146, 90), (214, 110, 110), sun=(0.62, 0.42, 0.34), sky=(0.60, 0.50, 0.66),
                  ground=(0.52, 0.38, 0.40), start=12.0)


# ---------------------------------------------------------------- words
def words(head: str, big: str, small: str = "", big_max: int = 148, bottom: int = 880):
    """large letters straight on the picture, with a soft shade behind them (no card)"""
    def paint(d):
        for y in range(60, 990, 6):
            a = int(115 * max(0.0, 1 - ((y - 525) / 465) ** 2) ** 2)
            d.rectangle([0, y, W, y + 5], fill=(12, 6, 20, a))

        def fit(text, top, height, width=800):
            for size in range(top, 33, -2):
                f = font(size, 800)
                lines = []
                for given in text.split("\n"):
                    line = ""
                    for w in given.split():
                        trial = f"{line} {w}".strip()
                        if line and f.getlength(trial) > width:
                            lines.append(line)
                            line = w
                        else:
                            line = trial
                    lines.append(line)
                if max(f.getlength(x) for x in lines) <= width and len(lines) * size * 1.3 <= height:
                    return size, lines
            return 34, text.split("\n")

        def draw(lines, size, y, colour):
            for i, line in enumerate(lines):
                d.text((540, y + i * size * 1.3 + size * 0.65), line, font=font(size, 800), fill=colour, anchor="mm",
                       stroke_width=max(6, size // 10), stroke_fill=INK)
            return y + len(lines) * size * 1.3

        size, lines = fit(head, 66, 100)
        y = draw(lines, size, 300, YELLOW) + 34
        size, lines = fit(big, big_max, 340 if small else 420)
        y = draw(lines, size, y, WHITE) + 28
        if small:
            size, lines = fit(small, 66, bottom - y)
            draw(lines, size, y, YELLOW)

    return vf.layer(paint)


HEADLINE = {1: "ఉత్సాహం, ఆరోగ్యం", 2: "ఖర్చులు జాగ్రత్త", 3: "కార్య సిద్ధి", 4: "ఓర్పు అవసరం", 5: "తొందర పడకండి",
            6: "విజయం మీదే", 7: "సహకారం లభిస్తుంది", 8: "ఆరోగ్యం జాగ్రత్త", 9: "పట్టుదలతో విజయం", 10: "ఉద్యోగ విజయం",
            11: "ధన లాభం", 12: "ఖర్చుల మీద కన్ను"}
RATING = {1: 4, 2: 3, 3: 4, 4: 3, 5: 3, 6: 4, 7: 4, 8: 2, 9: 3, 10: 5, 11: 5, 12: 2}
_MARS = ("ఎరుపు", (214, 40, 40, 255), "హనుమంతుడిని")
_VENUS = ("తెలుపు", (245, 240, 230, 255), "లక్ష్మీదేవిని")
_MERCURY = ("ఆకుపచ్చ", (40, 170, 70, 255), "శ్రీ విష్ణువును")
_JUPITER = ("పసుపు", (250, 200, 30, 255), "దత్తాత్రేయుడిని")
_SATURN = ("నీలం", (40, 80, 200, 255), "శనీశ్వరుడిని")
LORDS = (_MARS, _VENUS, _MERCURY, ("ముత్యపు తెలుపు", (232, 236, 250, 255), "శివుడిని"), ("నారింజ", (245, 130, 20, 255), "సూర్యనారాయణుడిని"),
         _MERCURY, _VENUS, _MARS, _JUPITER, _SATURN, _SATURN, _JUPITER)


def arjuna_kneeling(t: float) -> Soup:
    """on one knee before the Lord, palms joined, looking up"""
    white, skin = cast.CREAM, cast.FAIR
    s = vc.person(t, "fold", "fold", skin=skin, crown_k=1.0, dhoti=white, sash=rgb(36, 122, 92), cape=rgb(226, 110, 30),
                  nod=-0.24 + 0.03 * math.sin(t))
    s.items = s.items[8:]  # the standing legs
    s = s.moved(place((0, -0.30, 0)))
    for hip, knee, ankle, toe in (((0.10, 0.36, 0.0), (0.14, 0.44, 0.36), (0.15, 0.09, 0.33), (0.15, 0.05, 0.42)),
                                  ((-0.10, 0.34, 0.0), (-0.13, 0.09, 0.24), (-0.14, 0.08, -0.22), (-0.14, 0.07, -0.33))):
        oid = s.add(capsule(hip, knee, 0.110, 0.080), white)
        s.add(capsule(knee, ankle, 0.074, 0.050), white, oid=oid)
        s.add(capsule(ankle, toe, 0.045, 0.040), skin)
        s.add(torus(ankle, 0.052, 0.013, n=16, k=6), vc.GOLD)
    return s


def blessing_krishna(t: float) -> Soup:
    """standing, the right hand raised in blessing, the charioteer's whip in the other"""
    nod = 0.12 + 0.03 * math.sin(t * 1.4)
    s = vc.person(t, "bless", "down", skin=kc.BLUE_SKIN, dhoti=kc.YELLOW, sash=kc.ORANGE, crown_k=0.8, moustache=None, garland=True,
                  nod=nod)
    kc.feather(s, nod)
    wrist = vc.ARMS["down"][1]
    hand = v3(wrist[0], wrist[1] - 0.02, wrist[2])
    s.add(tube([hand + v3(-0.03, 0.10, 0.02), hand, hand + v3(0.10, -0.22, 0.05), hand + v3(0.20, -0.34, 0.06),
                hand + v3(0.27, -0.28, 0.06)], 0.012, sides=6), rgb(110, 70, 36))
    return s


# ---------------------------------------------------------------- the armies
def soldier(colour) -> Soup:
    s = Soup()
    s.add(capsule((0, 0.10, 0), (0, 0.62, 0), 0.085, 0.13, sides=8), colour)
    s.add(ball((0, 0.86, 0), (0.11, 0.12, 0.11), detail=(10, 8)), rgb(198, 140, 100))
    s.add(ball((0, 0.95, 0), (0.12, 0.08, 0.12), detail=(10, 8)), rgb(214, 170, 60))
    s.add(tube([v3(0.17, 0.05, 0), v3(0.17, 1.45, 0)], 0.015, sides=5), rgb(110, 76, 40))
    s.add(ball((0.17, 1.50, 0), (0.026, 0.07, 0.015), detail=(8, 6)), rgb(206, 212, 222))
    s.add(ball((-0.10, 0.45, 0.11), (0.12, 0.14, 0.035), detail=(10, 8)), rgb(176, 130, 50))
    return s


# ---------------------------------------------------------------- the film
class Film(vf.Film):
    def __init__(self, kind, voice, rate, cues, scenes, ss: float = 1.25):
        self.kind, self.voice, self.rate = kind, voice, rate
        self.length = len(voice) / rate
        self.order = [s["key"] for s in scenes]
        self.parts = {s["key"]: s["show"][0] for s in scenes}
        self.cuts = [0.0] + [s - 0.25 for s in cues["starts"][1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.cache: dict = {}
        self.words = []
        for scene in scenes:
            name = scene["key"]
            times = [t - self.cut(name) for t in cues[name]]
            times[0] = 0.0
            for i, part in enumerate(scene["show"]):
                until = times[i + 1] if i + 1 < len(times) else None
                extra = {"big_max": 136, "bottom": 900} if kind == "rasi" else {}
                self.say(name, times[i], until, words(part["head"], part["big"], part.get("small", ""), **extra), 0.35)

    # -------------------------------------------- rasi phalalu: the words people look for
    def signs(self, date: dt.date) -> None:
        for name in self.order:
            if not name[1:].isdigit():
                continue
            r = int(name[1:])
            house = rashi_daily.house(r, date)

            def paint(d, r=r, house=house):
                word = HEADLINE[house]
                stars = "★" * RATING[house] + "☆" * (5 - RATING[house])
                face = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 58)
                d.text((540, 942), word, font=font(70, 800), fill=(130, 255, 170) if RATING[house] >= 4 else (255, 176, 120),
                       anchor="mm", stroke_width=8, stroke_fill=INK)
                d.text((540, 1018), stars, font=face, fill=YELLOW, anchor="mm", stroke_width=5, stroke_fill=INK)
                colour, dot, deity = LORDS[r]
                f = font(50, 800)
                label = f"శుభ రంగు: {colour}"
                left = 540 - (f.getlength(label) + 62) / 2
                d.ellipse([left, 1372, left + 46, 1418], fill=dot, outline=(255, 255, 255, 255), width=4)
                d.text((left + 62, 1394), label, font=f, fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=INK)
                d.text((540, 1456), f"{deity} స్మరించండి", font=font(50, 800), fill=YELLOW, anchor="mm", stroke_width=6,
                       stroke_fill=INK)

            self.say(name, 0.0, None, vf.layer(paint), 0.35)

    # -------------------------------------------- muhurtas: the clock in space
    def periods(self) -> None:
        """from the script: each scene's period, and where the sun is (it only goes forward)"""
        self.period, last = {}, None
        # sunrise, or earlier when a period starts before it
        rise = min([6 * 60] + [space.minutes(p["from"]) for p in self.parts.values() if "from" in p])
        self.track, last = [], rise - 40
        for name in self.order:
            p = self.parts[name]
            if "from" in p:
                a, b = space.minutes(p["from"]), space.minutes(p["to"])
                self.period[name] = (a, b, p["good"])
                end = max(last, b)
            else:
                end = rise if name == "hook" else max(last, 17 * 60 + 45)
            self.track.append((last, end))
            last = end

    def clock_picture(self, k: int, t: float) -> np.ndarray:
        name = self.order[k]
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        a, b = self.track[k]
        image = space.sky(t)
        now = a + (b - a) * ease(u / max(0.5, d * 0.7))
        past = [self.period[n] for n in self.order[:k] if n in self.period]
        space.dial(image, vf.stamp, t, now, self.period.get(name), past)
        return image

    # -------------------------------------------- rasi phalalu: the stars of each sign
    def rasi_picture(self, k: int, t: float) -> np.ndarray:
        name = self.order[k]
        u = t - self.cuts[k]
        image = space.sky(t, 1)
        if name[1:].isdigit():
            now = int(name[1:])
            space.constellation(image, vf.stamp, t, max(0, now - 1), now, min(1.0, u / 1.2))
        else:  # the opening and the blessing: all the signs in turn
            step = t * 0.9
            space.constellation(image, vf.stamp, t, int(step) % 12, (int(step) + 1) % 12, min(1.0, (step % 1) * 1.6),
                                (250, 1000, 580, 380))
        return image

    # -------------------------------------------- family home (advice)
    def elders(self, t: float, nod: float):
        granny = family.woman(t, outfit="married", colours=(rgb(40, 120, 110), rgb(236, 180, 60)), smile=0.8, nod=nod)
        granny = kc.recolour(granny, family.HAIR, vc.GREYHAIR, 0.06)
        grand = vc.person(t, "down", "bless", skin=cast.FAIR, crown_k=0, dhoti=cast.CREAM, sash=rgb(196, 110, 30),
                          moustache=vc.WHITEHAIR, hair=vc.WHITEHAIR, nod=nod)
        return granny, grand

    def home_set(self) -> Soup:
        def build():
            s = homes.home_set()
            s.extend(homes.muggu((0.0, 0.015, 1.0), 0.8))
            s.extend(homes.tulsi((1.35, 0.0, -0.3)))
            return s

        return self.kept("home", build)

    def maata(self, k: int, t: float, u: float, d: float) -> Shot:
        key = self.order[k]
        a = ease(u / max(d, 0.1))
        side = (-1, 1)[k % 2]
        eye = mix((0.55 * side, 1.75, 5.5), (0.20 * side, 1.62, 4.8), a)
        shot = Shot(eye, (0.0, 1.55, 0.0), 40, focus=(0, 0.9, 0.2), reach=4.0)
        shot.look = {"hook": MORNING, "om": EVENING, "p3": MORNING}.get(key, DAWN)
        shot.add(self.home_set())
        nod = 0.06 * math.sin(t * 2.2)
        granny, grand = self.elders(t, nod)
        bride = dict(outfit="married", colours=(rgb(196, 34, 80), rgb(250, 190, 50)), smile=1.0, nod=-nod)
        if key == "om":  # the family together before the tulsi, lamps lit
            for who, x, z in ((granny, -0.62, 0.0), (grand, -0.05, -0.15), (family.woman(t, "hold", "hold", closed=True, **bride), 0.55, 0.1)):
                shot.add(put(who, (x, 0, z), 0.0))
            shot.add(put(family.child(t, "hold", "hold"), (0.05, 0, 0.55), 0.0))
            for i, x in enumerate((-0.9, -0.45, 0.45, 0.9)):
                shot.add(cast.diya(t, i * 1.7).moved(place((x, 0.0, 1.05), 0.0, 1.3)))
                shot.glows.append(((x, 0.2, 1.05), 0.3, 0.6))
            return shot
        come = ease(u / 1.4) if key in ("hook", "p1") else 1.0
        walking = t * 6 if come < 0.97 else 0.0
        shot.add(put(granny, (-0.70, 0, -0.05), 0.45))
        shot.add(put(grand, (-0.15, 0, -0.45), 0.25))
        shot.add(put(family.woman(t, "hold", "hold", walk=walking, **bride), (1.55 - 0.95 * come, 0, 0.35), -0.85))
        if key in ("p2", "p4", "hook"):
            shot.add(put(family.child(t, "down", "up", smile=1.0), (0.12 + 0.06 * math.sin(t), 0, 0.75), -0.2))
        return shot

    # -------------------------------------------- Kurukshetra (Gita)
    def field_set(self) -> Soup:
        def build():
            s = homes.ground(rgb(190, 128, 70), rgb(150, 96, 56), zs=(-30.0, 8.0), seed=5)
            s.extend(homes.hills(-27.0, 8, (120, 66, 66)))
            rng = np.random.default_rng(8)
            for side, colour in ((-1, (236, 140, 30)), (1, (176, 30, 50))):
                for row in range(5):
                    for i in range(7):
                        x = side * (1.55 + i * 0.52) + rng.uniform(-0.1, 0.1)
                        z = -3.6 - row * 1.15 + rng.uniform(-0.2, 0.2)
                        s.extend(soldier(rgb(*colour)).moved(place((x, 0, z), -side * 0.5, 0.95)))
            for _ in range(70):
                s.add(ball((rng.uniform(-4, 4), 0.02, rng.uniform(-2.5, 2.5)), (0.06, 0.03, 0.05), detail=(8, 5)),
                      rgb(120, 84, 56))
            return s

        return self.kept("field", build)

    def kuru(self, k: int, t: float, u: float, d: float) -> Shot:
        key = self.order[k]
        a = ease(u / max(d, 0.1))
        path = {"hook": ((-1.2, 2.3, 7.0), (0.0, 1.6, 5.2), (0, 1.45, 0), (0, 1.45, 0)),
                "sloka": ((-0.7, 1.55, 5.2), (0.5, 1.55, 5.0), (0, 1.45, 0), (0, 1.45, 0)),
                "meaning": ((0.4, 1.6, 5.2), (0.0, 1.5, 4.8), (0, 1.45, 0), (0, 1.45, 0)),
                "lesson": ((-0.2, 1.45, 4.8), (0.1, 1.4, 4.3), (0, 1.45, 0), (0, 1.45, 0))}
        e0, e1, t0, t1 = path.get(key, path["meaning"])
        shot = Shot(mix(e0, e1, a), mix(t0, t1, a), 40, focus=(0, 1.0, 0), reach=4.0)
        shot.look = vf.GOLDEN
        shot.add(self.field_set())
        for i, x in enumerate((-3.4, -2.3, 2.3, 3.4)):
            shot.add(vc.flag(t, (x, 0, -3.0 - (i % 2)), 2.3, rgb(236, 130, 30) if x < 0 else rgb(186, 30, 46), i))
        # the chariot waits behind them, with its canopy, banner and white horses
        yaw, spot = 1.20, (-0.75, 0.0, -1.55)
        car = Soup()
        car.add(box((0, 0.57, -0.08), (0.70, 0.10, 0.90)), rgb(236, 186, 60))
        car.add(box((0, 0.70, 0.36), (0.66, 0.20, 0.05)), rgb(206, 36, 40))
        car.add(tube([v3(0, 0.50, 0.30), v3(0, 0.55, 1.05)], 0.028, sides=8), rgb(150, 100, 44))
        for x in (-0.42, 0.42):
            car.extend(vc.wheel((0, 0, 0), 0.36, 0.0).moved(place((x, 0.40, -0.05), math.pi / 2)))
        for x in (-0.30, 0.30):
            for z in (-0.45, 0.25):
                car.add(capsule((x, 0.60, z), (x, 1.62, z), 0.022, 0.022, sides=8), rgb(236, 186, 60))
        car.add(ball((0, 1.68, -0.10), (0.44, 0.24, 0.50), detail=(18, 12)), rgb(232, 120, 30))
        car.add(torus((0, 1.66, -0.10), 0.45, 0.035, squash=(1, 1.12)), rgb(236, 186, 60))
        car.add(ball((0, 1.96, -0.10), (0.06, 0.11, 0.06), detail=(10, 8)), rgb(236, 186, 60))
        car.extend(vc.flag(t, (0.0, 0.62, -0.52), 1.9, rgb(255, 140, 20), 2.0))
        shot.add(put(car, spot, yaw))
        for i, x in enumerate((-0.22, 0.22)):
            at = (spot[0] + x * math.cos(yaw) + 1.0 * math.sin(yaw), 0, spot[2] - x * math.sin(yaw) + 1.0 * math.cos(yaw))
            shot.add(put(vc.horse(t, gallop=0.10, phase=i * 2.4), at, yaw, 0.82))
        # Krishna blesses; Arjuna kneels before him, his bow and arrows laid down
        shot.add(vc.sun_disc(t, (0.40, 1.52, -0.32), 0.30))
        shot.add(put(blessing_krishna(t), (0.38, 0, 0.0), -0.32))
        shot.add(put(arjuna_kneeling(t), (-0.42, 0, 0.18), 1.05))
        shot.add(vc.bow(t, at=(0.0, 0.0, 0.0)).moved(place((-0.78, 0.06, 0.86), 1.45, 0.80, pitch=math.pi / 2)))
        quiver = Soup()
        quiver.add(capsule((-0.66, 0.08, 0.62), (-0.34, 0.08, 0.80), 0.065, 0.065, sides=12), rgb(36, 110, 96))
        for f in (0.0, 1.0):
            quiver.add(bead(v3(-0.66 + 0.32 * f, 0.08, 0.62 + 0.18 * f), 0.072), rgb(236, 186, 60))
        for i in range(4):
            quiver.add(tube([v3(-0.66, 0.07 + 0.02 * i, 0.62 - 0.015 * i), v3(-0.86, 0.07 + 0.02 * i, 0.50 - 0.03 * i)], 0.008, sides=5),
                       rgb(230, 224, 214))
        shot.add(quiver)
        return shot

    # -------------------------------------------- one frame
    def picture(self, k: int, t: float) -> np.ndarray:
        if self.kind == "pond":
            return self.clock_picture(k, t)
        if self.kind == "rasi":
            return self.rasi_picture(k, t)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        shot = getattr(self, self.kind)(k, t, u, d)
        vp = camera(shot.eye, shot.target, shot.fov)
        image = self.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
        self.shine(image, vp, shot)
        return image

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.order)) if t >= self.cuts[i] - 1e-6)
        image = self.picture(k, t)
        u = t - self.cuts[k]
        if k and u < 0.5:  # one picture melts into the next
            last = self.picture(k - 1, self.cuts[k] - 1e-3 + 0 * u)
            image = cv2.addWeighted(image, ease(u / 0.5), last, 1 - ease(u / 0.5), 0)
        for start, end, layer_, fade in self.words:
            if start <= t < end:
                layer_.over(image, ease((t - start) / fade) if fade else 1.0)
        return image


def soundtrack(kind: str, film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    end, part = n / rate, trance.Part
    if kind == "kuru":  # war drums under a dark, rising bed
        a, b = film.cuts[1], film.cuts[-2]
        parts = [part(0.0, a, ("Dm",), pad=1.2, bright=(0.2, 0.5), kick=1.0, beat="build", bass=0.6),
                 part(a, b, ("Dm", "Bb", "Gm", "A"), pad=1.0, bright=(0.3, 0.7), kick=0.85, beat="half", bass=0.7,
                      tune=trance.THEME, lead=0.35),
                 part(b, end, ("Dm", "Bb", "F", "C"), pad=1.3, bright=(0.5, 0.8), kick=0.6, beat="half", bass=0.5,
                      tune=trance.LIFT, lead=0.45)]
        hits, level = [("impact", 0.05, 1.0), ("riser", max(0.0, a - 2.0), 2.0), ("crash", a, 1.0), ("swell", b - 2.0, 2.0)], -21.0
    else:
        parts = [part(0.0, end, ("F", "C", "Dm", "Bb"), pad=1.0, bright=(0.35, 0.55), arp=0.45, step=2)]
        hits, level = [], -25.0
    tune = trance.render(end, parts, hits)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (level / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= ducking(tune, voice, rate, under=9.0)[:, None]
    both = voice.copy()
    for pitch, at, gain in ((880.0, 0.02, 0.09), (587.33, max(0.0, end - 2.4), 0.13)):
        piece = vf.chime(rate, pitch)
        i = int(at * rate)
        piece = piece[: n - i]
        both[i: i + len(piece)] += piece * gain
    track = tune + np.stack([both + 0.10 * room(voice, rate, 41), both + 0.10 * room(voice, rate, 42)], axis=1)
    edge = int(0.8 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", required=True, choices=("pond", "maata", "kuru", "rasi"))
    ap.add_argument("--story", type=Path, required=True)
    ap.add_argument("--take", required=True)
    ap.add_argument("--wav", type=Path, required=True)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--date", default="2026-12-26")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    scenes = [s for s in json.loads(args.story.read_text(encoding="utf-8"))["scenes"] if s["take"] == args.take]
    voice, rate = narration.read(str(args.wav))
    film = Film(args.kind, voice, rate, json.loads(args.cues.read_text(encoding="utf-8")), scenes)
    if args.kind == "pond":
        film.periods()
    if args.kind == "rasi":
        film.signs(dt.date.fromisoformat(args.date))
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for t in (float(v) for v in args.at.split(",")):
            cv2.imwrite(str(args.stills / f"{args.kind}_{t:06.1f}.jpg"), film.frame(t))
        return 0
    silent = args.out.with_name(f"silent_{args.out.name}")
    encode(film, 0, int(film.length * FPS), silent)
    track, out_rate = soundtrack(args.kind, film)
    wav = args.out.with_suffix(".track.wav")
    vf.write_stereo(wav, track, out_rate)
    tmp = args.out.with_name(f"part_{args.out.name}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-c:v", "copy", "-af",
                    "loudnorm=I=-16:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-shortest", str(tmp)], check=True)
    tmp.replace(args.out)
    silent.unlink()
    wav.unlink()
    print(args.out, round(film.length, 1), "seconds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
