"""Zacchaeus (Luke 19:1-10) as a toon cartoon for the Jesus channel (daily Bible story, 1 Jan 2027). Built on the
David and Samaritan films. Nothing here posts anything.

  python3 -m channels.stories.toon.zacchaeus_film --dir out/zacchaeus --end meta --out out/zacchaeus/meta.mp4
"""
from __future__ import annotations

import math

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, trance
from channels.stories.toon import david_film as dv
from channels.stories.toon import samaritan_film as sm
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, capsule, frustum, rgb
from channels.stories.toon.film import Shot, ease, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = dv.WHITE, dv.YELLOW, dv.PINK
jesus = sm.jesus
SMALL = 0.68


def zac(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(92, 70, 150), belt=(224, 170, 40), hair=dv.HAIR, beard=dv.HAIR, cloak=(150, 40, 90), **kw)


def folk(t, i, left="down", right="down", **kw):
    tunic = ((150, 110, 80), (90, 120, 100), (110, 100, 140), (170, 130, 90))[i % 4]
    return dv.man(t + i * 1.7, left, right, tunic=tunic, belt=(80, 60, 50), beard=dv.HAIR if i % 2 == 0 else dv.GREY, **kw)


def tree() -> Soup:
    """a sycamore with a low branch to the right, strong enough to sit on"""
    s = Soup()
    bark, leaf, deep = rgb(120, 82, 52), rgb(70, 140, 60), rgb(48, 112, 48)
    oid = s.add(capsule((0.0, 0.0, 0.0), (0.0, 2.3, 0.0), 0.24, 0.16), bark)
    s.add(capsule((0.0, 1.35, 0.0), (1.05, 1.5, 0.1), 0.13, 0.08), bark, oid=oid)
    s.add(capsule((0.0, 1.9, 0.0), (-0.7, 2.4, 0.0), 0.10, 0.05), bark, oid=oid)
    for i, (x, y, z, r) in enumerate(((0.0, 2.75, -0.1, 0.62), (-0.75, 2.5, 0.0, 0.46), (0.75, 2.6, -0.15, 0.48),
                                       (0.35, 3.15, -0.1, 0.42), (-0.4, 3.05, 0.0, 0.44), (1.25, 2.3, -0.2, 0.32))):
        s.add(ball((x, y, z), (r, r * 0.8, r * 0.7)), leaf if i % 2 == 0 else deep)
    return s


class Film(dv.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        say("hook", 0.0, None, title("బైబిల్ కథ", 0), 0.0)
        chain("hook", [(0.0, "అందరూ\nదూరం పెట్టారు", 104, WHITE), (m("hook", 1) - 0.1, "యేసు\nవస్తానన్నాడు!", 108, YELLOW),
                       (m("hook", 2) - 0.1, "ఎందుకు?", 150, YELLOW)])
        part("who", "జక్కయ్య", [("ధనవంతుడు\nజక్కయ్య", 108, WHITE), ("పన్నులు\nవసూలు", 112, WHITE), ("అందరికీ\nకోపం!", 120, PINK)])
        part("crowd", "జనం", [("యేసు\nవచ్చాడు!", 120, YELLOW), ("చూడాలని\nఆశ", 112, WHITE), ("పొట్టివాడు!\nజనం అడ్డు", 104, PINK)])
        part("tree", "మేడి చెట్టు", [("ముందుకు\nపరుగు!", 120, WHITE), ("చెట్టు\nఎక్కాడు", 120, WHITE), ("కొమ్మ మీద\nఎదురుచూపు", 104, YELLOW)])
        part("look", "పిలుపు", [("యేసు\nఆగాడు", 120, WHITE), ("పైకి\nచూశాడు!", 120, WHITE), ("\"జక్కయ్యా,\nదిగు!\"", 116, YELLOW)])
        part("murmur", "గొణుగుడు", [("సంతోషంగా\nదిగాడు", 108, WHITE), ("కానీ\nజనం...", 120, WHITE), ("\"పాపి\nఇంటికా?\"", 116, PINK)])
        part("change", "మార్పు", [("జక్కయ్య\nలేచాడు", 112, WHITE), ("\"సగం\nపేదలకు\"", 116, YELLOW), ("\"నాలుగు రెట్లు\nతిరిగిస్తా\"", 100, YELLOW)])
        part("moral", "యేసు మాట", [("\"ఈ ఇంటికి\nరక్షణ\"", 108, YELLOW), ("తప్పిపోయిన\nవారిని", 108, WHITE), ("వెదకి\nరక్షించడానికే!", 100, YELLOW)])
        part("pray", "కొత్త సంవత్సరం", [("హృదయం\nతెరవండి", 116, YELLOW), ("కొత్త\nజీవితం!", 130, WHITE), ("ఆమేన్!", 150, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("లూకా 19"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    def house(self) -> Soup:
        s = Soup()
        s.add(box((0.0, 1.1, -1.7), (3.4, 2.2, 0.5)), rgb(222, 188, 138))
        s.add(box((0.0, 2.28, -1.7), (3.7, 0.16, 0.7)), rgb(160, 100, 62))
        for x in (-1.0, 1.0):
            s.add(box((x, 1.45, -1.43), (0.46, 0.5, 0.06)), rgb(255, 214, 120))
        return s

    def table(self, t) -> Soup:
        s = Soup()
        s.add(box((0.0, 0.5, 0.85), (1.5, 0.1, 0.5)), rgb(140, 92, 56))
        for x in (-0.65, 0.65):
            s.add(box((x, 0.22, 0.85), (0.09, 0.46, 0.09)), rgb(110, 72, 44))
        for x in (-0.4, 0.05, 0.45):
            s.add(ball((x, 0.6, 0.85), (0.14, 0.06, 0.12)), rgb(214, 164, 90))
        s.add(frustum((0.22, 0.55, 0.9), (0.22, 0.78, 0.9), 0.07, 0.05, sides=10), rgb(176, 110, 70))
        return s

    def road(self, shot):
        self.valley(shot, tents=False)

    def shot_hook(self, t, u, d):
        come = self.mark("hook", 1)
        shot = self.stage(ease(u / d), vf.BLOOD if u < come - 0.2 else vf.GOLDEN, (0.0, 1.3, 6.6), (0.0, 1.3, 5.2), 0.9)
        self.road(shot)
        shot.add(put(zac(t, "chest", "down", nod=0.3), (0.0 if u < come - 0.2 else -0.3, 0, 0.5), 0.0, SMALL))
        if u < come - 0.2:
            shot.add(put(folk(t, 0, "out", "down", angry=True), (-1.0, 0, -0.3), 0.7, 0.95),
                     put(folk(t, 1, "down", "out", angry=True), (1.0, 0, -0.3), -0.7, 0.95))
        else:
            shot.add(vc.halo(t, (0.5, 1.3, -0.4), 0.7), put(jesus(t, "out", "chest"), (0.55, 0, 0.1), -0.4, 1.0))
        return shot

    def shot_who(self, t, u, d):
        tax, angry = self.mark("who", 1), self.mark("who", 2)
        shot = self.stage(ease(u / d), DAY if u < angry - 0.2 else vf.BLOOD, (0.0, 1.6, 6.4), (0.0, 1.3, 5.2), 0.85)
        self.road(shot)
        shot.add(self.table(t))
        for i in range(7):
            coin = Soup()
            coin.add(ball((0, 0, 0), (0.09, 0.03, 0.09)), rgb(255, 206, 80))
            shot.add(put(coin, (-0.62 + 0.04 * (i % 2), 0.58 + 0.055 * i, 0.9), 0.0, 1.0))
        shot.add(put(zac(t, "chest", "out" if u >= tax - 0.2 else "chest"), (0.0, 0, 0.2), 0.0, 0.82))
        if u >= angry - 0.2:
            for i, x in enumerate((-1.1, 1.1)):
                shot.add(put(folk(t, i, "raise" if i == 0 else "out", "out", angry=True), (x, 0, 0.0), -0.6 * math.copysign(1, x), 0.92))
        return shot

    def wall(self, shot, t, jx):
        shot.add(vc.halo(t, (jx, 1.35, -0.8), 0.6), put(jesus(t, "out", "raise"), (jx, 0.03 * abs(math.sin(t * 7)), -0.55), 0.0, 1.05))
        for i, x in enumerate((-0.95, -0.45, 0.2)):
            shot.add(put(folk(t, i, "raise" if i == 1 else "down", "out"), (x, 0.02 * abs(math.sin(t * 6 + i)), 0.05), 2.8 - 0.2 * i, 0.93))

    def shot_crowd(self, t, u, d):
        see, but = self.mark("crowd", 1), self.mark("crowd", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.3, 1.6, 6.6), (0.6, 1.2, 5.0), 0.85)
        self.road(shot)
        self.wall(shot, t, -0.9 + 0.7 * ease(u / d))
        hop = 0.22 * abs(math.sin((u - see) * 5.5)) if u >= see - 0.2 else 0.0
        shot.add(put(zac(t, "raise" if u >= but - 0.2 else "chest", "down"), (0.72, hop, 0.65), -0.6, SMALL))
        return shot

    def shot_tree(self, t, u, d):
        climb, sit = self.mark("tree", 1), self.mark("tree", 2)
        shot = self.stage(ease(u / d), DAY, (0.0, 1.9, 7.2), (0.3, 1.9, 5.8), 1.45)
        self.road(shot)
        shot.add(put(self.kept("sycamore", tree), (-0.25, 0, -0.1), 0.0, 1.0))
        if u < climb - 0.1:
            x = -2.0 + 1.55 * ease(u / max(0.6, climb - 0.1))
            shot.add(put(zac(t, "out", "out"), (x, 0.08 * abs(math.sin(t * 12)), 0.45), 0.9, SMALL))
        else:
            up = ease((u - climb + 0.1) / max(0.8, sit - climb))
            x, y = -0.3 + 0.95 * up, 1.42 * up
            shot.add(put(zac(t, "raise" if up < 1 else "chest", "raise" if up < 1 else "down"), (x, y, 0.3), 0.0, SMALL))
        return shot

    def perch(self, shot, t):
        shot.add(put(self.kept("sycamore", tree), (-0.25, 0, -0.1), 0.0, 1.0))

    def shot_look(self, t, u, d):
        up, call = self.mark("look", 1), self.mark("look", 2)
        near = u >= call + 1.6
        if near:  # close on the man in the tree as he hears his name
            k = ease((u - call - 1.6) / max(1.0, d - call - 1.6))
            shot = Shot((0.4, 1.9, 4.6 - 0.6 * k), (0.45, 1.85, 0.0), 40, focus=(0.6, 1.9, 0.3), reach=4.0)
            shot.look = vf.GOLDEN
        else:
            shot = self.stage(ease(u / d), vf.GOLDEN, (-0.1, 1.5, 6.6), (0.0, 1.7, 5.8), 1.35)
        self.road(shot)
        self.perch(shot, t)
        shot.add(put(zac(t, "chest", "out" if u >= call else "chest", nod=0.3 if u < call else 0.0), (0.65, 1.42, 0.3), -0.3, SMALL))
        x = -1.9 + 1.55 * ease(u / max(0.8, up))
        shot.add(vc.halo(t, (x, 1.3, -0.3), 0.55))
        shot.add(put(jesus(t, "out", "raise" if u >= up - 0.2 else "down"), (x, 0, 0.55), 0.5 if u >= up - 0.2 else 0.9, 1.0))
        return shot

    def shot_murmur(self, t, u, d):
        but = self.mark("murmur", 1)
        shot = self.stage(ease(u / d), vf.GOLDEN if u < but - 0.2 else DAY, (0.0, 1.7, 6.6), (0.0, 1.4, 5.4), 0.9)
        self.road(shot)
        shot.add(self.kept("house", self.house))
        walk = ease(u / d)
        shot.add(put(zac(t, "raise", "out"), (0.45 + 0.25 * walk, 0.05 * abs(math.sin(t * 9)), -0.2), 0.3, SMALL))
        shot.add(put(jesus(t, "out", "chest"), (-0.3 + 0.3 * walk, 0.03 * abs(math.sin(t * 7)), -0.35), 0.4, 1.0))
        if u >= but - 0.2:
            for i, x in enumerate((-1.05, 1.05)):
                shot.add(put(folk(t, i, "chest", "out", angry=True), (x, 0, 0.75), -0.9 * math.copysign(1, x), 0.9))
        return shot

    def shot_change(self, t, u, d):
        half, four = self.mark("change", 1), self.mark("change", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.7, 6.4), (0.0, 1.3, 5.2), 0.85)
        self.road(shot)
        shot.add(self.kept("house", self.house), self.table(t))
        shot.add(put(jesus(t, "out", "chest"), (-0.6, 0, 0.15), 0.35, 0.98))
        shot.add(put(zac(t, "out" if u >= half - 0.2 else "chest", "raise" if u >= four - 0.2 else "chest"), (0.35, 0, 0.2), -0.2, 0.8))
        if u >= half - 0.2:
            shot.add(put(folk(t, 3, "out", "chest"), (1.25, 0, 0.55), -0.9, 0.85))
            for i in range(6):
                k = ((u - half) * 0.9 + i / 6) % 1.0
                coin = Soup()
                coin.add(ball((0, 0, 0), (0.07, 0.07, 0.025)), rgb(255, 206, 80))
                shot.add(put(coin, (0.5 + 0.65 * k, 0.75 + 0.45 * math.sin(math.pi * k), 0.8), 0.0, 1.0))
        return shot

    def shot_moral(self, t, u, d):
        lost = self.mark("moral", 1)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.6, 6.2), (0.0, 1.3, 4.8), 0.95)
        self.road(shot)
        shot.add(self.kept("house", self.house), vc.halo(t, (-0.25, 1.4, -0.6), 0.9))
        shot.add(put(jesus(t, "out", "raise" if u >= lost - 0.2 else "chest"), (-0.3, 0, 0.3), 0.25, 1.05))
        shot.add(put(zac(t, "chest", "chest", nod=0.25), (0.55, -0.12, 0.55), -0.45, 0.72))
        return shot

    def shot_pray(self, t, u, d):
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.5, 5.4), (0.0, 1.2, 4.4), 0.95)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-p", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (-0.2, 1.3, -0.8), 1.0))
        shot.add(put(jesus(t, "out", "out"), (-0.3, 0.05, 0.25), 0.25, 1.0))
        shot.add(put(zac(t, "chest", "chest"), (0.45, 0.05, 0.35), -0.4, 0.8))
        return shot

    def ending(self, t, u, d):
        shot = self.stage(ease(u / d), DAY, (0.0, 1.8, 6.4), (0.0, 1.5, 5.4), 1.1)
        self.road(shot)
        shot.add(put(self.kept("sycamore", tree), (-1.0, 0, -0.9), 0.0, 0.9))
        shot.add(put(jesus(t, "down", "raise"), (0.0, 0, 0.2), 0.0, 0.98), put(zac(t, "raise", "down"), (0.75, 0, 0.45), -0.2, SMALL))
        shot.add(cast.petals(u * 0.9))
        return shot

    shot_end_yt = shot_end_meta = ending


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    dark, bright = ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p = trance.Part
    parts = [p(0.0, cut("who"), dark, pad=1.0, bright=(0.3, 0.6), arp=0.4, bass=0.6, beat="build"),
             p(cut("who"), cut("look"), dark, pad=1.1, bright=(0.15, 0.4), arp=0.3, step=2),
             p(cut("look"), cut("moral"), bright, pad=1.1, bright=(0.4, 0.8), arp=0.5, bass=0.4),
             p(cut("moral"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("impact", cut("who") + film.mark("who", 2), 0.5), ("swell", cut("look"), 1.2),
            ("crash", cut("look"), 0.4)]
    tune = trance.render(n / rate, parts, hits)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-23.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= af.ducking(tune, voice, rate, under=10.0)[:, None]
    track = tune + np.stack([voice + 0.10 * af.room(voice, rate, 41), voice + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


af.Film, af.soundtrack = Film, soundtrack

if __name__ == "__main__":
    raise SystemExit(af.main())
