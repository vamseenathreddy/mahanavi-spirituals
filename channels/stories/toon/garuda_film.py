"""Garuda and his mother Vinata (Mahabharata, Adi Parva) as a toon cartoon (owner, 2026-12-28): a son who
brought amrita itself to free his mother. A preview only: nothing here posts anything.

  python3 -m channels.stories.toon.garuda_film --dir out/garuda --end meta --out out/garuda/Garuda_Vinata.mp4
"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, family, srivaru_cast, trance
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.cast import FLAT, GOLD
from channels.stories.toon.engine import Renderer, Soup, ball, bead, bezier, capsule, frustum, lathe, place, rgb, ry, torus, tube, v3
from channels.stories.toon.film import Shot, ease, mix, put

WHITE, YELLOW, GOLD_T, PINK = vf.WHITE, vf.YELLOW, vf.GOLD_T, rk.PINK
SKIN = rgb(238, 170, 84)
WING, WING_DARK, WING_TIP = rgb(226, 120, 34), rgb(150, 66, 30), rgb(255, 208, 92)
NAGA = (rgb(52, 112, 70), rgb(30, 74, 96), rgb(92, 60, 110))


# ------------------------------------------------ figures
def wings(t: float, spread: float = 1.0, beat: float = 2.2, sides=(-1, 1)) -> Soup:
    """two great wings rooted at the shoulders; spread 0 is folded, 1 is open"""
    s = Soup()
    flap = math.sin(t * beat * math.tau / 2) * 0.34 * spread
    for sx in sides:
        root = v3(sx * 0.14, 0.98, -0.16)
        lift = 0.20 + 0.30 * spread + flap
        elbow = root + v3(sx * (0.20 + 0.42 * spread), 0.20 + lift * 0.45, -0.03)
        tip = elbow + v3(sx * (0.10 + 0.55 * spread), lift * 0.55 - 0.45 * (1 - spread), -0.02)
        arm = bezier(root, mix(root, elbow, 0.7) + v3(0, 0.10, 0), elbow, tip, 14)
        s.add(tube(arm, np.linspace(0.085, 0.025, 14), sides=10), WING_DARK)
        for row, (length, width, colour, back) in enumerate(((0.78, 0.075, WING, 0.0), (0.46, 0.080, WING_TIP, 0.03))):
            for i in range(1, 14):
                a = arm[i]
                out = (i / 13) ** 1.3
                end = a + v3(sx * out * 0.42 * (0.35 + spread), -length * (1.0 - 0.45 * out) + 0.30 * out * spread + 0.4 * flap * out, -0.02)
                quill = bezier(a, mix(a, end, 0.35) + v3(sx * 0.02, 0, 0), mix(a, end, 0.7), end, 8)
                s.add(tube(quill, width * np.array([0.5, 0.85, 1.0, 1.0, 0.9, 0.7, 0.45, 0.08]), sides=8,
                           flat_axis=(0, 0, 1), flat=0.20), colour if (i + row) % 4 else WING_DARK)
    return s


def garuda(t: float = 0.0, left="down", right="down", *, spread: float = 1.0, beat: float = 2.2, angry=False) -> Soup:
    """the eagle son: golden body, a crown, a curved beak and great wings; about 1.75 tall"""
    s = vc.person(t, left, right, skin=SKIN, dhoti=rgb(190, 40, 44), sash=rgb(46, 130, 80), crown_k=0.8, moustache=None,
                  angry=angry)
    s.add(tube(bezier((0, 1.315, 0.17), (0, 1.335, 0.26), (0, 1.29, 0.30), (0, 1.215, 0.255), 10),
               np.linspace(0.046, 0.004, 10), sides=10), rgb(250, 190, 40))
    s.extend(wings(t, spread, beat))
    return s


def flyer(t: float) -> Soup:
    """Garuda in level flight: the same figure, its wings beating down and up once it is laid forward"""
    s = vc.person(t, "out", "out", skin=SKIN, dhoti=rgb(190, 40, 44), sash=rgb(46, 130, 80), crown_k=0.8, moustache=None)
    s.add(tube(bezier((0, 1.315, 0.17), (0, 1.335, 0.26), (0, 1.29, 0.30), (0, 1.215, 0.255), 10),
               np.linspace(0.046, 0.004, 10), sides=10), rgb(250, 190, 40))
    stroke = 0.45 * math.sin(t * 7.0)
    for sx in (-1, 1):
        s.extend(wings(t, 1.0, 0.0, (sx,)).moved(cast.about((sx * 0.14, 0.98, -0.16), ry(sx * stroke))))
    return s


def indraloka(t: float) -> Soup:
    """the city of the gods: golden towers standing on clouds"""
    s = Soup()
    for x, z, high, wide in ((0.0, -1.2, 2.5, 0.85), (-1.15, -0.6, 1.7, 0.6), (1.15, -0.6, 1.7, 0.6), (-2.1, -1.4, 1.3, 0.5),
                             (2.1, -1.4, 1.3, 0.5)):
        s.extend(vc.tower(x, z, high, wide, (255, 232, 170), (240, 176, 40)))
        s.extend(vc.flag(t, (x, high + wide * 0.7, z), 0.7, rgb(236, 70, 90), x))
    s.extend(vc.clouds_under(t, 0.12, 41, 30, -0.4, 3.0, (255, 250, 244)))
    return s


def naga(t: float, at, colour, phase: float = 0.0, k: float = 1.0, look: float = 0.0) -> Soup:
    """a hooded serpent reared up on its coils"""
    s = Soup()
    x, y, z = at
    for i, r in enumerate((0.20, 0.155, 0.11)):
        s.add(torus((x, y + 0.055 + i * 0.075 * k, z), r * k, 0.055 * k, n=30, k=8), colour)
    sway = 0.08 * math.sin(t * 2.2 + phase)
    neck = bezier((x, y + 0.20 * k, z), (x - 0.12 * k, y + 0.45 * k, z - 0.05), (x + sway, y + 0.55 * k, z),
                  (x + sway + look * 0.1, y + 0.80 * k, z + 0.05), 14)
    body = s.add(tube(neck, np.linspace(0.075, 0.058, 14) * k, sides=12), colour)
    head = neck[-1]
    s.add(ball(head + v3(0, -0.02, -0.035) * k, (0.17 * k, 0.19 * k, 0.045 * k)), colour, oid=body)
    s.add(ball(head + v3(0, 0.03, 0.03) * k, (0.085 * k, 0.075 * k, 0.10 * k)), colour, oid=body)
    for sx in (-1, 1):
        s.add(bead(head + v3(sx * 0.042, 0.055, 0.115) * k, 0.018 * k), rgb(255, 226, 60), FLAT)
        s.add(bead(head + v3(sx * 0.042, 0.055, 0.132) * k, 0.007 * k), rgb(20, 10, 10), FLAT)
    flick = 0.5 + 0.5 * math.sin(t * 7 + phase)
    for sx in (-1, 1):
        s.add(tube([head + v3(0, 0.0, 0.12) * k, head + v3(sx * 0.03 * flick, -0.02, 0.19 + 0.05 * flick) * k],
                   0.006 * k, sides=4), rgb(220, 30, 50), FLAT)
    return s


def amrita(t: float, at, k: float = 1.0) -> Soup:
    """the golden pot of amrita with its light"""
    s = Soup()
    x, y, z = at
    prof = [(0.0, 0.0), (0.11, 0.0), (0.19, 0.09), (0.19, 0.18), (0.11, 0.27), (0.08, 0.31), (0.12, 0.36)]
    s.add(lathe([(r * k, h * k) for r, h in prof], (x, y, z), sides=28, smooth=True), GOLD)
    for h, r in ((0.09, 0.192), (0.19, 0.188)):
        s.add(torus((x, y + h * k, z), r * k, 0.008 * k, n=32, k=5), rgb(196, 40, 60))
    s.add(ball((x, y + 0.36 * k, z), (0.10 * k, 0.035 * k, 0.10 * k)), rgb(255, 250, 214), FLAT)
    for i in range(10):
        age = (t * 0.6 + i * 0.1) % 1.0
        a = i * 2.4
        s.add(bead(v3(x + math.cos(a) * 0.14 * k * (1 + age), y + (0.36 + 0.45 * age) * k, z + math.sin(a) * 0.1 * k),
                   0.014 * k * (1 - age) + 0.003), rgb(255, 240, 150), FLAT)
    return s


def grass(at, n: int = 60) -> Soup:
    s = Soup()
    rng = np.random.default_rng(11)
    x, y, z = at
    for _ in range(n):
        a = v3(x + rng.uniform(-0.34, 0.34), y, z + rng.uniform(-0.18, 0.18))
        s.add(frustum(a, a + v3(rng.uniform(-0.09, 0.09), rng.uniform(0.10, 0.22), 0), 0.010, 0.001, sides=4), rgb(96, 168, 70))
    return s


def mountains(shift: float = 0.0, shake: float = 0.0) -> Soup:
    s = Soup()
    for i in range(9):
        rng = np.random.default_rng(20 + i)
        x = (i * 2.7 + shift) % 24.3 - 12.15
        s.extend(put(cast._mountain(rng, 0.0, 0.0, 1.7, 2.6 + (i % 3) * 0.7), (x + shake * math.sin(i * 7.0), 0.0, -9.0 - (i % 2) * 2.5), 0.0, 1.0))
    return s


def puffs(t: float, speed: float) -> Soup:
    """clouds that rush down and away past a flier"""
    s = Soup()
    rng = np.random.default_rng(31)
    for i in range(16):
        x, y, z = rng.uniform(-3.4, 3.4), rng.uniform(0.0, 7.0), rng.uniform(-4.0, -0.9)
        y = (y - t * speed) % 7.0 - 2.2
        x = x + (t * speed * 0.35 + i) % 1.4 - 0.7
        s.extend(cast._cloud(np.random.default_rng(i), x, y, z, 0.36))
    return s


def speed_lines(image: np.ndarray, t: float, strength: float = 0.75) -> None:
    def draw(c):
        for i in range(34):
            x = (i * 197) % 1080
            if 330 < x < 750 and i % 3:  # leave the flier clear
                continue
            y = (t * (2300 + 90 * (i % 7)) + i * 431) % 2500 - 300
            c.set_source_rgba(1, 0.98, 0.92, strength * (0.35 + 0.5 * ((i % 5) / 4)))
            c.set_line_width(3 + i % 4)
            c.set_line_cap(1)
            c.move_to(x, y)
            c.line_to(x - 24, y + 190 + 30 * (i % 4))
            c.stroke()

    rk.paint_on(image, 0, 0, 1080, 1920, draw)


class Film(rk.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title
        say("hook", 0.0, None, title("అమ్మ కోసం...", 0), 0.0)
        chain("hook", [(0.0, "దేవతలందరినీ\nఎదిరించాడు!", 104, WHITE), (m("hook", 1) - 0.1, "చేతిలో అమృతం\nతాగలేదు!", 100, PINK),
                       (m("hook", 2) - 0.1, "అమృతాన్నే తెచ్చిన\nఒకే ఒక్కడు", 92, WHITE), (m("hook", 3) - 0.1, "గరుత్మంతుడు!", 132, YELLOW)])
        say("bet", 0.0, None, title("పందెం!"))
        chain("bet", [(0.0, "కద్రువ, వినత", 116, WHITE), (m("bet", 1) - 0.1, "గుర్రం తోక\nఏ రంగు?", 112, YELLOW),
                      (m("bet", 2) - 0.1, "ఓడితే\nదాస్యం!", 124, PINK)])
        say("cheat", 0.0, None, title("మోసం!"))
        chain("cheat", [(0.0, "నాగులు\nవచ్చాయి", 108, WHITE), (m("cheat", 1) - 0.1, "తెల్లని తోక\nనల్లగా!", 112, YELLOW),
                        (m("cheat", 2) - 0.1, "వినత\nదాసి అయింది", 108, PINK)])
        say("birth", 0.0, None, title("మహా జననం"))
        chain("birth", [(0.0, "గుడ్డు\nపగిలింది!", 120, WHITE), (m("birth", 1) - 0.1, "అగ్నిలా\nమెరుపు!", 120, YELLOW),
                        (m("birth", 2) - 0.1, "గరుత్మంతుడు!", 132, YELLOW)])
        say("ask", 0.0, None, title("తల్లీ కొడుకు"))
        chain("ask", [(0.0, "అమ్మ\nకన్నీళ్ళు...", 112, PINK), (m("ask", 1) - 0.1, "అమ్మా,\nఎందుకిలా?", 124, WHITE),
                      (m("ask", 2) - 0.1, "జరిగిన మోసం\nవిన్నాడు", 100, WHITE)])
        say("demand", 0.0, None, title("కఠిన షరతు"))
        chain("demand", [(0.0, "నా తల్లిని\nవదలాలంటే?", 104, WHITE), (m("demand", 2) - 0.1, "నాగుల షరతు...", 100, WHITE),
                         (m("demand", 3) - 0.1, "అమృతం\nతెచ్చివ్వు!", 130, YELLOW)])
        say("bless", 0.0, None, title("అమ్మ దీవెన"))
        chain("bless", [(0.0, "విజయంతో\nతిరిగి రా!", 112, PINK), (m("bless", 2) - 0.1, "పాదాభివందనం", 108, WHITE),
                        (m("bless", 3) - 0.1, "ఎగిరాడు!", 140, YELLOW)])
        say("speed", 0.0, None, title("గరుడ వేగం!"))
        chain("speed", [(0.0, "వాయువును\nమించిన వేగం!", 104, YELLOW), (m("speed", 1) - 0.1, "పర్వతాలు\nకదిలాయి!", 112, WHITE),
                        (m("speed", 2) - 0.1, "సముద్రాలు\nఉప్పొంగాయి!", 108, WHITE), (m("speed", 3) - 0.1, "మేఘాలు\nచీల్చుకుంటూ!", 104, WHITE), (m("speed", 4) - 0.1, "ఇంద్రలోకం!", 140, YELLOW)])
        say("war", 0.0, None, title("మహా యుద్ధం"))
        chain("war", [(0.0, "దేవతలు\nఅడ్డుకున్నారు", 100, WHITE), (m("war", 1) - 0.1, "ఒక్కడే\nగెలిచాడు!", 120, YELLOW),
                      (m("war", 2) - 0.1, "ఇంద్రుడి\nవజ్రాయుధం!", 108, WHITE), (m("war", 3) - 0.1, "ఒక్క ఈక\nమాత్రమే!", 124, YELLOW)])
        say("wheel", 0.0, None, title("అసలు పరీక్ష"))
        chain("wheel", [(0.0, "తిరిగే\nచక్రం!", 124, WHITE), (m("wheel", 1) - 0.1, "సూక్ష్మ రూపం!", 116, WHITE),
                        (m("wheel", 3) - 0.1, "అమృతం\nదక్కింది!", 130, YELLOW)])
        say("vishnu", 0.0, None, title("అసలు మలుపు!"))
        chain("vishnu", [(0.0, "ఒక్క చుక్క\nతాగలేదు!", 112, YELLOW), (m("vishnu", 1) - 0.1, "విష్ణువు\nమెచ్చాడు", 112, WHITE),
                         (m("vishnu", 2) - 0.1, "విష్ణు వాహనం\nగరుత్మంతుడు", 100, YELLOW)])
        say("indra", 0.0, None, title("తెలివైన ఒప్పందం"))
        chain("indra", [(0.0, "ఇంద్రుడితో\nఒక మాట", 108, WHITE), (m("indra", 1) - 0.1, "అమ్మ విముక్తే\nకావాలి!", 104, PINK),
                        (m("indra", 2) - 0.1, "తర్వాత\nనువ్వు తీసుకో", 104, WHITE)])
        say("free", 0.0, None, title("విముక్తి!"))
        chain("free", [(0.0, "అమృతం\nఇదిగో!", 120, WHITE), (m("free", 1) - 0.1, "అమ్మ\nస్వేచ్ఛాజీవి!", 128, YELLOW),
                       (m("free", 2) - 0.1, "నాగులు\nస్నానానికి...", 100, WHITE), (m("free", 3) - 0.1, "కలశం\nమాయం!", 120, WHITE)])
        say("moral", 0.0, None, title("కథలోని నీతి"))
        say("moral", m("moral", 1) - 0.1, None, vf.caption("అమ్మ కన్నీరు\nతుడవడమే విజయం", 96, YELLOW, 1000))
        say("moral", m("moral", 2) - 0.1, None, vf.caption("బలం ఉన్నా\nదురాశ లేనివాడే\nనిజమైన వీరుడు", 90, WHITE, 1340))
        say("source", 0.0, None, self.source_card(), 0.25)
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("అమ్మ ప్రేమ"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nపురాణ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, m(end, 2) - 0.1, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))
            say(end, m(end, 2) - 0.1, None, vf.caption("అమ్మకు వందనం!", 140, YELLOW, 1330))

    def source_card(self):
        def paint(d):
            d.rounded_rectangle([60, 560, 932, 1240], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
            for text, y, size, colour in (("ఆధారం", 680, 110, YELLOW), ("మహాభారతం", 880, 120, WHITE),
                                          ("ఆది పర్వం", 1030, 90, GOLD_T), ("గరుడ చరిత్ర", 1150, 60, WHITE)):
                vf.stroked(d, (496, y), text, size, colour, 810)

        return vf.layer(paint)

    # ------------------------------------------------ pieces
    def mother(self, t, x, z=0.2, yaw=0.0, *, kadru=False, left="down", right="down", size=1.0, **kw):
        colours = (rgb(92, 40, 120), rgb(40, 120, 90)) if kadru else None
        outfit = "married"
        return put(family.woman(t, left, right, outfit=outfit, colours=colours, **kw), (x, 0, z), yaw, size)

    def stage(self, k: float, look, a=(0.0, 1.9, 7.4), b=(0.0, 1.5, 5.8), aim=1.0) -> Shot:
        shot = Shot(mix(a, b, k), (0.0, aim, 0.0), 40, focus=(0, 0.9, 0.2), reach=4.5)
        shot.look = look
        return shot

    def serpents(self, t, spots, k: float = 1.0) -> Soup:
        s = Soup()
        for i, (x, z) in enumerate(spots):
            s.extend(naga(t, (x, 0.0, z), NAGA[i % 3], i * 1.9, k))
        return s

    def sky(self, shot: Shot, t: float, speed: float) -> None:
        shot.add(puffs(t, speed))

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        k = ease(u / d)
        shot = self.stage(k, vf.BLOOD, (0.0, 0.9, 7.6), (0.0, 1.5, 5.6), 1.15)
        shot.add(self.kept("cloud-h", lambda: vc.clouds_under(0.0, 0.0, 14, 24, -0.4, 2.4, (255, 196, 150))))
        shot.add(vc.halo(t * 3, (0.0, 1.35, -0.7), 1.0), put(garuda(t, "out", "raise", beat=2.6), (0, 0.1 + 0.25 * k, 0), 0.0, 1.0))
        shot.add(amrita(t, (-0.62, 0.95 + 0.25 * k, 0.25), 0.9))
        shot.add(cast.petals(u * 1.4))
        return shot

    def shot_bet(self, t, u, d):
        k = ease(u / d)
        shot = self.stage(k, vf.GOLDEN, (0.0, 1.9, 7.8), (0.0, 1.6, 6.4))
        shot.add(self.kept("sea", lambda: put(vc.flood(1.3), (0, -0.35, -4.0), 0.0, 1.0)))
        shot.add(self.ground("shore", (232, 190, 130), (204, 160, 104)))
        x = 1.3 - 2.0 * ease(u / d)
        shot.add(put(vc.horse(t, gallop=0.7), (x, 0.55, -2.0), -math.pi / 2, 1.0))
        shot.add(self.mother(t, -0.55, 0.6, 0.45, right="chest"),
                 self.mother(t, 0.58, 0.6, -0.45, kadru=True, left="chest"))
        return shot

    def shot_cheat(self, t, u, d):
        turn, lost = self.mark("cheat", 1), self.mark("cheat", 2)
        shot = self.stage(ease(u / d), vf.BLOOD if u >= lost - 0.2 else vf.GOLDEN, (0.2, 1.7, 7.4), (-0.1, 1.4, 5.8), 0.9)
        shot.add(self.ground("shore", (232, 190, 130), (204, 160, 104)))
        if u < lost - 0.2:
            black = ease((u - turn + 0.3) / 1.0)
            mane = mix(np.asarray(rgb(226, 230, 238)), np.asarray(rgb(24, 18, 22)), black)
            shot.add(put(vc.horse(t, mane=mane.astype(np.float32)), (-0.1, 0.0, -0.3), -math.pi / 2, 1.35))
            shot.add(self.coils(t, (u - 0.3) / max(0.8, turn - 0.3)))
        else:
            shot.add(self.mother(t, -0.45, 0.4, 0.2, legs="kneel", sad=0.9, smile=0.0, tears=0.9, left="hug", right="hug"))
            shot.add(self.mother(t, 0.75, 0.0, -0.5, kadru=True, right="give", smile=1.0))
            shot.add(self.serpents(t, ((1.05, 0.7), (-1.15, 0.0)), 0.85))
        return shot

    def coils(self, t: float, grow: float) -> Soup:
        """black serpents winding themselves down the white horse's tail"""
        s = Soup()
        grow = min(1.0, max(0.04, grow))
        path = bezier((0.55, 0.98, -0.3), (0.82, 1.02, -0.3), (0.88, 0.66, -0.3), (0.80, 0.36, -0.3), 90)
        for k in range(3):
            n = max(3, int(90 * min(1.0, grow * (1.25 - 0.12 * k))))
            pts = [path[i] + v3(math.cos(i * 0.34 + k * 2.1 + t) * 0.11, 0.0, math.sin(i * 0.34 + k * 2.1 + t) * 0.11) for i in range(n)]
            s.add(tube(pts, np.linspace(0.042, 0.022, n), sides=8), rgb(32, 22, 34))
            s.add(ball(pts[-1], (0.052, 0.045, 0.060)), rgb(32, 22, 34))
            s.add(bead(pts[-1] + v3(0, 0.02, 0.058), 0.013), rgb(255, 214, 40), FLAT)
        return s

    def shot_birth(self, t, u, d):
        burst = self.mark("birth", 1)
        k = ease((u - burst + 0.3) / 1.6)
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.0, 5.2), (0.0, 1.6, 6.6), 1.05)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-b", lambda: vc.clouds_under(0.0, -0.02, 17, 24, -0.2, 2.2)))
        if u < burst - 0.3:
            shake = 0.035 * math.sin(t * 34) * ease(u / burst)
            shot.add(put(self.egg(), (shake, 0.02, 0.2), shake * 3, 1.0))
        else:
            shot.add(vc.halo(t * 4, (0.0, 1.0 + 0.3 * k, -0.6), 0.5 + 0.55 * k))
            shot.add(put(garuda(t, "raise", "raise", spread=k, beat=2.0), (0, 0.05 + 0.2 * k, 0), 0.0, 0.45 + 0.55 * k))
            rng = np.random.default_rng(3)
            for i in range(34):  # bits of shell and fire
                way = rng.uniform((-1.5, -0.1, -0.5), (1.5, 2.1, 0.8))
                fly = ease((u - burst + 0.3) / 0.9)
                shot.add(put(rk.Soup_ball(0.02 + 0.025 * (i % 3)), tuple(v3(0, 0.4, 0.2) + way.astype(np.float32) * fly), 0.0, 1.0))
        return shot

    def egg(self) -> Soup:
        s = Soup()
        s.add(ball((0, 0.55, 0), (0.42, 0.56, 0.42), detail=(32, 24)), rgb(255, 226, 160))
        for a, b in (((-0.18, 0.95, 0.33), (0.02, 0.70, 0.41)), ((0.02, 0.70, 0.41), (-0.10, 0.48, 0.43)),
                     ((0.02, 0.70, 0.41), (0.22, 0.60, 0.37))):
            s.add(capsule(v3(*a), v3(*b), 0.012, 0.008, sides=6), rgb(255, 120, 20), FLAT)
        return s

    def shot_ask(self, t, u, d):
        asks = self.mark("ask", 1)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.1, 1.6, 6.4), (-0.1, 1.3, 4.4), 0.85)
        shot.add(self.ground("home", (214, 164, 112), (186, 138, 94)))
        shot.add(self.serpents(t, ((-1.2, -1.2), (1.25, -1.0)), 0.9))
        shot.add(self.mother(t, -0.42, 0.45, 0.55, sad=0.8, smile=0.1, tears=0.8, nod=0.15, left="chest"))
        near = ease((u - asks + 0.8) / 1.0)
        shot.add(put(garuda(t, "chest", "down", spread=0.12, beat=0.6), (0.85 - 0.42 * near, 0, 0.35), -0.6, 0.86))
        return shot

    def shot_demand(self, t, u, d):
        want = self.mark("demand", 3)
        shot = self.stage(ease(u / d), vf.BLOOD, (-0.3, 1.7, 6.8), (0.2, 1.4, 5.4), 0.95)
        shot.add(self.ground("cave", (112, 70, 86), (86, 52, 70)))
        shot.add(put(garuda(t, "point" if u < 2.0 else "down", "down", spread=0.3, beat=0.8, angry=True), (-0.72, 0, 0.3), 0.6, 0.95))
        shot.add(self.serpents(t, ((0.55, 0.5), (1.0, -0.1), (0.35, -0.6)), 1.15))
        if u > want - 0.2:
            shot.add(amrita(t, (0.05, 1.55, -0.3), 0.8 * ease((u - want + 0.2) / 0.5) + 0.01))
        return shot

    def shot_bless(self, t, u, d):
        fly = self.mark("bless", 3)
        crouch = ease((u - fly + 0.55) / 0.4)
        up = max(0.0, u - fly)
        rise = min(1.0, up / 0.7) ** 2 * 4.6
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.6, 6.0), (0.0, 1.7, 6.6), 0.95)
        follow = rise * ease((up - 0.05) / 0.35)
        shot.eye = (shot.eye[0], shot.eye[1] + 0.8 * follow, shot.eye[2])
        shot.target = (0.0, 0.95 + follow, 0.0)
        shot.add(self.ground("home", (214, 164, 112), (186, 138, 94)))
        shot.add(self.mother(t, -0.55, 0.25, 0.55, right="raise", smile=0.7, tears=0.4))
        if up <= 0:
            bow = self.mark("bless", 2) - 0.1 < u < fly - 0.55
            y = -0.22 if bow else -0.30 * crouch
            pose = "fold" if u < fly - 0.55 else "down"
            shot.add(put(garuda(t, pose, pose, spread=0.2 + 0.8 * crouch, beat=0.8), (0.40, y, 0.3), -0.45, 0.9))
        else:
            shot.add(put(garuda(t, "raise", "raise", spread=1.0, beat=1.4), (0.40 - 0.4 * min(1.0, up), rise, 0.3), -0.2, 0.9))
            rng = np.random.default_rng(5)
            for i in range(9):  # the clouds he bursts into
                shot.add(cast._cloud(np.random.default_rng(i), rng.uniform(-2.6, 2.6), rng.uniform(3.4, 7.6), rng.uniform(-2.6, -0.9), 0.36))
            age = min(1.0, up / 0.9)
            for i in range(28):  # the dust of the leap
                a = i * math.tau / 28
                shot.add(put(rk.Soup_ball(0.05 + 0.12 * age * (1 - age) * 3),
                             (0.40 + math.cos(a) * (0.2 + 1.5 * age), 0.05 + 0.2 * age * (i % 3), 0.3 + math.sin(a) * (0.2 + 0.9 * age)),
                             0.0, 1.0 - 0.7 * age))
        return shot

    def shot_speed(self, t, u, d):
        wing, sea, cloud, heaven = (self.mark("speed", i) for i in (1, 2, 3, 4))
        if u < wing - 0.15:  # his face against the sky
            k = ease(u / wing)
            shot = Shot((0.25 - 0.25 * k, 1.42, 2.9 - 0.8 * k), (0.0, 1.30, 0.0), 40, focus=(0, 1.3, 0), reach=4.0)
            shot.look = vf.GOLDEN
            shot.add(puffs(t, 5.0))
            shot.add(put(garuda(t, "down", "down", beat=1.6), (0.0, 0.02 * math.sin(t * 9), 0.0), 0.0, 1.0))
            return shot
        # from the side, along the near wing
        come = ease((u - wing + 0.15) / 1.3)
        arrive = ease((u - heaven + 0.5) / 1.6)
        near = np.array((0.5, 2.6, 3.3), np.float32)
        wide = np.array((0.8, 3.0, 5.6), np.float32)
        eye = mix(mix(near, wide, come), np.array((1.4, 2.6, 7.0), np.float32), arrive)
        look_at = mix(np.array((0.2, 1.3, 0.6), np.float32), np.array((-0.55, 1.25, -0.4), np.float32), arrive)
        shot = Shot(tuple(eye), tuple(look_at), 44, focus=(0, 1.3, 0), reach=5.0)
        shot.look = vf.GOLDEN
        if u < sea - 0.15:
            shot.add(mountains(t * 8.0).moved(place((0, -2.6, 0), 0.0, 1.0)))
        elif u < cloud - 0.15:
            shot.add(put(vc.flood(t * 3.0), (0, -1.6, 0), 0.0, 1.9))
        if u < heaven - 0.5:
            rng = np.random.default_rng(8)
            for i in range(14):  # clouds streaming past him, left to right
                x = (rng.uniform(0, 9) + t * 7.0) % 9.0 - 4.5
                shot.add(cast._cloud(np.random.default_rng(i), x, rng.uniform(-0.6, 2.8), rng.uniform(-3.0, -1.0), 0.34))
        else:
            shot.add(put(indraloka(t), (-6.0 + 4.2 * arrive, -0.4, -1.8), 0.35, 0.85))
        hover = 0.07 * math.sin(t * 6)
        fx = 0.55 * arrive
        shot.add(flyer(t).moved(place((fx + 0.55, 1.25 + hover, 0.3), -math.pi / 2, 0.95, 1.25)))
        return shot

    def over_speed(self, image, t, u, d):
        if u < self.mark("speed", 4) - 0.5:
            sideways = u >= self.mark("speed", 1) - 0.15
            if not sideways:
                speed_lines(image, t)

    def shot_war(self, t, u, d):
        sweep, bolt, feather = self.mark("war", 1), self.mark("war", 2), self.mark("war", 3)
        shot = self.stage(ease(u / d), vf.BLOOD, (0.0, 1.8, 7.8), (0.0, 1.6, 6.6), 1.1)
        shot.add(put(indraloka(t), (0.0, -0.1, -4.2), 0.0, 1.1))
        blown = ease((u - sweep + 0.1) / 0.9) if u < bolt - 0.2 else 1.0
        for i, (x, z, colour) in enumerate(((-1.25, -0.3, (60, 90, 190)), (1.25, -0.3, (60, 150, 100)), (-0.8, -1.3, (150, 60, 150)),
                                            (0.8, -1.3, (200, 100, 40)))):
            god = vc.person(t, "raise" if i % 2 else "point", "hold", dhoti=rgb(*colour), sash=rgb(250, 210, 70), open_mouth=0.4)
            away = 0.7 * blown
            shot.add(put(god, (x * (1 + 1.3 * away), 0.5 * away, z - away), -0.45 * np.sign(x), 0.72))
        hit = u >= bolt - 0.2
        shot.add(put(garuda(t, "out", "out", beat=3.6 if not hit else 2.0, angry=True), (0, 0.45, 0.45), 0.0, 0.92))
        if bolt - 0.2 <= u < feather:
            a = ease((u - bolt + 0.2) / max(0.4, feather - bolt))
            tip = mix(np.array((2.4, 3.6, 0.6), np.float32), np.array((0.5, 1.5, 0.6), np.float32), a)
            zig = [tip + v3(0.55 - 0.18 * i + 0.14 * (i % 2), 0.20 * i, 0) for i in range(6)]
            shot.add(self.bolt(zig))
        if u >= feather - 0.2:
            a = (u - feather + 0.2)
            at = v3(0.75 + 0.18 * math.sin(a * 3), 1.9 - 0.45 * a, 0.9)
            quill = bezier(at, at + v3(0.06, -0.14, 0), at + v3(0.04, -0.28, 0), at + v3(-0.04, -0.40, 0), 10)
            f = Soup()
            f.add(tube(quill, 0.085 * np.sin(np.linspace(0.15, 3.0, 10)), sides=8, flat_axis=(0, 0, 1), flat=0.2), WING_TIP)
            f.add(tube(quill, 0.009, sides=4), WING_DARK, FLAT)
            shot.add(f)
        return shot

    def bolt(self, pts) -> Soup:
        s = Soup()
        s.add(tube(pts, 0.045, sides=6), rgb(190, 236, 255), FLAT)
        s.add(ball(pts[0], (0.12, 0.12, 0.12)), rgb(255, 255, 230), FLAT)
        return s

    def shot_wheel(self, t, u, d):
        small, thread, take = self.mark("wheel", 1), self.mark("wheel", 2), self.mark("wheel", 3)
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.5, 6.8), (0.0, 1.3, 5.2), 1.1)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-wh", lambda: vc.clouds_under(0.0, -0.05, 25, 24, -0.2, 2.2)))
        shot.add(amrita(t, (0.0, 0.55, -0.35), 1.45))
        if u < take - 0.2:
            shot.add(srivaru_cast.chakra((0.0, 1.0, 0.15), 4.6, t * 5.0))
            shrink = ease((u - small + 0.2) / 0.8)
            size = 0.80 - 0.55 * shrink
            go = ease((u - thread + 0.2) / max(0.5, take - thread))
            place = mix(np.array((-0.95, 0.25, 0.9), np.float32), np.array((0.0, 0.85, -0.05), np.float32), go)
            shot.add(put(garuda(t, "out", "out", beat=3.0), tuple(place), 0.35, size))
        else:
            shot.add(vc.halo(t * 3, (0.0, 1.35, -0.8), 1.0))
            shot.add(put(garuda(t, "hold", "hold", beat=2.2), (0.0, 0.2, 0.3), 0.0, 1.0))
            shot.add(amrita(t, (0.0, 1.0, 0.72), 0.75))
        return shot

    def shot_vishnu(self, t, u, d):
        likes, ride = self.mark("vishnu", 1), self.mark("vishnu", 2)
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.9, 6.8), (0.0, 1.7, 6.4), 1.2)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud9", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        lord = vc.person(t, "bless", "bless", skin=kc.BLUE_SKIN, dhoti=rgb(250, 196, 40), sash=rgb(236, 110, 40), crown_k=1.0,
                         moustache=None, garland=True)
        lord.extend(srivaru_cast.chakra((-0.36, 1.30, 0.18), 0.85, t * 3))
        lord.extend(srivaru_cast.shankha((0.40, 1.28, 0.20), 0.9))
        if u < ride - 0.2:
            shot.add(put(garuda(t, "hold" if u < likes else "fold", "hold" if u < likes else "fold", spread=0.35, beat=0.8),
                         (-0.55, 0, 0.3), 0.4, 0.9))
            shot.add(amrita(t, (-0.42, 0.68, 0.68), 0.55))
            if u >= likes - 0.3:
                a = ease((u - likes + 0.3) / 0.6)
                shot.add(vc.halo(t, (0.62, 1.45, -0.6), 0.75 * a + 0.01), put(lord, (0.62, 0.0, 0.0), -0.3, 0.3 + 0.7 * a))
        else:
            up = 0.08 * math.sin(t * 2.0)
            shot.add(vc.halo(t, (0.0, 2.15, -0.7), 0.85), put(lord, (0.0, 1.05 + up, -0.15), 0.0, 0.78))
            shot.add(put(garuda(t, "fold", "fold", beat=1.4), (0.0, 0.12 + up, 0.35), 0.0, 0.92))
        return shot

    def shot_indra(self, t, u, d):
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.3, 1.7, 6.2), (-0.2, 1.5, 5.2), 1.0)
        shot.add(self.kept("cloud-i", lambda: vc.clouds_under(0.0, 0.0, 33, 26, -0.3, 2.4)))
        shot.add(put(garuda(t, "chest", "hold", spread=0.4, beat=0.9), (-0.62, 0.05, 0.3), 0.55, 0.95))
        shot.add(amrita(t, (-0.28, 0.72, 0.72), 0.55))
        indra = vc.person(t, "bless", "hold", dhoti=rgb(60, 90, 190), sash=rgb(250, 210, 70))
        shot.add(put(indra, (0.68, 0.05, 0.2), -0.55, 0.95))
        return shot

    def shot_free(self, t, u, d):
        free, bath, gone = self.mark("free", 1), self.mark("free", 2), self.mark("free", 3)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.8, 6.6), (0.0, 1.4, 5.0), 0.9)
        shot.add(self.ground("home", (214, 164, 112), (186, 138, 94)))
        shot.add(grass((0.0, 0.0, 0.55)))
        if u < gone - 0.1:
            shot.add(amrita(t, (0.0, 0.06, 0.55), 0.85))
        else:
            up = ease((u - gone + 0.1) / 0.9)
            shot.add(amrita(t, (0.3 + 1.0 * up, 0.5 + 2.4 * up, 0.2), 0.7))
        together = ease((u - free + 0.3) / 1.0)
        shot.add(self.mother(t, -0.95 + 0.38 * together, 0.2, 0.55, smile=1.0, tears=0.7, left="chest", right="raise"))
        shot.add(put(garuda(t, "fold", "fold", spread=0.45, beat=0.9), (0.98 - 0.36 * together, 0, 0.2), -0.55, 0.9))
        if u < bath - 0.2:
            shot.add(self.serpents(t, ((-1.3, -1.0), (1.3, -1.0)), 0.9))
        else:
            leave = ease((u - bath + 0.2) / 1.2)
            shot.add(self.serpents(t, ((-1.3 - 1.5 * leave, -1.0), (1.3 + 1.5 * leave, -1.0)), 0.9))
        if u >= free - 0.2:
            shot.add(cast.petals((u - free) * 1.3))
        return shot

    def shot_moral(self, t, u, d):
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 2.2, 7.6), (0.0, 1.9, 6.6), 1.45)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud9", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 2.0, -0.7), 1.0))
        shot.add(self.mother(t, -0.3, 0.2, 0.45, smile=1.0, right="raise", size=0.95))
        shot.add(put(garuda(t, "fold", "fold", spread=0.6, beat=0.7), (0.38, 0, 0.15), -0.4, 0.9))
        shot.target = (0.0, 1.75, 0.0)
        return shot

    def shot_source(self, t, u, d):
        return self.shot_moral(t, u, d)

    def ending(self, t, u, d) -> Shot:
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 2.0, 7.4), (0.0, 1.6, 6.0), 1.15)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud9", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 1.55, -0.7), 1.0))
        shot.add(put(garuda(t, "fold", "fold", beat=1.8), (0.38, 0.05, 0.0), -0.2, 0.95))
        shot.add(self.mother(t, -0.48, 0.3, 0.3, smile=1.0, right="raise", size=0.92))
        shot.add(cast.petals(u * 0.9))
        return shot

    shot_end_yt = shot_end_meta = ending

    def over_end_meta(self, image, t, u, d):
        rk.rising_hearts(image, t, 14)

    over_end_yt = over_end_meta


BED = Path(__file__).parents[3] / "assets" / "music" / "alert_bgm.mp3"  # the Mahanavi channel's own music


def bed(rate: int, n: int) -> np.ndarray:
    """the Mahanavi music, looped with a crossfade to n samples, stereo"""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(BED), "-f", "f32le", "-ac", "2", "-ar", str(rate), "-"],
                         capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)
    xf = int(0.6 * rate)
    ramp = np.linspace(0, math.pi / 2, xf, dtype=np.float32)[:, None]
    loop = m[:len(m) - xf].copy()
    loop[:xf] = m[:xf] * np.sin(ramp) + m[len(m) - xf:] * np.cos(ramp)
    out = np.tile(loop, (n // len(loop) + 2, 1))[:n].copy()
    out[:xf] = m[:xf] * np.sin(ramp)
    return out


def boom(rate: int, seconds: float = 1.1, seed: int = 4) -> np.ndarray:
    """a deep strike for thunder, the egg breaking and the weapons"""
    x = np.arange(int(seconds * rate)) / rate
    low = np.sin(math.tau * (78 * x - 16 * x * x)) + 0.5 * np.sin(math.tau * 156 * x)
    crack = np.random.default_rng(seed).standard_normal(len(x)) * np.exp(-x * 22)
    out = (low * np.exp(-x * 3.6) + 0.5 * crack) * np.minimum(1.0, x / 0.004)
    return (out / (float(np.abs(out).max()) or 1.0)).astype(np.float32)


def score(film: Film, seconds: float) -> np.ndarray:
    """our own music for the tense and fast scenes"""
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    dark, bright = ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p, theme = trance.Part, trance.THEME
    parts = [
        p(0.0, cut("bet"), dark, pad=1.0, bright=(0.35, 0.85), arp=0.6, bass=0.7, kick=0.8, beat="build"),
        p(cut("bet"), cut("cheat"), bright, pad=0.8, bright=(0.4, 0.6), arp=0.4, step=2),
        p(cut("cheat"), cut("birth"), dark, pad=1.1, bright=(0.15, 0.5), arp=0.35, step=2),
        p(cut("birth"), cut("ask"), bright, pad=1.1, bright=(0.45, 0.9), arp=0.7, bass=0.6, beat="half"),
        p(cut("ask"), cut("demand"), dark, pad=0.8, bright=(0.2, 0.4), arp=0.2, step=2),
        p(cut("demand"), cut("bless"), dark, pad=1.0, bright=(0.25, 0.6), arp=0.5, bass=0.6, beat="half"),
        p(cut("bless"), cut("speed"), bright, pad=1.0, bright=(0.4, 0.9), arp=0.5, beat="build"),
        p(cut("speed"), cut("war"), bright, pad=0.8, bright=(0.7, 1.0), arp=0.95, bass=0.85, kick=0.9, hats=0.7, tune=theme, lead=0.5),
        p(cut("war"), cut("wheel"), dark, pad=0.9, bright=(0.4, 0.9), arp=0.8, bass=0.8, kick=0.9, hats=0.5),
        p(cut("wheel"), cut("vishnu"), dark, pad=1.0, bright=(0.2, 0.8), arp=0.55, bass=0.4, beat="build"),
        p(cut("vishnu"), cut("indra"), bright, pad=0.9, bright=(0.4, 0.6), arp=0.3, step=2),
        p(cut("indra"), cut("free"), bright, pad=1.0, bright=(0.35, 0.65), arp=0.6, bass=0.4),
        p(cut("free"), seconds, bright, pad=1.0, bright=(0.45, 0.75), arp=0.6, bass=0.4),
    ]
    hits = [("impact", 0.02, 0.6), ("impact", cut("birth") + film.mark("birth", 1) - 0.3, 0.7),
            ("swell", cut("bless") + film.mark("bless", 3) - 1.4, 1.4), ("crash", cut("speed"), 0.5), ("impact", cut("war"), 0.6),
            ("impact", cut("war") + film.mark("war", 2), 0.6)]
    return trance.render(seconds, parts, hits)


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    def level(x: np.ndarray) -> np.ndarray:
        return x * (10 ** (-19.0 / 20) / (float(np.sqrt(np.mean(x**2))) or 1.0))

    temple = level(bed(rate, n))
    own = score(film, n / rate)[:n]
    own = level(np.pad(own, ((0, n - len(own)), (0, 0))))
    share = np.zeros(n, np.float32)  # 1 where the Mahanavi music plays
    for name in ("bet", "ask", "bless", "vishnu", "free", "moral", "source", film.order[-1]):
        a = int(film.cut(name) * rate)
        share[a: a + int(film.span(name) * rate) + 1] = 1.0
    k = int(0.6 * rate)
    run = np.concatenate([[0.0], np.cumsum(share, dtype=np.float64)])
    share = ((run[np.minimum(n, np.arange(n) + k // 2)] - run[np.maximum(0, np.arange(n) - k // 2)]) / k).astype(np.float32)
    share = np.clip(share, 0, 1)[:, None]
    tune = temple * share + own * (1 - share)
    tune *= af.ducking(tune, voice, rate, under=9.0)[:, None]  # it comes up by itself where the voice stops
    extra = np.zeros(n, np.float32)

    def lay(at: float, piece: np.ndarray, level: float) -> None:
        a = int(max(0.0, at) * rate)
        if a < n:
            extra[a: a + len(piece)] += piece[: n - a] * level

    def at(name: str, mark: int | None = None) -> float:
        return film.cut(name) + (0.0 if mark is None else film.mark(name, mark))

    def hearts(a: float, b: float, every: float, level: float) -> None:
        while a < b:
            lay(a, rk.thump(rate, 98), level)
            lay(a + 0.27, rk.thump(rate, 122), level * 0.75)
            a += every

    hearts(at("hook"), at("hook", 3) - 0.1, 0.82, 0.55)
    hearts(at("cheat", 2), at("birth"), 0.90, 0.60)
    hearts(at("birth"), at("birth", 1) - 0.4, 0.55, 0.60)
    hearts(at("ask"), at("demand") - 0.3, 0.95, 0.55)
    hearts(at("wheel"), at("wheel", 3) - 0.2, 0.58, 0.60)
    hearts(at("free", 1), at("moral") - 0.3, 0.90, 0.45)
    for when, level in ((at("hook", 3), 0.45), (at("birth", 1) - 0.3, 0.60), (at("war", 1), 0.35), (at("war", 2), 0.65),
                        (at("wheel", 3) - 0.2, 0.45), (at("free", 1), 0.35)):
        lay(when, boom(rate, seed=int(when * 10)), level)
    for order, i in enumerate((1, 2)):
        lay(at("moral", i) - 0.12, vf.chime(rate, (880.0, 1174.66)[order]), 0.09)
    both = voice + extra
    track = tune + np.stack([both + 0.10 * af.room(voice, rate, 41), both + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track = 0.92 * np.tanh(track / 0.92)
    return track.astype(np.float32), rate


af.Film, af.soundtrack = Film, soundtrack

if __name__ == "__main__":
    raise SystemExit(af.main())
