"""The mother and son short film (owner, 2026-12-30: movie style, emotions, hook, viewers asked to take part).
Built on the Asuya film's people, subtitles and camera. The cover never shows which rasis. Posts nothing.

  python3 -m channels.stories.toon.amma_movie timing|stills|render|cover --dir out/amma [--at cold:0.2,luck:0.5]
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import resample_poly

from channels.stories import gelupu_film as g
from channels.stories.toon import asuya_movie as am
from channels.stories.toon import cast, homes, office, trance
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, camera, rx
from channels.stories.toon.film import put
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon.shore import DAY

am.STORY = Path(__file__).parents[1] / "amma_koduku.json"
W, H, HAIR, WHITE_C, SKIN, FLAT = am.W, am.H, am.HAIR, am.WHITE_C, am.SKIN, am.FLAT
person, rgb = am.person, am.rgb

am.WHO.update({
    "amma": {"top": (150, 40, 90), "bottom": (60, 130, 110), "kind": "woman", "bun": True, "bindi": True, "hair": rgb(96, 88, 88)},
    "young": {"top": (200, 40, 70), "bottom": (240, 190, 60), "kind": "woman", "bun": True, "bindi": True},
    "nanna": {"top": (240, 236, 226), "bottom": (240, 232, 210), "kind": "dhoti", "moustache": HAIR},
    "son": {"top": (50, 110, 170), "moustache": HAIR},
})


def baby(x=0.0, y=0.93, z=0.25) -> Soup:
    s = Soup()
    s.add(ball((x + 0.03, y, z), (0.19, 0.085, 0.09)), rgb(250, 214, 90))
    s.add(ball((x - 0.16, y + 0.04, z), (0.072, 0.072, 0.068)), rgb(240, 186, 150))
    for dx in (-0.025, 0.020):
        s.add(box((x - 0.165 + dx, y + 0.052, z + 0.068), (0.018, 0.005, 0.004)), am.INK, FLAT)
    return s


class Film(am.Film):
    CARDS = {"cold": "రాత్రి 12:00", "birth": "చాలా ఏళ్ళ క్రితం", "moon": "జ్యోతిష్యం", "city": "పట్నంలో",
             "message": "అమ్మ వాయిస్ మెసేజ్", "go": "ఆ రాత్రి", "door": "తెల్లవారింది"}
    MEDAL = {"one": (1, "వృషభం"), "two": (3, "కర్కాటకం"), "three": (11, "మీనం")}

    # -------- places
    def room(self, shot, night=False):
        shot.add(self.kept(f"room{night}", lambda: homes.room_set(night=night)))

    def yard(self, shot):
        shot.add(self.kept("home", lambda: homes.home_set()))

    def son(self, t, **kw):
        return self.who(t, "son", **kw)

    def tears(self, body: Soup, t: float, y: float = 1.31) -> Soup:
        for sx in (-1, 1):
            fall = ((t * 0.45 + (0.5 if sx > 0 else 0.0)) % 1.0) * 0.11
            body.add(ball((sx * 0.085, y - fall, 0.185), (0.013, 0.022, 0.010)), rgb(150, 210, 255), FLAT)
        return body

    def waiting(self, shot, t, mood="worried", closed=None):
        self.room(shot, night=True)
        shot.add(am.chair((0, 0, -0.05)))
        kw = {} if closed is None else {"closed": closed}
        shot.add(put(self.who(t, "amma", sit=0.24, mood=mood, left="phone", right="phone", nod=0.22 if closed else 0.08, **kw),
                     (0, 0, -0.02)))
        shot.add(am.phone_prop((0.0, 0.76, 0.34)))

    # -------- scenes
    def sc_cold(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.45)
        if i == 0:
            shot = self.cam(vf.NIGHT, (1.3, 1.9, 4.2), (0.8, 1.6, 3.2), k, (0.0, 1.0, 0.0), fov=38)
        else:
            shot = self.cam(vf.NIGHT, (0.25, 1.30, 1.8), (0.1, 1.28, 1.35), k, (0.0, 1.10, 0.0), fov=30)
        self.waiting(shot, t)
        return shot

    def sc_hook(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        shot = self.cam(vf.NIGHT, (0.0, 1.7, 4.4), (0.0, 1.55, 3.6), k if i == 0 else 1.0, (0.0, 1.15, 0.0), fov=38)
        self.waiting(shot, t, "sad")
        return shot

    def over_hook(self, image, t, u, d):
        for n, x in enumerate((230, 540, 850)):
            when = 0.5 + n * 0.45
            if u < when:
                continue
            key = ("q",)
            if key not in self.cache:
                layer = Image.new("RGBA", (W, H))
                dr = ImageDraw.Draw(layer)
                dr.ellipse([400, 460, 680, 740], fill=(60, 14, 70, 235), outline=(250, 196, 70, 255), width=12)
                dr.text((540, 600), "?", font=vf.font(170, 800), fill=(255, 224, 90), anchor="mm")
                self.cache[key] = self.flatten(layer)
            (x0, y0, x1, y1), colour, a = self.cache[key]
            bob = int(16 * math.sin(t * 3 + n * 2))
            self.over(image, ((x0 + x - 540, y0 - 140 + bob, x1 + x - 540, y1 - 140 + bob), colour, a), min(1.0, (u - when) * 4))
        return image

    def newborn(self, shot, t, talk=False, father=True):
        self.yard(shot)
        holder = self.who(t, "young", mood="happy", left="fold", right="fold", talk=talk, nod=0.14)
        holder.extend(baby())
        shot.add(put(holder, (0.05, 0, 0.3), 0.0))
        if father:
            shot.add(put(self.who(t, "nanna", mood="happy", right="chest"), (-0.62, 0, 0.15), 0.45))
        shot.add(cast.petals(t * 0.35))

    def sc_birth(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.GOLDEN, (1.4, 2.0, 5.0), (0.3, 1.6, 4.0), k, (-0.2, 0.95, 0.1), fov=38)
        else:  # the child, from above her shoulder
            shot = self.cam(vf.GOLDEN, (0.55, 1.95, 2.3), (0.3, 1.75, 1.95), k, (-0.02, 1.02, 0.45), fov=32)
        self.newborn(shot, t)
        return shot

    def sc_joy(self, t, u, d):
        shot = self.cam(vf.GOLDEN, (0.35, 1.30, 2.3), (0.1, 1.28, 1.95), u / d, (0.03, 1.12, 0.4), fov=30)
        self.newborn(shot, t, talk=True, father=False)
        return shot

    def sc_moon(self, t, u, d):
        shot = self.cam(vf.NIGHT, (0.0, 0.9, 4.6), (0.0, 1.0, 3.9), u / d, (0.0, 1.45, 0.0), fov=42)
        shot.add(self.kept("yardground", lambda: homes.ground(rgb(60, 60, 96), rgb(46, 46, 80), seed=12)))
        shot.add(self.kept("moonhills", lambda: homes.hills(-20.0, 9, (50, 56, 100))))
        s = Soup()
        s.add(ball((0.0, 2.45, -1.6), (0.62, 0.62, 0.10), detail=(40, 30)), rgb(255, 244, 204), FLAT)
        for dx, dy, r in ((-0.2, 0.15, 0.11), (0.22, -0.1, 0.08), (0.02, -0.28, 0.06)):
            s.add(ball((dx, 2.45 + dy, -1.49), (r, r, 0.02)), rgb(232, 218, 176), FLAT)
        shot.add(s)
        shot.glows.append(((0.0, 2.45, -1.4), 1.3, 0.55))
        holder = self.who(t, "young", mood="happy", left="fold", right="fold", nod=-0.12)
        holder.extend(baby())
        shot.add(put(holder, (0.0, 0, 0.3), 0.0))
        return shot

    def sc_one(self, t, u, d):  # he wants to give her a home
        shot = self.cam(DAY, (0.5, 1.8, 4.6), (0.0, 1.6, 4.0), u / d, (0.0, 1.2, 0.1), fov=40)
        self.yard(shot)
        shot.add(put(self.son(t, mood="happy", left="give", right="give"), (-0.5, 0, 0.35), 0.8))
        shot.add(office.house_model((-0.12, 0.84, 0.62), 0.55))
        shot.add(put(self.who(t, "amma", mood="happy", right="chest"), (0.52, 0, 0.3), -0.75))
        return shot

    def sc_two(self, t, u, d):  # he reads her face
        i, k, _ = self.parts(u, d, 0.52)
        if i == 0:
            shot = self.cam(vf.GOLDEN, (0.0, 1.55, 3.6), (0.0, 1.45, 3.1), k, (0.0, 1.12, 0.1), fov=36)
        else:
            shot = self.cam(vf.GOLDEN, (-0.75, 1.42, 1.9), (-0.6, 1.40, 1.6), k, (0.38, 1.28, 0.2), fov=32)
        self.yard(shot)
        shot.add(put(self.who(t, "amma", mood="sad" if i == 0 else "happy", left="chest"), (0.42, 0, 0.2), -0.95))
        shot.add(put(self.son(t, mood="worried" if i == 0 else "happy", right="out"), (-0.42, 0, 0.3), 0.95))
        return shot

    def sc_three(self, t, u, d):  # her word is a blessing
        shot = self.cam(vf.GOLDEN, (-0.4, 1.5, 4.4), (0.0, 1.5, 3.8), u / d, (0.0, 1.05, 0.1), fov=40)
        self.yard(shot)
        shot.add(put(self.son(t, mood="calm", left="fold", right="fold", nod=0.3, closed=True), (-0.4, 0, 0.35), 1.0))
        shot.add(put(self.who(t, "amma", mood="happy", left="raise"), (0.4, 0, 0.25), -0.9))
        shot.add(cast.petals(u * 0.5))
        return shot

    def over_medal(self, image, name, u):
        r, word = self.MEDAL[name]
        if u < 0.9:
            return image
        key = ("medal", name)
        if key not in self.cache:
            layer = Image.new("RGBA", (W, H))
            mark = g.Film.medal(self, r).resize((300, 300), Image.LANCZOS)
            layer.paste(mark, (390, 250), mark)
            dr = ImageDraw.Draw(layer)
            f = vf.font(90, 800)
            wide = f.getlength(word) + 90
            dr.rounded_rectangle([540 - wide / 2, 560, 540 + wide / 2, 690], radius=62, fill=(116, 18, 34, 240),
                                 outline=(240, 186, 60, 255), width=6)
            dr.text((540, 625), word, font=f, fill=(255, 224, 90), anchor="mm")
            self.cache[key] = self.flatten(layer)
        return self.over(image, self.cache[key], min(1.0, (u - 0.9) * 3))

    def over_one(self, image, t, u, d):
        return self.over_medal(image, "one", u)

    def over_two(self, image, t, u, d):
        return self.over_medal(image, "two", u)

    def over_three(self, image, t, u, d):
        return self.over_medal(image, "three", u)

    def sc_turn(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.STORM, (0.3, 1.35, 2.2), (0.1, 1.32, 1.6), k, (0.0, 1.18, 0.2), fov=32)
        else:
            shot = self.cam(vf.STORM, (0.0, 1.6, 3.4), (0.0, 2.2, 5.6), k, (0.0, 0.95, 0.2), fov=40)
        self.yard(shot)
        shot.add(put(self.who(t, "amma", mood="worried", left="chest", right="chest"), (0.0, 0, 0.2), 0.0))
        return shot

    def office_desk(self, shot, t, mood, talk=False, left="lap", right="give", held=False, nod=0.05):
        shot.add(self.kept("office", office.office_set))
        shot.add(office.office_chair((0.0, 0, -0.05)))
        shot.add(office.desk((0.0, 0, 0.55)))
        shot.add(put(office.laptop(), (-0.25, 0.77, 0.55), math.pi, 1.0))
        shot.add(put(self.son(t, sit=0.24, mood=mood, talk=talk, left=left, right=right, nod=nod), (0.0, 0, -0.02)))
        if held:
            shot.add(am.phone_prop((0.225, 1.05, 0.19)))

    def sc_city(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.5)
        if i == 0:  # the bus to the city
            shot = self.cam(DAY, (-1.5, 2.1, 7.4), (0.0, 1.9, 6.8), k, (0.0, 0.9, 0.0), fov=42)
            shot.add(self.kept("road", homes.road_set))
            shot.add(put(office.bus(), (-1.6 + 3.2 * k, 0, -0.2), math.pi / 2, 0.8))
            return shot
        shot = self.cam(DAY, (1.2, 1.7, 3.6), (0.7, 1.55, 3.0), k, (0.0, 0.95, 0.2), fov=38)
        self.office_desk(shot, t, "calm", left="give")
        return shot

    def sc_call(self, t, u, d):
        shot = self.cam(DAY, (0.35, 1.35, 2.2), (0.15, 1.32, 1.7), u / d, (0.0, 1.14, 0.1), fov=32)
        self.room(shot)
        shot.add(put(self.who(t, "amma", mood="happy", talk=True, right="think", left="chest"), (0.0, 0, 0.1), 0.0))
        shot.add(am.phone_prop((0.21, 1.27, 0.10)))
        return shot

    def sc_busy(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.62)
        if i == 0:
            shot = self.cam(vf.STORM, (0.3, 1.3, 2.4), (0.15, 1.28, 1.9), k, (0.0, 1.05, 0.1), fov=34)
            self.office_desk(shot, t, "angry", talk=True, right="think", held=True)
        else:  # the phone goes down on the desk
            shot = self.cam(vf.STORM, (0.45, 1.75, 1.7), (0.4, 1.6, 1.45), k, (0.2, 0.8, 0.55), fov=34)
            self.office_desk(shot, t, "calm", left="give")
            shot.add(put(am.phone_prop((0, 0, 0)).moved(cast.about((0, 0, 0), rx(-math.pi / 2))), (0.3, 0.78, 0.55), 0.3))
        return shot

    def sc_never(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.4)
        if i == 0:  # the clock runs on
            shot = self.cam(vf.NIGHT, (0.0, 1.75, 1.0), (0.0, 1.75, 0.4), k, (0.0, 1.75, -1.4), fov=34)
            self.room(shot, night=True)
            shot.add(office.clock((0.0, 1.75, -1.2), 9.0 + 3.0 * k, 0.28))
            return shot
        shot = self.cam(vf.NIGHT, (0.9, 1.5, 2.6), (0.3, 1.3, 1.8), k, (0.0, 1.0, 0.0), fov=34)
        self.waiting(shot, t, "sad", closed=True)
        return shot

    def sc_message(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.26, 0.74)
        if i == 1:  # what he hears: her, alone at home
            shot = self.cam(am.SEPIA, (0.35, 1.32, 2.0), (0.1, 1.30, 1.55), k, (0.0, 1.14, 0.0), fov=30)
            self.room(shot, night=True)
            shot.add(put(self.who(t, "amma", mood="sad", talk=True, left="chest", right="think"), (0.0, 0, 0.0), 0.0))
            shot.add(am.phone_prop((0.21, 1.27, 0.05)))
            return shot
        shot = self.cam(vf.NIGHT, (0.8, 1.5, 2.6), (0.35, 1.35, 1.9), k, (0.0, 1.0, 0.1), fov=34)
        self.office_desk(shot, t, "worried" if i == 0 else "sad", left="lap", right="think", held=True, nod=0.15)
        return shot

    def sc_break(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.55)
        if i == 0:
            shot = self.cam(vf.STORM, (0.2, 1.28, 1.9), (0.05, 1.28, 1.45), k, (0.0, 1.14, 0.0), fov=30)
        else:
            shot = self.cam(vf.STORM, (0.6, 1.5, 2.6), (0.85, 1.7, 3.1), k, (0.0, 0.9, 0.2), fov=34)
        shot.add(self.kept("office", office.office_set))
        shot.add(office.office_chair((0.0, 0, -0.05)), office.desk((0.0, 0, 0.55)))
        body = self.son(t, sit=0.24, mood="sad", talk=True, left="chest", right="chest")
        shot.add(put(self.tears(body, t, 1.09), (0.0, 0, -0.02)))
        return shot

    def sc_go(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.6)
        shot = self.cam(vf.NIGHT, (-1.4, 2.1, 7.6), (0.6, 1.8, 6.8), k, (0.0, 0.9, 0.0), fov=42)
        shot.add(self.kept("road", homes.road_set))
        x = -2.4 + 3.8 * (u / d)
        shot.add(put(office.bus(), (x, 0, -0.2), math.pi / 2, 0.8))
        shot.glows.append(((x + 1.1, 0.6, 0.2), 0.5, 0.8))
        return shot

    def sc_door(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.5)
        if i == 0:  # his back, the door he grew up behind
            shot = self.cam(vf.GOLDEN, (0.5, 1.9, 4.6), (0.35, 1.7, 3.8), k, (0.0, 1.0, -0.4), fov=38)
            self.yard(shot)
            shot.add(put(self.son(t, mood="sad"), (0.0, 0, 0.9 - 0.5 * k), math.pi))
        else:
            shot = self.cam(vf.GOLDEN, (0.2, 1.3, 2.6), (0.05, 1.28, 2.1), k, (0.0, 1.14, 0.3), fov=30)
            self.yard(shot)
            shot.add(put(self.tears(self.son(t, mood="sad", talk=True, right="chest"), t), (0.0, 0, 0.3), 0.0))
        return shot

    def sc_luck(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.30, 0.66)
        if i == 0:  # his eyes: she sees him
            shot = self.cam(vf.GOLDEN, (0.3, 1.32, 2.4), (0.1, 1.3, 1.9), k, (0.0, 1.16, 0.2), fov=30)
            self.yard(shot)
            shot.add(put(self.tears(self.who(t, "amma", mood="happy", talk=True, left="out", right="out"), t), (0.0, 0, 0.2), 0.0))
            return shot
        if i == 1:  # they meet
            shot = self.cam(vf.GOLDEN, (-0.3, 1.6, 3.8), (0.0, 1.45, 3.0), k, (0.0, 1.05, 0.2), fov=36)
        else:
            shot = self.cam(vf.GOLDEN, (0.9, 1.45, 2.2), (0.6, 1.4, 1.8), k, (0.0, 1.18, 0.2), fov=32)
        self.yard(shot)
        gap = 0.27 if i == 2 else 0.27 + 0.45 * max(0.0, 1 - k * 2)
        shot.add(put(self.tears(self.who(t, "amma", mood="happy", talk=True, left="out", right="out", closed=i == 2), t),
                     (gap, 0, 0.2), -math.pi / 2 + 0.25))
        shot.add(put(self.son(t, mood="sad", left="out", right="out", closed=True, nod=0.22), (-gap, 0, 0.25), math.pi / 2 - 0.25))
        shot.add(cast.petals(u * 0.4))
        return shot

    def sc_lesson(self, t, u, d):
        i, k, _ = self.parts(u, d, 0.5)
        if i == 0:  # he serves her food
            shot = self.cam(vf.GOLDEN, (0.0, 1.9, 4.2), (0.0, 1.7, 3.6), k, (0.0, 0.8, 0.1), fov=38)
        else:
            shot = self.cam(vf.GOLDEN, (-0.8, 1.4, 2.4), (-0.5, 1.35, 1.9), k, (0.45, 1.05, 0.0), fov=32)
        self.room(shot)
        shot.add(am.chair((0.55, 0, -0.15)), am.table((0.1, 0, 0.45), 1.3))
        shot.add(homes.plate((0.35, 0.67, 0.42)))
        shot.add(put(self.who(t, "amma", sit=0.24, mood="happy", left="lap", right="lap"), (0.55, 0, -0.12), -0.35))
        shot.add(put(self.son(t, mood="happy", right="give", lean=0.1), (-0.35, 0, -0.05), 0.85))
        return shot

    def sc_engage(self, t, u, d):
        shot = self.cam(vf.GOLDEN, (0.0, 1.6, 3.9), (0.0, 1.5, 3.3), u / d, (0.0, 1.05, 0.2), fov=38)
        self.yard(shot)
        shot.add(put(self.who(t, "amma", mood="happy", left="chest", right="think"), (0.34, 0, 0.3), -0.2))
        shot.add(am.phone_prop((0.40, 1.24, 0.52)))
        shot.add(put(self.son(t, mood="happy", right="wave"), (-0.38, 0, 0.25), 0.2))
        return shot

    def over_engage(self, image, t, u, d):
        key = ("ask",)
        if key not in self.cache:
            layer = Image.new("RGBA", (W, H))
            dr = ImageDraw.Draw(layer)
            dr.rounded_rectangle([130, 300, 910, 560], radius=60, fill=(255, 255, 255, 245), outline=(240, 186, 60, 255), width=8)
            dr.text((520, 380), "అమ్మ మిమ్మల్ని", font=vf.font(68, 800), fill=(116, 18, 34), anchor="mm")
            dr.text((520, 475), "ఏమని పిలుస్తుంది?", font=vf.font(68, 800), fill=(116, 18, 34), anchor="mm")
            dr.polygon([(300, 556), (360, 556), (280, 640)], fill=(255, 255, 255, 245))
            self.cache[key] = self.flatten(layer)
        return self.over(image, self.cache[key], min(1.0, u * 3))

    def ending(self, t, u, d):
        shot = self.cam(vf.GOLDEN, (0.0, 1.8, 5.0), (0.0, 1.5, 4.0), u / d, (0.0, 0.95, 0.0), fov=38)
        self.yard(shot)
        shot.add(put(self.who(t, "nanna", mood="happy", hair=am.GREY, moustache=am.GREY), (-0.75, 0, 0.0), 0.2))
        shot.add(put(self.son(t, mood="happy", right="wave"), (-0.15, 0, 0.25), 0.0))
        shot.add(put(self.who(t, "amma", mood="happy", left="chest"), (0.5, 0, 0.15), -0.15))
        shot.add(cast.petals(u * 0.9))
        return shot

    sc_end_yt = sc_end_meta = ending


def soundtrack(film: Film):
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def cut(name):
        return film.cuts[film.order.index(name)]

    bright, dark = ("F", "C", "Dm", "Bb"), ("Dm", "Bb", "Gm", "Am")
    p = trance.Part
    parts = [p(0.0, cut("birth"), dark, pad=1.2, bright=(0.15, 0.4), arp=0.3, step=2),
             p(cut("birth"), cut("one"), bright, pad=1.1, bright=(0.35, 0.65), arp=0.45, step=2),
             p(cut("one"), cut("turn"), bright, pad=0.9, bright=(0.55, 0.85), arp=0.7, bass=0.5, kick=0.4, beat="half"),
             p(cut("turn"), cut("busy"), dark, pad=1.0, bright=(0.3, 0.6), arp=0.5, bass=0.4),
             p(cut("busy"), cut("go"), dark, pad=1.4, bright=(0.12, 0.35), arp=0.25, step=2),
             p(cut("go"), cut("luck"), bright, pad=1.0, bright=(0.3, 0.7), arp=0.6, bass=0.6, kick=0.5, beat="half"),
             p(cut("luck"), n / rate, bright, pad=1.4, bright=(0.5, 0.9), arp=0.55, bass=0.4)]
    hits = [("impact", 0.02, 0.45), ("impact", cut("hook"), 0.5), ("swell", cut("one"), 1.2), ("impact", cut("turn"), 0.7),
            ("impact", cut("break"), 0.6), ("swell", cut("go"), 1.4), ("swell", cut("luck"), 1.4), ("crash", cut("luck"), 0.35)]
    music = trance.render(n / rate, parts, hits)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    music *= ducking(music, voice, rate, under=11.0)[:, None]
    fx = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)

    def add(at, piece, level):
        a = int(max(0.0, at) * rate)
        if a < n:
            fx[a: a + len(piece)] += piece[: n - a] * level

    for name in ("cold", "never"):
        at, end = cut(name), film.cuts[film.order.index(name) + 1]
        tick = (rng.uniform(-1, 1, int(rate * 0.012)) * np.linspace(1, 0, int(rate * 0.012)) ** 3).astype(np.float32)
        while at < end:
            add(at, tick, 0.16)
            at += 1.0
    for name in ("never", "break", "message"):
        beat, end = cut(name), film.cuts[film.order.index(name) + 1] - 0.4
        while beat < end:
            add(beat, rk.thump(rate, 100), 0.20)
            add(beat + 0.25, rk.thump(rate, 124), 0.14)
            beat += 1.0
    tt = np.arange(int(rate * 0.9)) / rate
    ring = (np.sin(2 * np.pi * 1180 * tt) * (np.sin(2 * np.pi * 14 * tt) > 0) * np.minimum(1, (0.9 - tt) * 8)).astype(np.float32)
    add(cut("call") - 0.1, ring, 0.05)
    both = voice + fx
    track = music + np.stack([both + 0.08 * room(voice, rate, 41), both + 0.08 * room(voice, rate, 42)], axis=1)
    edge = int(0.8 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


def cover(film: Film, out: Path) -> None:
    shot = film.cam(vf.GOLDEN, (0.0, 1.35, 3.0), (0.0, 1.35, 3.0), 0.0, (0.0, 1.0, 0.2), fov=40)
    film.yard(shot)
    shot.add(put(film.tears(person(0.0, **{**am.WHO["amma"], "left": "chest"}, mood="happy"), 0.3), (0.3, 0, 0.35), -0.3))
    shot.add(put(person(0.0, **{**am.WHO["son"], "left": "chest", "right": "chest"}, mood="happy"), (-0.33, 0, 0.3), 0.3))
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    image = Image.fromarray(cv2.cvtColor((frame * film.vignette).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(image)
    for text, y, size, colour in (("అమ్మకి అదృష్టం", 400, 130, vf.WHITE), ("తెచ్చే కొడుకు", 560, 134, vf.YELLOW)):
        f, size = vf.fitted(text, size, 960)
        d.text((540, y), text, font=f, fill=colour, anchor="mm", stroke_width=max(8, size // 9), stroke_fill=vf.INKED)
    d.rounded_rectangle([250, 1340, 830, 1500], radius=80, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 1420), "ఏ రాశి?", font=vf.font(104, 800), fill=vf.YELLOW, anchor="mm", stroke_width=4, stroke_fill=vf.INKED)
    image.convert("RGB").save(out, quality=93)


am.Film, am.soundtrack, am.cover = Film, soundtrack, cover

if __name__ == "__main__":
    raise SystemExit(am.main())
