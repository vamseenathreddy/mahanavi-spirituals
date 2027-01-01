"""David and Goliath (1 Samuel 17) as a toon cartoon for the Jesus channel (owner, 2026-12-28). A preview only:
nothing here posts anything. The people wear tunics of their own, with no temple marks; the music is our own.

  python3 -m channels.stories.toon.david_film --dir out/david --end meta --out out/david/David_Goliath.mp4
"""
from __future__ import annotations

import math

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, homes, trance
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.cast import FLAT, GOLD
from channels.stories.toon.engine import Soup, ball, bead, bezier, box, capsule, frustum, lathe, rgb, rx, ry, torus, tube, v3
from channels.stories.toon.film import Shot, ease, mix, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, GOLD_T, PINK = vf.WHITE, vf.YELLOW, vf.GOLD_T, rk.PINK
SKIN, DARK_SKIN = rgb(226, 168, 122), rgb(176, 116, 84)
HAIR, BROWN_HAIR, GREY = rgb(40, 26, 22), rgb(104, 60, 34), rgb(170, 164, 158)
BRONZE, IRON, LEATHER = rgb(196, 132, 58), rgb(150, 154, 166), rgb(122, 76, 40)

ARMS = {  # elbow, wrist on the figure's +x side
    "down": ((0.29, 0.80, 0.03), (0.32, 0.58, 0.08)), "raise": ((0.37, 1.13, 0.05), (0.34, 1.42, 0.10)),
    "out": ((0.40, 0.90, 0.10), (0.52, 0.92, 0.34)), "chest": ((0.30, 0.82, 0.14), (0.05, 0.93, 0.25)),
    "fold": ((0.29, 0.79, 0.14), (0.03, 0.90, 0.28)), "hold": ((0.30, 0.80, 0.12), (0.22, 0.84, 0.32)),
}


def man(t: float, left="down", right="down", *, tunic=(214, 190, 150), belt=(130, 70, 40), skin=SKIN, hair=HAIR, beard=None,
        cloak=None, open_mouth=0.0, angry=False, crown=0.0, armour=None, nod=0.0, turn=0.0,
        closed=False) -> Soup:
    """a man of the Bible lands, about 1.6 tall: a tunic to the knees, a belt and sandals"""
    s = Soup()
    cloth = rgb(*tunic)
    for sx in (-1, 1):
        oid = s.add(capsule((sx * 0.10, 0.64, 0), (sx * 0.115, 0.36, 0.02), 0.085, 0.062), skin)
        s.add(capsule((sx * 0.115, 0.36, 0.02), (sx * 0.125, 0.085, 0.0), 0.062, 0.045), skin, oid=oid)
        s.add(ball((sx * 0.125, 0.045, 0.058), (0.064, 0.040, 0.108), detail=(16, 10)), LEATHER)
        s.add(torus((sx * 0.124, 0.10, 0.004), 0.050, 0.012, n=16, k=6), LEATHER)
    s.add(lathe([(0.245, 0.40), (0.200, 0.55), (0.160, 0.70), (0.170, 0.82), (0.215, 0.96), (0.225, 1.04), (0.170, 1.10),
                 (0.062, 1.13)], scale=(1, 1, 0.76), smooth=True), cloth)
    s.add(torus((0, 0.70, 0), 0.170, 0.030, squash=(1, 0.80)), rgb(*belt))
    s.add(frustum((0, 1.10, 0), (0, 1.18, 0), 0.062, 0.062), skin)
    if armour is not None:
        s.add(lathe([(0.190, 0.74), (0.232, 0.94), (0.246, 1.04), (0.180, 1.115)], scale=(1, 1, 0.80), smooth=True), armour)
        for i, y in enumerate((0.82, 0.92, 1.02)):
            s.add(torus((0, y, 0), 0.205 + 0.018 * i, 0.011, squash=(1, 0.80)), GOLD)
    if cloak is not None:
        s.add(tube([v3(0, 1.08, -0.10), v3(0, 0.82, -0.20), v3(0, 0.52, -0.24), v3(0, 0.20, -0.27)], [0.20, 0.25, 0.29, 0.32],
                   sides=18, flat_axis=(0, 0, 1), flat=0.14), rgb(*cloak))
    for sx, pose in ((-1, left), (1, right)):
        elbow, wrist = ARMS[pose] if isinstance(pose, str) else pose
        wave = 0.012 * math.sin(t * 2.1 + sx)
        a, b, c = v3(sx * 0.205, 1.015, 0), v3(sx * elbow[0], elbow[1], elbow[2]), v3(sx * wrist[0], wrist[1] + wave, wrist[2])
        oid = s.add(capsule(a, a + (b - a) * 0.75, 0.074, 0.062), cloth)
        s.add(capsule(a + (b - a) * 0.6, b, 0.055, 0.048), skin, oid=oid)
        s.add(capsule(b, c, 0.048, 0.038), skin, oid=oid)
        s.add(ball(c, (0.054, 0.054, 0.054)), skin, oid=oid)
    h = vc.head(skin, hair=hair, moustache=hair if beard is not None else None, beard=beard, beard_len=0.05, crown_k=crown,
                angry=angry, open_mouth=open_mouth, closed=closed, tilak=False, earrings=False)
    s.extend(vc.moved(h.moved(cast.about((0, -0.16, 0), ry(turn) @ rx(nod))), (0, 1.325, 0.018)))
    return s


def helmet(at=(0, 1.44, 0.0), k: float = 1.0, crest=(196, 40, 40)) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(lathe([(0.190 * k, 0.0), (0.178 * k, 0.07 * k), (0.120 * k, 0.14 * k), (0.0, 0.175 * k)], (x, y, z), sides=24,
                smooth=True), BRONZE)
    s.add(torus((x, y + 0.005, z), 0.190 * k, 0.016 * k, n=30, k=6), GOLD)
    s.add(tube(bezier((x, y + 0.17 * k, z + 0.10 * k), (x, y + 0.34 * k, z + 0.03), (x, y + 0.32 * k, z - 0.16 * k),
                      (x, y + 0.08 * k, z - 0.22 * k), 14), np.linspace(0.030, 0.055, 14) * k, sides=8, flat_axis=(1, 0, 0),
               flat=0.4), rgb(*crest))
    return s


def spear(at, high: float = 2.0, lean: float = 0.0) -> Soup:
    s = Soup()
    x, y, z = at
    top = v3(x + lean, y + high, z)
    s.add(capsule((x, y, z), tuple(top), 0.022, 0.022, sides=8), LEATHER)
    s.add(frustum(tuple(top), tuple(top + v3(lean * 0.12, 0.24, 0)), 0.062, 0.004, sides=8), IRON)
    return s


def shield(at, r: float = 0.30) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(ball((x, y, z), (r, r * 1.2, 0.05)), BRONZE)
    s.add(torus((x, y, z + 0.035), r * 0.72, 0.022, rx(math.pi / 2), n=30, k=6, squash=(1, 1.2)), GOLD)
    s.add(ball((x, y, z + 0.05), (0.08, 0.08, 0.05)), GOLD)
    return s


def david(t: float, left="down", right="down", *, sling=False, **kw) -> Soup:
    s = man(t, left, right, tunic=(226, 204, 160), belt=(170, 60, 40), hair=BROWN_HAIR, **kw)
    s.add(box((0.17, 0.66, 0.15), (0.11, 0.13, 0.06)), LEATHER)  # the shepherd's bag
    if sling:
        s.add(tube(bezier((-0.32, 0.58, 0.09), (-0.40, 0.40, 0.14), (-0.30, 0.32, 0.16), (-0.34, 0.24, 0.18), 10), 0.008, sides=5),
              LEATHER)
    return s


def goliath(t: float, left="hold", right="out", *, mouth: float = 0.0) -> Soup:
    s = man(t, left, right, tunic=(120, 44, 40), belt=(60, 40, 30), skin=DARK_SKIN, beard=HAIR, angry=True, open_mouth=mouth,
            armour=BRONZE, cloak=(70, 24, 60))
    s.extend(helmet())
    for sx in (-1, 1):
        s.add(capsule((sx * 0.115, 0.34, 0.03), (sx * 0.125, 0.12, 0.01), 0.072, 0.056), BRONZE)
    return s


def soldier(t: float, seed: int, *, scared: bool = False, pale=(70, 96, 150)) -> Soup:
    s = man(t + seed, "chest" if scared else "down", "hold", tunic=pale, beard=HAIR if seed % 2 else None,
            open_mouth=0.3 if scared else 0.0)
    s.extend(helmet((0, 1.44, 0.0), 0.95, (60, 90, 170)))
    s.extend(spear((0.40, 0.0, 0.28), 1.75))
    return s


def sheep(t: float, seed: int = 0) -> Soup:
    s = Soup()
    wool = rgb(244, 240, 228)
    nod = 0.02 * math.sin(t * 2.4 + seed)
    oid = None
    for x, y, z, r in ((0, 0.30, 0, 0.17), (-0.13, 0.31, 0, 0.14), (0.13, 0.31, 0, 0.14), (0, 0.39, 0, 0.13)):
        oid = s.add(ball((x, y, z), (r, r * 0.9, r * 0.9), detail=(16, 12)), wool, oid=oid)
    s.add(ball((0.27, 0.40 + nod, 0.04), (0.085, 0.10, 0.08)), rgb(70, 52, 46))
    s.add(ball((0.25, 0.49 + nod, 0.03), (0.075, 0.055, 0.075)), wool, oid=oid)
    for sx in (-1, 1):
        s.add(bead(v3(0.30 + sx * 0.02, 0.43 + nod, 0.11), 0.014), rgb(255, 255, 255), FLAT)
        for z in (-0.07, 0.07):
            s.add(capsule((sx * 0.11, 0.2, z), (sx * 0.11, 0.02, z), 0.028, 0.024, sides=6), rgb(70, 52, 46))
    return s


def beast(t: float, fur, mane=None) -> Soup:
    """a lion (with a mane) or a bear, sitting up and roaring"""
    s = Soup()
    oid = s.add(ball((0, 0.38, -0.05), (0.27, 0.38, 0.24)), fur)
    head = v3(0, 0.84 + 0.015 * math.sin(t * 5), 0.06)
    if mane is not None:
        for i in range(14):
            a = i * math.tau / 14
            s.add(ball(head + v3(math.cos(a) * 0.20, math.sin(a) * 0.20, -0.06), (0.09, 0.09, 0.07), detail=(10, 8)), mane)
    s.add(ball(head, (0.19, 0.18, 0.16)), fur, oid=oid)
    s.add(ball(head + v3(0, -0.06, 0.13), (0.10, 0.08, 0.08)), fur, oid=oid)
    s.add(ball(head + v3(0, -0.125, 0.16), (0.055, 0.045, 0.035)), rgb(120, 30, 30), FLAT)
    s.add(bead(head + v3(0, -0.03, 0.215), 0.028), rgb(40, 24, 20), FLAT)
    for sx in (-1, 1):
        s.add(ball(head + v3(sx * 0.15, 0.16, -0.02), (0.06, 0.07, 0.04)), fur, oid=oid)
        s.add(bead(head + v3(sx * 0.07, 0.04, 0.155), 0.022), rgb(255, 214, 60), FLAT)
        s.add(bead(head + v3(sx * 0.07, 0.04, 0.176), 0.010), rgb(20, 10, 10), FLAT)
        s.add(capsule((sx * 0.13, 0.45, 0.16), (sx * 0.15, 0.05, 0.24), 0.075, 0.060), fur, oid=oid)
    return s


def tent(at, k: float = 1.0, cloth=(200, 164, 112)) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(frustum((x, y, z), (x, y + 1.2 * k, z), 0.85 * k, 0.02, sides=8), rgb(*cloth))
    s.add(frustum((x, y, z + 0.62 * k), (x, y + 0.55 * k, z + 0.36 * k), 0.24 * k, 0.01, sides=4), rgb(90, 56, 40))
    return s


def stone(at, r: float = 0.07) -> Soup:
    s = Soup()
    s.add(ball(at, (r, r * 0.82, r * 0.9), detail=(16, 12)), rgb(188, 192, 204))
    return s


def dust(age: float, at, spread: float = 1.5) -> Soup:
    s = Soup()
    age = min(1.0, age)
    for i in range(30):
        a = i * math.tau / 30
        x, y, z = at
        s.add(ball((x + math.cos(a) * (0.2 + spread * age), y + 0.06 + 0.25 * age * (i % 3), z + math.sin(a) * (0.2 + 0.7 * age)),
                   (0.16 * (1 - age) + 0.03,) * 3, detail=(10, 8)), rgb(206, 180, 140))
    return s


class Film(rk.Film):
    frame = vf.Film.frame

    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title
        say("hook", 0.0, None, title("బైబిల్ కథ", 0), 0.0)
        chain("hook", [(0.0, "9 అడుగులకు\nపైగా యోధుడు!", 100, WHITE), (m("hook", 1) - 0.1, "ఎదురుగా ఒక\nగొర్రెల కాపరి", 100, WHITE),
                       (m("hook", 2) - 0.1, "గెలిచింది\nఎవరు?", 130, YELLOW)])
        say("army", 0.0, None, title("గొల్యాతు"))
        chain("army", [(0.0, "ఫిలిష్తీయుల\nవీరుడు", 108, WHITE), (m("army", 1) - 0.1, "40 రోజులు\nసవాలు!", 120, YELLOW),
                       (m("army", 2) - 0.1, "సైన్యమంతా\nభయం...", 108, PINK)])
        say("david", 0.0, None, title("దావీదు"))
        chain("david", [(0.0, "అన్నలకు\nభోజనం తెచ్చాడు", 92, WHITE), (m("david", 1) - 0.1, "ఆ మాటలు\nవిన్నాడు", 108, WHITE),
                        (m("david", 2) - 0.1, "\"నేను\nవెళ్తాను!\"", 130, YELLOW)])
        say("saul", 0.0, None, title("విశ్వాసం"))
        chain("saul", [(0.0, "రాజు సౌలు\nఆశ్చర్యం", 108, WHITE), (m("saul", 1) - 0.1, "దావీదు\nధైర్యం", 120, WHITE), (m("saul", 2) - 0.1, "సింహం,\nఎలుగుబంటి...", 108, WHITE),
                       (m("saul", 3) - 0.1, "యెహోవాయే\nకాపాడతాడు!", 108, YELLOW)])
        say("stones", 0.0, None, title("5 రాళ్ళు"))
        chain("stones", [(0.0, "కవచం\nవద్దు!", 130, WHITE), (m("stones", 1) - 0.1, "కర్ర,\nవడిసెల", 120, WHITE),
                         (m("stones", 2) - 0.1, "ఐదు నునుపు\nరాళ్ళు", 112, YELLOW)])
        say("face", 0.0, None, title("ఎదురెదురుగా"))
        chain("face", [(0.0, "గొల్యాతు\nనవ్వాడు", 112, PINK), (m("face", 1) - 0.1, "దావీదు\nజవాబు:", 120, WHITE), (m("face", 2) - 0.1, "కత్తి, ఈటె\nనీవి", 108, WHITE),
                       (m("face", 3) - 0.1, "నేను యెహోవా\nనామంలో!", 108, YELLOW)])
        say("stone", 0.0, None, title("ఆ క్షణం!"))
        chain("stone", [(0.0, "ఒక్క\nరాయి!", 150, YELLOW), (m("stone", 1) - 0.1, "గిరగిరా...", 130, WHITE),
                        (m("stone", 2) - 0.1, "నుదుటికి!", 140, YELLOW), (m("stone", 3) - 0.1, "నేల\nకూలాడు!", 150, YELLOW)])
        say("moral", 0.0, None, title("మీ కోసం"))
        chain("moral", [(0.0, "మీ సమస్య\nపెద్దదా?", 112, WHITE), (m("moral", 1) - 0.1, "మీ దేవుడు\nఇంకా పెద్దవాడు!", 100, YELLOW)])
        say("pray", 0.0, None, title("ధైర్యం"))
        chain("pray", [(0.0, "భయపడకండి!\nఒక అడుగు వేయండి", 100, WHITE), (m("pray", 1) - 0.1, "ప్రభువు\nమీతో ఉన్నాడు!", 120, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("1 సమూయేలు 17"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    # ------------------------------------------------ sets
    def stage(self, k: float, look, a=(0.0, 1.9, 7.4), b=(0.0, 1.6, 6.2), aim=1.1) -> Shot:
        shot = Shot(mix(a, b, k), (0.0, aim, 0.0), 40, focus=(0, 0.9, 0.2), reach=4.5)
        shot.look = look
        return shot

    def valley(self, shot: Shot, tents: bool = True) -> None:
        shot.add(self.ground("valley", (206, 170, 112), (176, 140, 92)))
        shot.add(self.kept("hills", lambda: homes.hills(-24.0, 8, (112, 128, 96))))
        if tents:
            shot.add(self.kept("tents", self.camp))

    def camp(self) -> Soup:
        s = Soup()
        for x, z, k in ((-2.4, -5.0, 1.1), (-0.9, -7.5, 1.0), (2.5, -5.5, 1.2), (1.0, -9.0, 1.0), (-3.6, -8.0, 1.2)):
            s.extend(tent((x, 0, z), k))
        return s

    def big(self, t, x, z=-0.4, yaw=-0.35, left="hold", right="out", mouth=0.0, size=1.75, pitch=0.0):
        s = goliath(t, left, right, mouth=mouth)
        if pitch == 0.0:
            s.extend(spear((0.52, 0.0, 0.34), 1.9))
            s.extend(shield((-0.34, 0.78, 0.36), 0.22))
        return put(s, (x, 0.0, z), yaw, size, pitch)

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        k = ease(u / d)
        shot = self.stage(k, vf.BLOOD, (-0.3, 0.8, 7.8), (0.0, 1.5, 6.8), 1.55)
        self.valley(shot)
        shot.add(self.big(t, 0.55, mouth=0.3 * max(0, math.sin(t * 8))))
        shot.add(put(david(t, "down", "chest", sling=True), (-0.68, 0, 0.9), 0.55, 0.82))
        return shot

    def shot_army(self, t, u, d):
        day, fear = self.mark("army", 1), self.mark("army", 2)
        shot = self.stage(ease(u / d), vf.BLOOD if u >= fear - 0.2 else vf.GOLDEN, (0.2, 1.3, 7.4), (-0.2, 1.7, 6.8), 1.4)
        self.valley(shot)
        roar = 0.6 * max(0, math.sin(t * 9)) if day - 0.2 <= u < fear else 0.15
        shot.add(self.big(t, 0.25, -0.9, -0.15, right="raise" if day - 0.2 <= u < fear else "out", mouth=roar))
        for i, (x, z) in enumerate(((-1.05, 1.0), (-0.55, 1.45), (0.95, 1.2))):
            shake = 0.018 * math.sin(t * 24 + i * 2) if u >= fear - 0.2 else 0.0
            shot.add(put(soldier(t, i + 1, scared=u >= fear - 0.2), (x + shake, -0.05, z), math.pi - 0.6 * np.sign(x), 0.62))
        return shot

    def shot_david(self, t, u, d):
        hear, go = self.mark("david", 1), self.mark("david", 2)
        shot = self.stage(ease(u / d), DAY if u < go - 0.2 else vf.GOLDEN, (0.0, 1.8, 6.6), (0.1, 1.4, 5.2), 0.95)
        self.valley(shot)
        walk = ease(u / max(0.6, hear))
        for i, x in enumerate((-0.9, 0.95)):
            shot.add(put(soldier(t, i + 3), (x, 0, -0.5), -0.5 * np.sign(x), 0.95))
        hero = david(t, "chest" if u >= go - 0.2 else "down", "raise" if u >= go - 0.2 else "hold", open_mouth=0.3 if u >= go - 0.2 else 0.0)
        if u < go - 0.2:
            hero.add(ball((0.24, 0.90, 0.36), (0.13, 0.075, 0.10)), rgb(214, 150, 70))  # the bread
        shot.add(put(hero, (-0.9 + 0.9 * walk, 0.02 * abs(math.sin(t * 7)) * (walk < 0.99), 0.55), 0.3 * (1 - walk), 0.9))
        if u >= go - 0.2:
            shot.add(vc.halo(t, (0.0, 1.2, 0.0), 0.55))
        return shot

    def shot_saul(self, t, u, d):
        lion, lord = self.mark("saul", 2), self.mark("saul", 3)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.2, 1.7, 6.6), (-0.1, 1.5, 5.6), 1.0)
        self.valley(shot, tents=False)
        shot.add(self.kept("tent-s", lambda: tent((0.0, 0.0, -3.2), 2.4, (150, 60, 70))))
        king = man(t, "out", "chest", tunic=(70, 60, 150), belt=(214, 160, 40), beard=GREY, hair=GREY, crown=0.85, cloak=(170, 30, 60))
        shot.add(put(king, (-0.68, 0, 0.1), 0.6, 1.02))
        shot.add(put(david(t, "chest", "raise" if u >= lord - 0.2 else "out", open_mouth=0.25 * max(0, math.sin(t * 8))),
                     (0.62, 0, 0.45), -0.55, 0.84))
        if lion - 0.2 <= u < lord - 0.2:
            k = ease((u - lion + 0.2) / 0.4)
            shot.add(put(beast(t, rgb(226, 160, 70), rgb(150, 84, 36)), (-0.68, 1.15, -0.6), 0.25, 0.95 * k + 0.01))
            shot.add(put(beast(t, rgb(110, 72, 52)), (0.68, 1.15, -0.6), -0.25, 0.95 * k + 0.01))
        if u >= lord - 0.2:
            shot.add(vc.halo(t * 3, (0.1, 1.7, -0.9), 0.9))
        return shot

    def shot_stones(self, t, u, d):
        take, five = self.mark("stones", 1), self.mark("stones", 2)
        shot = self.stage(ease(u / d), DAY, (-0.2, 2.0, 6.4), (0.1, 1.5, 4.8), 0.9)
        self.valley(shot, tents=False)
        shot.add(self.kept("stream", self.stream))
        aside = helmet((-0.95, 0.16, 0.2), 1.1)
        aside.add(ball((-0.95, 0.13, 0.55), (0.24, 0.13, 0.20)), BRONZE)
        shot.add(aside)
        hero = david(t, "out" if u < take - 0.2 else "down", "hold", sling=u >= take - 0.2)
        if u >= take - 0.2:
            hero.extend(spear((0.30, 0.0, 0.34), 1.35))
        shot.add(put(hero, (0.0, 0, 0.15), 0.0, 0.92))
        if u >= five - 0.2:
            for i in range(5):
                k = ease((u - five + 0.2 - 0.16 * i) / 0.4)
                if k <= 0:
                    continue
                at = (-0.60 + 0.30 * i, 0.2 + (1.30 + 0.08 * math.sin(math.pi * i / 4)) * k + 0.02 * math.sin(t * 3 + i), 0.6)
                shot.add(stone(at, 0.105))
                shot.glows.append((at, 0.24, 0.55 * k))
        return shot

    def stream(self) -> Soup:
        s = Soup()
        s.add(box((0, 0.008, 1.15), (7.0, 0.012, 0.75)), rgb(72, 150, 200))
        rng = np.random.default_rng(5)
        for _ in range(46):
            x, z = rng.uniform(-2.4, 2.4), 1.15 + rng.choice((-1, 1)) * rng.uniform(0.3, 0.55)
            s.extend(stone((float(x), 0.03, float(z)), float(rng.uniform(0.04, 0.09))))
        return s

    def shot_face(self, t, u, d):
        says, lance, name = self.mark("face", 1), self.mark("face", 2), self.mark("face", 3)
        shot = self.stage(ease(u / d), vf.BLOOD if u < name - 0.2 else vf.COSMIC, (0.4, 0.9, 7.4), (-0.3, 1.5, 6.8), 1.55)
        self.valley(shot)
        laughing = u < says - 0.1
        giant = self.big(t, 0.62, mouth=0.7 * abs(math.sin(t * 10)) if laughing else 0.1, right="out" if u < lance - 0.2 else "raise")
        shot.add(giant)
        shot.add(put(david(t, "chest", "raise" if u >= name - 0.2 else "down", sling=True, open_mouth=0.0 if laughing else 0.3 * abs(math.sin(t * 8))),
                     (-0.66, 0, 0.85), 0.6, 0.86))
        if u >= name - 0.2:
            shot.add(vc.halo(t * 3, (-0.66, 1.25, 0.35), 0.62))
        return shot

    def shot_stone(self, t, u, d):
        whirl, hit, fall = self.mark("stone", 1), self.mark("stone", 2), self.mark("stone", 3)
        fly = hit - 0.45
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.1, 1.5, 7.2), (-0.1, 1.6, 7.6), 1.55)
        self.valley(shot)
        topple = ease((u - fall + 0.35) / 0.75) ** 2
        brow = v3(0.62 - 0.12, 2.42, 0.02)
        if topple <= 0:
            shot.add(self.big(t, 0.62, mouth=0.4 if u < hit else 0.9))
        else:
            shot.add(self.big(t, 0.62 + 0.25 * topple, mouth=0.9, pitch=-1.45 * topple, yaw=-0.35 + 1.45 * topple))
            if topple > 0.85:
                shot.add(dust((u - fall - 0.35) / 1.1, (0.0, 0.0, -0.6), 1.4))
        throwing = u < fly
        shot.add(put(david(t, "down", "raise" if throwing else "out"), (-0.66, 0, 0.85), 0.55, 0.86))
        hand = v3(-0.66 + 0.10, 1.25, 1.0)
        if throwing:
            speed = 7.0 + 12.0 * ease((u - whirl + 0.3) / 1.0)
            a = t * speed
            ring = hand + v3(math.cos(a) * 0.34, 0.16 + math.sin(a) * 0.10, math.sin(a) * 0.22)
            cord = Soup()
            cord.add(tube([hand, ring], 0.009, sides=5), LEATHER)
            for i in range(1, 9):
                b = a - i * 0.28
                cord.add(bead(hand + v3(math.cos(b) * 0.34, 0.16 + math.sin(b) * 0.10, math.sin(b) * 0.22), 0.030 * (1 - i / 10)), rgb(255, 236, 160), FLAT)
            shot.add(cord, stone(tuple(ring), 0.085))
        elif u < hit:
            k = (u - fly) / max(0.1, hit - fly)
            at = mix(hand, brow, k) + v3(0, 0.25 * math.sin(math.pi * k), 0)
            shot.add(stone(tuple(at), 0.10))
            trail = Soup()
            for i in range(1, 9):
                j = max(0.0, k - 0.05 * i)
                trail.add(bead(mix(hand, brow, j) + v3(0, 0.25 * math.sin(math.pi * j), 0), 0.055 * (1 - i / 10)), rgb(255, 244, 180), FLAT)
            shot.add(trail)
            shot.glows.append((tuple(at), 0.35, 0.8))
        elif u < hit + 0.45:
            shot.glows.append((tuple(brow), 1.1, 1.0 - (u - hit) / 0.45))
            burst = Soup()
            for i in range(10):
                a = i * math.tau / 10
                burst.add(bead(brow + v3(math.cos(a), math.sin(a), 0.2) * (0.15 + 1.2 * (u - hit)), 0.04), rgb(255, 230, 90), FLAT)
            shot.add(burst)
        return shot

    def shot_moral(self, t, u, d):
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.6, 6.2), (0.0, 1.4, 5.0), 1.0)
        self.valley(shot)
        shot.add(vc.halo(t, (0.0, 1.45, -0.7), 0.95))
        shot.add(put(david(t, "chest", "raise", sling=True), (0.0, 0, 0.4), 0.0, 0.98))
        shot.add(cast.petals(u * 0.9))
        return shot

    def shot_pray(self, t, u, d):
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.5, 5.4), (0.0, 1.2, 4.4), 0.95)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-p", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 1.3, -0.8), 1.0))
        shot.add(put(david(t, "chest", "raise"), (0.0, 0.05, 0.3), 0.0, 1.0))
        return shot

    def ending(self, t, u, d) -> Shot:
        shot = self.stage(ease(u / d), DAY, (0.0, 1.8, 6.4), (0.0, 1.5, 5.4), 0.95)
        self.valley(shot, tents=False)
        hero = david(t, "down", "raise")
        hero.extend(spear((-0.34, 0.0, 0.12), 1.35))
        shot.add(put(hero, (0.0, 0, 0.0), 0.0, 0.98))
        for i, (x, z, yaw) in enumerate(((-0.72, 0.55, 0.0), (0.72, 0.6, math.pi), (-0.45, 1.15, 0.3))):
            shot.add(put(sheep(t, i), (x, 0, z), yaw, 0.85))
        shot.add(cast.petals(u * 0.9))
        return shot

    shot_end_yt = shot_end_meta = ending

    def over_end_meta(self, image, t, u, d):
        pass  # no hearts here

    over_end_yt = over_end_meta


def score(film: Film, seconds: float) -> np.ndarray:
    """our own music: none of the Mahanavi channel's"""
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    dark, bright = ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p = trance.Part
    parts = [
        p(0.0, cut("army"), dark, pad=1.0, bright=(0.3, 0.7), arp=0.4, bass=0.6, beat="build"),
        p(cut("army"), cut("david"), dark, pad=1.1, bright=(0.15, 0.45), arp=0.35, step=2),
        p(cut("david"), cut("stones"), bright, pad=1.0, bright=(0.35, 0.65), arp=0.45, step=2),
        p(cut("stones"), cut("face"), bright, pad=1.1, bright=(0.3, 0.55), arp=0.3, step=2),
        p(cut("face"), cut("stone"), dark, pad=1.0, bright=(0.25, 0.7), arp=0.55, bass=0.6, kick=0.7, beat="build"),
        p(cut("stone"), cut("moral"), bright, pad=0.9, bright=(0.55, 0.95), arp=0.8, bass=0.8, kick=0.8, hats=0.5),
        p(cut("moral"), cut("pray"), bright, pad=1.2, bright=(0.35, 0.6), arp=0.35, step=2),
        p(cut("pray"), seconds, bright, pad=1.3, bright=(0.3, 0.55), arp=0.2, step=2),
    ]
    hits = [("impact", 0.02, 0.6), ("swell", cut("david"), 1.2), ("impact", cut("face"), 0.5),
            ("crash", cut("stone") + film.mark("stone", 2), 0.6), ("impact", cut("stone") + film.mark("stone", 3) + 0.3, 0.8)]
    return trance.render(seconds, parts, hits)


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-23.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= af.ducking(tune, voice, rate, under=10.0)[:, None]
    extra = np.zeros(n, np.float32)

    def lay(at: float, piece: np.ndarray, level: float) -> None:
        a = int(max(0.0, at) * rate)
        if a < n:
            extra[a: a + len(piece)] += piece[: n - a] * level

    for name, every in (("hook", 0.85), ("face", 0.75), ("stone", 0.5)):
        beat = film.cut(name)
        end = beat + (film.mark(name, 2) - 0.3 if name == "stone" else film.span(name) - 0.4)
        while beat < end:
            lay(beat, rk.thump(rate, 100), 0.22)
            lay(beat + 0.25, rk.thump(rate, 124), 0.16)
            beat += every
    for i in range(5):  # a chime as each stone rises
        lay(film.cut("stones") + film.mark("stones", 2) - 0.2 + 0.16 * i, vf.chime(rate, 880.0 * 2 ** (i / 12 * 2)), 0.05)
    both = voice + extra
    track = tune + np.stack([both + 0.10 * af.room(voice, rate, 41), both + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


af.Film, af.soundtrack = Film, soundtrack

if __name__ == "__main__":
    raise SystemExit(af.main())
