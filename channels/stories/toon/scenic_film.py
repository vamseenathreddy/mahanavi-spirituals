"""Scenic voiced videos (owner, 2026-12-25): no standing reader. Muhurtas over a living pond at sunrise, a life-advice
video in a family home, and the Gita on Kurukshetra with Krishna and Arjuna. Nothing here posts anything.

  python3 -m channels.stories.toon.scenic_film --kind pond --wav a.wav --cues a.json --story s.json --take muhurta --stills DIR --at 1,8
  python3 -m channels.stories.toon.scenic_film --kind kuru --wav a.wav --cues a.json --story s.json --take gita --out film.mp4
"""

from __future__ import annotations

import argparse
import datetime as dt
import functools
import json
import math
import re
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.toon import cast, family, homes, trance
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import srivaru_cast as sc
from channels.stories.toon import upamanyu_cast as uc
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Renderer, Soup, ball, bead, box, camera, capsule, place, rgb, rx, torus, tube, v3
from channels.stories.toon.film import FPS, Shot, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from mahanavi.content import muhurta_today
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
        self.marks = {}
        self.cuts = [0.0] + [s - 0.25 for s in cues["starts"][1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.cache: dict = {}
        self.words = []
        for scene in scenes:
            name = scene["key"]
            times = [t - self.cut(name) for t in cues[name]]
            times[0] = 0.0
            self.marks[name] = times
            for i, part in enumerate(scene["show"]):
                until = times[i + 1] if i + 1 < len(times) else None
                extra = {"big_max": 136, "bottom": 905} if kind == "rasi" else {}
                self.say(name, times[i], until, words(part["head"], part["big"], part.get("small", ""), **extra), 0.35)

    # -------------------------------------------- pond (muhurtas)
    def pond_set(self) -> Soup:
        def build():
            s = homes.ground(rgb(66, 160, 190), rgb(48, 128, 170), zs=(-9.0, 9.0), y=-0.02, seed=3)
            s.extend(homes.ground(rgb(112, 160, 70), rgb(92, 140, 60), zs=(-30.0, -8.6), seed=4))
            s.extend(homes.hills(-28.0, 8, (96, 130, 140)))
            s.extend(sc.gopuram(-2.6, -13.0, 0.9))
            for x, z, k in ((3.2, -10.0, 1.3), (4.4, -13.0, 1.5), (-5.0, -10.5, 1.2)):
                s.extend(uc.tree((x, 0, z), k, int(k * 10)))
            s.extend(homes.palm(-3.3, -9.0, 3.6, 0.2, 5))
            rng = np.random.default_rng(4)
            for _ in range(150):  # reeds and bulrushes along both sides
                side = 1 if rng.random() < 0.5 else -1
                x, z = side * rng.uniform(0.95, 3.4), rng.uniform(-8.4, 1.0)
                top, lean = rng.uniform(0.45, 1.5), rng.uniform(-0.2, 0.2)
                s.add(tube([v3(x, 0, z), v3(x + lean * 0.4, top * 0.6, z), v3(x + lean, top, z)], [0.022, 0.016, 0.005],
                           sides=5), rgb(70, 140, 60) * rng.uniform(0.8, 1.25), cast.FOLIAGE)
                if rng.random() < 0.22:
                    s.add(capsule((x + lean, top - 0.20, z), (x + lean, top + 0.04, z), 0.038, 0.038, sides=8), rgb(146, 84, 44))
            for x, z, k in ((-0.62, -1.5, 0.9), (0.70, -2.4, 1.0), (-0.15, -3.8, 1.1), (0.9, -5.5, 1.0), (-1.1, -6.0, 1.1),
                            (-0.95, 0.35, 0.8), (1.05, -0.4, 0.8)):
                s.extend(uc.lotus_float((x, 0.01, z), k * 0.72))
            return s

        return self.kept("pond", build)

    def scenery(self, t: float, look: dict, k: int, u: float, d: float) -> Shot:
        a = ease(u / max(d, 0.1))
        side = (-1, 1)[k % 2]
        eye = mix((0.20 * side, 1.58, 4.6), (-0.12 * side, 1.52, 4.3), a)
        shot = Shot(eye, (0.0, 1.38, 0.0), 40, focus=(0, 0.4, 0), reach=5.5)
        shot.look = look
        shot.add(self.pond_set())
        for i in range(6):  # ripples widening on the water
            x, z = ((-0.3, 0.8), (0.55, -0.9), (-0.6, -2.6), (0.2, -0.2), (0.8, 1.2), (-0.9, -4.0))[i]
            g = (t * 0.35 + i / 6) % 1.0
            shot.add(put(torus_soup(0.10 + 0.42 * g, 0.006 * (1 - g) + 0.001), (x, 0.012, z), 0.0))
        return shot

    def pond(self, k: int, t: float, u: float, d: float) -> Shot:
        return self.scenery(t, sky_at(self.sun_at(t)[0]), k, u, d)

    def rasi(self, k: int, t: float, u: float, d: float) -> Shot:
        shot = self.scenery(t, vf.NIGHT if self.order[k] != "close" else DAWN, k, u, d)
        rng = np.random.default_rng(12)
        stars = Soup()
        for i in range(90):
            p = v3(rng.uniform(-9, 9), rng.uniform(1.6, 7.5), rng.uniform(-16.0, -11.0))
            stars.add(bead(p, 0.030 + 0.018 * math.sin(t * 3 + i)), rgb(255, 244, 200), cast.FLAT)
        shot.add(stars)
        return shot

    # -------------------------------------------- the sun over the day (muhurtas)
    def day(self, date: str) -> None:
        """where the sun stands in every scene: parts of (from second, to second, first hour, last hour, good)"""
        f = muhurta_today.facts(dt.date.fromisoformat(date))
        rise, sett = (minutes(x) for x in re.findall(r"\d+:\d\d [AP]M", f["sun"]))
        self.rise, self.sett = rise, sett
        part = lambda text: tuple((minutes(x) - rise) / (sett - rise) for x in text.split(" - "))
        self.track = []
        for k, name in enumerate(self.order):
            a, b = self.cuts[k], self.cuts[k + 1]
            if name == "shubha":
                mid = a + self.marks[name][1]
                self.track += [(a, mid, *part(f["good"][0][1]), True), (mid, b, *part(f["good"][1][1]), True)]
            elif name == "hook":
                self.track.append((a, b, -0.04, 0.13, None))
            elif name == "close":
                self.track.append((a, b, 0.55, 1.0, None))
            else:
                spans = [part(x) for x in f[name].split(", ")]
                step = (b - a) / len(spans)
                self.track += [(a + i * step, a + (i + 1) * step, *sp, False) for i, sp in enumerate(spans)]
        self.ends = vf.layer(self.paint_ends)

    def paint_ends(self, d) -> None:
        for x, label, hour in ((200, "సూర్యోదయం", self.rise), (778, "సూర్యాస్తమయం", self.sett)):
            for y, text, size in ((1236, label, 46), (1298, clock(hour), 56)):
                d.text((x, y), text, font=font(size, 800), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)

    def sun_at(self, t: float):
        """(how far through the day, the part now showing)"""
        i = max(i for i, p in enumerate(self.track) if t >= p[0] - 1e-6)
        a, b, f0, f1, good = self.track[i]
        glide = min(0.9, (b - a) / 3)
        if i and t - a < glide:  # the sun travels from where it was
            return mix1(self.track[i - 1][3], f0, ease((t - a) / glide)), self.track[i]
        return mix1(f0, f1, ease((t - a - glide) / max(0.1, b - a - glide - 0.4))), self.track[i]

    def draw_day(self, image: np.ndarray, t: float) -> None:
        f, (_, _, f0, f1, good) = self.sun_at(t)
        cx, cy, rx_, ry_ = 540, 1180, 420, 350
        for i in range(36):
            cv2.ellipse(image, (cx, cy), (rx_, ry_), 0, 180 + i * 5, 182.6 + i * 5, (255, 255, 255), 5, cv2.LINE_AA)
        if good is not None:
            colour = (60, 200, 40) if good else (40, 40, 230)
            cv2.ellipse(image, (cx, cy), (rx_, ry_), 0, 180 + 180 * f0, 180 + 180 * f1, (255, 255, 255), 44, cv2.LINE_AA)
            cv2.ellipse(image, (cx, cy), (rx_, ry_), 0, 180 + 180 * f0, 180 + 180 * f1, colour, 32, cv2.LINE_AA)
        x = int(cx - rx_ * math.cos(math.pi * f))
        y = int(cy - ry_ * math.sin(math.pi * f))
        glow(image, x, y, 170, 0.75)
        for i in range(16):
            a = i * math.tau / 16 + t * 0.5
            out = 52 if i % 2 else 66
            cv2.line(image, (int(x + 38 * math.cos(a)), int(y + 38 * math.sin(a))),
                     (int(x + out * math.cos(a)), int(y + out * math.sin(a))), (40, 180, 255), 7, cv2.LINE_AA)
        cv2.circle(image, (x, y), 32, (40, 170, 255), -1, cv2.LINE_AA)
        cv2.circle(image, (x, y), 23, (120, 232, 255), -1, cv2.LINE_AA)
        self.ends.over(image)

    # -------------------------------------------- the zodiac wheel (rasi phalalu)
    def draw_wheel(self, image: np.ndarray, k: int, t: float) -> None:
        key = self.order[k]
        now = int(key[1:]) if key[1:].isdigit() else None
        if now is None:
            turn, shown = t * 0.8 if key == "hook" else 12 + (t - self.cuts[k]) * 0.5, None
        else:
            turn = now - 1 + ease((t - self.cuts[k]) / 0.8)
            shown = now
        cx, cy, r = 540, 1240, 250
        glow(image, cx, cy, 270, 0.35)
        cv2.circle(image, (cx, cy), r, (60, 190, 245), 6, cv2.LINE_AA)
        cv2.circle(image, (cx, cy), r - 92, (60, 190, 245), 3, cv2.LINE_AA)
        for i in range(12):
            a = -math.pi / 2 + (i - turn) * math.tau / 12
            x, y = int(cx + r * math.cos(a)), int(cy + r * math.sin(a))
            on = i == shown
            if on:
                glow(image, x, y, 130, 0.9)
            vf.stamp(image, sign(i, on), x, y, 1.25 if on else 0.92)
        vf.stamp(image, sign(shown if shown is not None else int(t * 1.5) % 12, True), cx, cy, 1.8)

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
        path = {"hook": ((-1.4, 3.3, 9.6), (0.3, 2.0, 7.4), (0, 1.75, 0), (0, 1.80, 0)),
                "sloka": ((-2.2, 1.9, 6.6), (1.6, 1.9, 6.4), (-0.3, 1.80, -1.0), (0.3, 1.80, -1.0)),
                "meaning": ((0.7, 1.95, 6.4), (0.2, 1.85, 5.4), (0, 1.80, 0), (0, 1.85, 0)),
                "lesson": ((-0.3, 1.85, 4.7), (0.15, 1.90, 3.9), (-0.30, 1.90, 0), (-0.20, 1.95, 0))}
        e0, e1, t0, t1 = path.get(key, path["meaning"])
        shot = Shot(mix(e0, e1, a), mix(t0, t1, a), 40, focus=(0, 1.2, 0), reach=5.0)
        shot.look = vf.GOLDEN if key != "lesson" else EVENING
        shot.add(self.field_set())
        for i, x in enumerate((-3.4, -2.3, 2.3, 3.4)):
            shot.add(vc.flag(t, (x, 0, -3.0 - (i % 2)), 2.3, rgb(236, 130, 30) if x < 0 else rgb(186, 30, 46), i))
        sun = (-1.6, 2.6, -18.0)
        shot.add(vc.sun_disc(t, sun, 0.9))
        shot.glows.append((sun, 4.0, 0.55))
        yaw = 1.02
        car = Soup()
        car.add(box((0, 0.57, -0.08), (0.66, 0.09, 0.86)), rgb(236, 186, 60))
        car.add(box((0, 0.66, 0.34), (0.62, 0.14, 0.05)), rgb(206, 36, 40))
        car.add(capsule((-0.44, 0.40, -0.05), (0.44, 0.40, -0.05), 0.03, 0.03), rgb(150, 100, 44))
        car.add(tube([v3(0, 0.50, 0.30), v3(0, 0.55, 1.05)], 0.028, sides=8), rgb(150, 100, 44))
        for x in (-0.40, 0.40):
            car.extend(vc.wheel((0, 0, 0), 0.34, 0.0).moved(place((x, 0.40, -0.05), math.pi / 2)))
        arjuna = vc.person(t, "down", "fold" if key != "lesson" else "raise", skin=cast.FAIR, crown_k=1.0, dhoti=rgb(214, 60, 40),
                           sash=rgb(36, 110, 96), nod=0.14 + 0.03 * math.sin(t))
        car.extend(put(arjuna, (0.0, 0.62, -0.42), 0.45 - yaw, 0.86))
        car.extend(put(vc.bow(t), (0.10, 0.66, -0.56), -yaw, 0.80))
        car.extend(put(kc.krishna(t, "teach", nod=0.05 * math.sin(t * 1.6)), (0.0, 0.62, 0.24), -0.40 - yaw, 0.86))
        car.extend(vc.flag(t, (0.0, 0.62, -0.50), 2.0, rgb(255, 150, 20), 2.0))
        shot.add(put(car, (-0.38, 0, -0.1), yaw))
        for i, x in enumerate((-0.22, 0.22)):  # two white horses before the chariot, pawing
            at = (-0.38 + x * math.cos(yaw) + 0.98 * math.sin(yaw), 0, -0.1 - x * math.sin(yaw) + 0.98 * math.cos(yaw))
            shot.add(put(vc.horse(t, gallop=0.14, phase=i * 2.4), at, yaw, 0.80))
        dust = Soup()
        for i in range(26):  # dust on the wind
            x = ((i * 0.63 + t * 0.45) % 8.0) - 4.0
            dust.add(ball((x, 0.10 + 0.05 * (i % 3), 1.2 - (i % 7) * 0.6), (0.035, 0.025, 0.03), detail=(6, 4)), rgb(226, 176, 110))
        shot.add(dust)
        return shot

    # -------------------------------------------- one frame
    def picture(self, k: int, t: float) -> np.ndarray:
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        if self.kind == "rasi":
            return self.night_pond(k, t)
        shot = getattr(self, self.kind)(k, t, u, d)
        vp = camera(shot.eye, shot.target, shot.fov)
        image = self.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
        self.shine(image, vp, shot)
        if self.kind == "pond":
            self.draw_day(image, t)
        return image

    def night_pond(self, k: int, t: float) -> np.ndarray:
        """the rasi background: the pond is drawn once per sky, then ripples, stars and the wheel move on it"""
        key = "dawn" if self.order[k] == "close" else "night"
        if key not in self.cache:
            shot = self.rasi(0 if key == "night" else 0, 0.0, 0.0, 1.0) if key == "night" else self.scenery(0.0, DAWN, 0, 0.0, 1.0)
            vp = camera(shot.eye, shot.target, shot.fov)
            self.cache[key] = self.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus,
                                                   shot.reach, shot.look)
        zoom = 1.025 + 0.025 * math.sin(t * 0.22)
        image = cv2.warpAffine(self.cache[key], np.float32([[zoom, 0, 540 * (1 - zoom)], [0, zoom, 960 * (1 - zoom)]]),
                               (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        rng = np.random.default_rng(5)
        for i in range(46):  # twinkling stars
            x, y = int(rng.uniform(20, W - 20)), int(rng.uniform(30, 520))
            a = 0.5 + 0.5 * math.sin(t * 2.6 + i * 1.7)
            glow(image, x, y, int(8 + 12 * a), 0.35 + 0.55 * a)
        for i in range(9):  # ripples widening on the water
            x, y = int(rng.uniform(80, W - 80)), int(rng.uniform(1520, 1860))
            g = (t * 0.33 + i / 9) % 1.0
            over = image[y - 40:y + 40, x - 110:x + 110]
            ring = over.copy()
            cv2.ellipse(ring, (110, 40), (int(12 + 92 * g), int(4 + 30 * g)), 0, 0, 360, (255, 245, 225), 3, cv2.LINE_AA)
            cv2.addWeighted(ring, 1 - g, over, g, 0, dst=over)
        self.draw_wheel(image, k, t)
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


def minutes(text: str) -> int:
    return dt.datetime.strptime(text.strip(), "%I:%M %p").hour * 60 + int(text.strip().split(":")[1][:2])


def clock(m: int) -> str:
    return f"{(m // 60 - 1) % 12 + 1}:{m % 60:02d}"


def mix1(a: float, b: float, x: float) -> float:
    return a + (b - a) * x


def sky_at(f: float) -> dict:
    """the sky for this part of the day: dawn, clear morning, evening"""
    stops = ((0.0, DAWN), (0.25, MORNING), (0.65, MORNING), (1.0, EVENING))
    f = min(1.0, max(0.0, f))
    for (a, one), (b, two) in zip(stops, stops[1:]):
        if f <= b:
            x = (f - a) / (b - a)
            return {key: one[key] + (two[key] - one[key]) * x for key in one}
    return EVENING


def glow(image: np.ndarray, x: int, y: int, r: int, strength: float) -> None:
    x0, x1, y0, y1 = max(0, x - r), min(W, x + r), max(0, y - r), min(H, y + r)
    gx = (np.arange(x0, x1, dtype=np.float32) - x) / r
    gy = (np.arange(y0, y1, dtype=np.float32) - y) / r
    fall = np.clip(1 - np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2), 0, 1) ** 2
    light = (fall[..., None] * np.array([60, 190, 255], np.float32) * strength).astype(np.uint8)
    image[y0:y1, x0:x1] = cv2.add(image[y0:y1, x0:x1], light)


@functools.lru_cache(maxsize=None)
def sign(i: int, on: bool) -> np.ndarray:
    """a zodiac sign on its round plate, premultiplied BGRA"""
    size = 132
    img = Image.new("RGBA", (size * 2, size * 2))
    d = ImageDraw.Draw(img)
    d.ellipse([8, 8, size * 2 - 8, size * 2 - 8], fill=(120, 20, 40, 255) if on else (36, 28, 90, 255),
              outline=(255, 208, 80, 255), width=14)
    face = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 150)
    d.text((size, size), chr(0x2648 + i), font=face, fill=(255, 226, 110, 255) if on else (235, 235, 255, 255), anchor="mm")
    rgba = np.asarray(img.resize((size, size), Image.LANCZOS)).astype(np.float32)
    rgba[..., :3] *= rgba[..., 3:] / 255
    return rgba[..., [2, 1, 0, 3]].round().astype(np.uint8)


def torus_soup(r: float, thick: float) -> Soup:
    s = Soup()
    s.add(torus((0, 0, 0), r, thick, n=40, k=5), rgb(206, 240, 250), cast.FLAT)
    return s


# ---------------------------------------------------------------- sound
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
        film.day(args.date)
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
