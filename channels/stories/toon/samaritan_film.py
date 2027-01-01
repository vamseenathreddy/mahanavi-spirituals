"""The Good Samaritan (Luke 10:25-37) as a toon cartoon for the Jesus channel (owner, 2026-12-28: a Bible story Short
every day). Built on the David and Daniel films. Nothing here posts anything.

  python3 -m channels.stories.toon.samaritan_film --dir out/samaritan --end meta --out out/samaritan/meta.mp4
"""
from __future__ import annotations

import math

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, trance
from channels.stories.toon import david_film as dv
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, capsule, frustum, rgb, rz
from channels.stories.toon.film import ease, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = dv.WHITE, dv.YELLOW, dv.PINK


def traveller(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(184, 150, 110), belt=(110, 70, 40), hair=dv.HAIR, beard=dv.HAIR, **kw)


def priest(t, left="chest", right="chest", **kw):
    return dv.man(t, left, right, tunic=(236, 232, 220), belt=(90, 60, 150), beard=dv.GREY, cloak=(80, 50, 130), crown=0.0, **kw)


def levite(t, left="hold", right="down", **kw):
    return dv.man(t, left, right, tunic=(120, 150, 120), belt=(60, 80, 50), beard=dv.HAIR, cloak=(60, 100, 90), **kw)


def samaritan(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(170, 70, 50), belt=(214, 160, 40), beard=dv.HAIR, cloak=(210, 150, 60), **kw)


def keeper(t, left="out", right="down"):
    return dv.man(t, left, right, tunic=(90, 110, 140), belt=(120, 90, 60), hair=dv.GREY, beard=dv.GREY)


def jesus(t, left="out", right="chest", closed=False):
    return dv.man(t, left, right, tunic=(244, 240, 232), belt=(180, 40, 50), hair=dv.BROWN_HAIR, beard=dv.BROWN_HAIR,
                  cloak=(170, 40, 50), closed=closed)


def lying(soup: Soup, at) -> Soup:
    """a figure on its back along the ground, head to the left"""
    return put(soup.moved(cast.about((0, 0, 0), rz(math.pi / 2))), (at[0] + 0.75, at[1] + 0.17, at[2]), 0.0, 1.0)


def donkey(t: float) -> Soup:
    """side on, head to the right"""
    s = Soup()
    fur, dark = rgb(150, 138, 132), rgb(80, 68, 64)
    oid = s.add(capsule((-0.36, 0.62, 0), (0.30, 0.62, 0), 0.23, 0.22), fur)
    for x in (-0.34, 0.26):
        for z in (-0.13, 0.13):
            s.add(capsule((x, 0.55, z), (x, 0.06, z), 0.065, 0.045), fur, oid=oid)
            s.add(ball((x, 0.045, z), (0.06, 0.045, 0.06)), dark)
    nod = 0.025 * math.sin(t * 2.3)
    s.add(capsule((0.32, 0.70, 0), (0.55, 1.00 + nod, 0), 0.13, 0.10), fur, oid=oid)
    s.add(capsule((0.55, 1.02 + nod, 0), (0.78, 0.90 + nod, 0), 0.11, 0.075), fur, oid=oid)
    for z in (-0.06, 0.06):
        s.add(capsule((0.54, 1.10 + nod, z), (0.48, 1.38 + nod, z * 1.6), 0.038, 0.012), fur, oid=oid)
        s.add(ball((0.66, 1.02 + nod, z * 1.5), (0.02, 0.022, 0.02)), dark)
    s.add(capsule((-0.55, 0.68, 0), (-0.66, 0.34, 0), 0.028, 0.02), dark)
    s.add(box((-0.05, 0.85, 0), (0.38, 0.06, 0.46)), rgb(190, 60, 50))
    return s


class Film(dv.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        say("hook", 0.0, None, title("బైబిల్ కథ", 0), 0.0)
        chain("hook", [(0.0, "దారిలో\nగాయపడ్డాడు!", 108, WHITE), (m("hook", 1) - 0.1, "ఇద్దరు చూసి\nవెళ్ళిపోయారు", 104, WHITE),
                       (m("hook", 2) - 0.1, "ఎవరు\nఆగారు?", 140, YELLOW)])
        part("rob", "ప్రయాణం", [("యెరికోకు\nదారి", 112, WHITE), ("దొంగల\nదాడి!", 130, PINK), ("దారి పక్కన\nఒంటరిగా", 104, WHITE)])
        part("priest", "యాజకుడు", [("యాజకుడు\nవచ్చాడు", 112, WHITE), ("చూశాడు...", 120, WHITE), ("తప్పుకుని\nవెళ్ళాడు!", 112, PINK)])
        part("levite", "లేవీయుడు", [("లేవీయుడు\nవచ్చాడు", 112, WHITE), ("చూశాడు...", 120, WHITE), ("అతనూ\nవెళ్ళాడు!", 120, PINK)])
        part("stop", "సమరయుడు", [("సమరయుడు!", 130, YELLOW), ("ఆయనంటే\nచిన్నచూపు", 108, WHITE), ("కానీ మనసు\nకరిగింది!", 108, YELLOW)])
        part("heal", "కరుణ", [("గాయాలకు\nనూనె", 112, WHITE), ("కట్లు\nకట్టాడు", 120, WHITE), ("గాడిద మీద\nసత్రానికి", 104, YELLOW)])
        part("inn", "సత్రం", [("రెండు\nదేనారములు", 108, WHITE), ("\"ఇతన్ని\nచూసుకో\"", 112, YELLOW), ("\"మిగతాది\nనేనిస్తాను\"", 104, YELLOW)])
        part("moral", "యేసు ప్రశ్న", [("పొరుగువాడు\nఎవరు?", 104, WHITE), ("కరుణ\nచూపినవాడే!", 108, YELLOW),
                                      ("నువ్వూ\nఅలాగే చెయ్యి", 104, YELLOW)])
        part("pray", "ఈ రోజు", [("సహాయం\nకావాలా?", 120, WHITE), ("తప్పుకోకండి!", 112, YELLOW), ("ఆమేన్!", 150, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("లూకా 10"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    def inn(self) -> Soup:
        s = Soup()
        s.add(box((0.0, 1.0, -1.6), (3.2, 2.0, 0.6)), rgb(214, 180, 132))
        s.add(box((0.0, 2.08, -1.6), (3.5, 0.16, 0.8)), rgb(150, 96, 60))
        s.add(box((-0.75, 0.65, -1.28), (0.66, 1.3, 0.06)), rgb(98, 62, 42))
        for x in (0.45, 1.15):
            s.add(box((x, 1.3, -1.28), (0.4, 0.44, 0.06)), rgb(255, 214, 120))
        s.add(frustum((1.9, 0.0, -0.9), (1.9, 0.6, -0.9), 0.26, 0.2, sides=12), rgb(176, 110, 70))
        return s

    def road(self, shot):
        self.valley(shot, tents=False)

    def passer(self, t, u, d, key, figure, look):
        see, away = self.mark(key, 1), self.mark(key, 2)
        shot = self.stage(ease(u / d), look, (0.0, 1.7, 6.6), (0.0, 1.4, 5.6), 0.9)
        self.road(shot)
        shot.add(lying(traveller(0.0, "chest", "down"), (0.05, 0, 0.55)))
        if u < see - 0.2:
            x = -1.7 + 1.2 * ease(u / max(0.6, see))
            yaw = 0.5
        elif u < away - 0.2:
            x, yaw = -0.5, 0.15
        else:
            x, yaw = -0.5 + 1.9 * ease((u - away + 0.2) / max(0.8, d - away)), 0.9
        moving = u < see - 0.2 or u >= away - 0.2
        shot.add(put(figure(t), (x, 0.04 * abs(math.sin(t * 9)) * moving, -0.45), yaw, 1.0))
        return shot

    def shot_hook(self, t, u, d):
        shot = self.stage(ease(u / d), vf.BLOOD, (-0.3, 1.2, 6.8), (0.1, 1.3, 5.4), 0.9)
        self.road(shot)
        shot.add(lying(traveller(0.0, "chest", "down"), (0.0, 0, 0.55)))
        shot.add(put(priest(t), (-0.75, 0, -0.9), -0.8, 0.9), put(levite(t), (0.8, 0, -1.2), 0.8, 0.9))
        return shot

    def shot_rob(self, t, u, d):
        hit, left = self.mark("rob", 1), self.mark("rob", 2)
        shot = self.stage(ease(u / d), DAY if u < hit - 0.2 else vf.BLOOD, (0.0, 1.8, 6.8), (0.0, 1.5, 5.8), 0.9)
        self.road(shot)
        if u < left - 0.2:
            x = -0.8 + 0.8 * ease(u / max(0.6, hit))
            shot.add(put(traveller(t, "hold", "out"), (x, 0.04 * abs(math.sin(t * 9)) * (u < hit), 0.3), 0.4, 1.0))
            if u >= hit - 0.2:
                for i, sx in enumerate((-1.15, 1.0)):
                    shot.add(put(dv.man(t + i, "raise", "out", tunic=(60, 52, 60), belt=(40, 30, 30), beard=dv.HAIR, angry=True),
                                 (sx, 0, -0.1), -0.7 * np.sign(sx), 0.98))
        else:
            shot.add(lying(traveller(0.0, "chest", "down"), (0.0, 0, 0.5)))
        return shot

    def shot_priest(self, t, u, d):
        return self.passer(t, u, d, "priest", priest, DAY)

    def shot_levite(self, t, u, d):
        return self.passer(t, u, d, "levite", levite, vf.GOLDEN)

    def shot_stop(self, t, u, d):
        heart = self.mark("stop", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.8, 6.8), (0.0, 1.3, 5.2), 0.9)
        self.road(shot)
        shot.add(lying(traveller(0.0, "chest", "down"), (0.25, 0, 0.6)))
        x = -1.9 + 1.25 * ease(u / max(0.8, heart))
        down = -0.3 * ease((u - heart + 0.2) / 0.5)
        shot.add(put(donkey(t), (x - 0.35, 0, -0.9), 0.0, 1.0))
        shot.add(put(samaritan(t, "out", "chest" if u >= heart else "out"), (x + 0.1, down, 0.0), 0.35, 1.02))
        if u >= heart - 0.2:
            shot.add(vc.halo(t, (x + 0.1, 1.25, -0.5), 0.6))
        return shot

    def shot_heal(self, t, u, d):
        tie, lift = self.mark("heal", 1), self.mark("heal", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.1, 1.5, 6.0), (0.0, 1.3, 5.0), 0.9)
        self.road(shot)
        if u < lift - 0.2:
            shot.add(lying(traveller(0.0, "chest", "down"), (0.15, 0, 0.6)))
            reach = math.sin(t * 5) * 0.04
            shot.add(put(samaritan(t, "out", "out"), (-0.35 + reach, -0.34, -0.05), 0.35, 1.02))
            if u >= tie - 0.2:
                for i, x in enumerate((0.0, 0.14, 0.28)):
                    shot.add(put(ball_of(rgb(250, 250, 246)), (x, 0.36 - 0.01 * i, 0.72), 0.0, 1.0))
        else:
            x = -0.5 + 1.0 * ease((u - lift + 0.2) / max(1.0, d - lift))
            shot.add(put(donkey(t), (x, 0, 0.0), 0.0, 1.05))
            shot.add(put(traveller(t, "chest", "chest", nod=0.25), (x - 0.08, 0.42, -0.05), 0.5, 0.82))
            shot.add(put(samaritan(t, "out", "down"), (x + 1.0, 0.04 * abs(math.sin(t * 8)), 0.25), 0.8, 0.98))
        return shot

    def shot_inn(self, t, u, d):
        care, more = self.mark("inn", 1), self.mark("inn", 2)
        shot = self.stage(ease(u / d), vf.NIGHT if u >= more + 1.2 else vf.GOLDEN, (0.0, 1.7, 6.4), (0.0, 1.4, 5.4), 0.95)
        shot.add(self.ground("yard", (190, 160, 116), (160, 132, 96)), self.kept("inn", self.inn))
        shot.add(put(samaritan(t, "out", "raise" if u >= more - 0.2 else "chest"), (-0.65, 0, 0.3), 0.45, 1.0))
        shot.add(put(keeper(t, "out", "chest" if u >= care - 0.2 else "down"), (0.6, 0, 0.3), -0.45, 0.98))
        for i, x in enumerate((-0.07, 0.09)):
            coin = Soup()
            coin.add(ball((0, 0, 0), (0.07, 0.07, 0.02)), rgb(255, 206, 80))
            shot.add(put(coin, (x, 1.0 + 0.02 * math.sin(t * 4 + i), 0.75), 0.0, 1.0))
        return shot

    def shot_moral(self, t, u, d):
        go = self.mark("moral", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.6, 6.2), (0.0, 1.4, 5.0), 1.0)
        self.road(shot)
        shot.add(vc.halo(t, (0.0, 1.4, -0.7), 0.95))
        shot.add(put(jesus(t, "out", "raise" if u >= go - 0.2 else "chest"), (0.0, 0, 0.4), 0.0, 1.05))
        for i, x in enumerate((-1.0, 1.0)):
            shot.add(put(dv.man(t + i, "chest", "down", tunic=((150, 110, 80), (90, 120, 100))[i], beard=dv.HAIR), (x, -0.28, -0.2),
                         -0.5 * np.sign(x), 0.82))
        return shot

    def shot_pray(self, t, u, d):
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.5, 5.4), (0.0, 1.2, 4.4), 0.95)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-p", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 1.3, -0.8), 1.0))
        shot.add(put(samaritan(t, "out", "out"), (-0.3, 0.05, 0.3), 0.3, 1.0))
        shot.add(put(traveller(t, "chest", "out"), (0.45, 0.05, 0.25), -0.4, 0.95))
        return shot

    def ending(self, t, u, d):
        shot = self.stage(ease(u / d), DAY, (0.0, 1.8, 6.4), (0.0, 1.5, 5.4), 0.95)
        self.road(shot)
        shot.add(put(donkey(t), (-0.75, 0, -0.3), 0.0, 0.9))
        shot.add(put(samaritan(t, "down", "raise"), (0.35, 0, 0.2), 0.0, 0.98))
        shot.add(cast.petals(u * 0.9))
        return shot

    shot_end_yt = shot_end_meta = ending


def ball_of(colour) -> Soup:
    s = Soup()
    s.add(ball((0, 0, 0), (0.09, 0.07, 0.19)), colour)
    return s


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    dark, bright = ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p = trance.Part
    parts = [p(0.0, cut("rob"), dark, pad=1.0, bright=(0.3, 0.6), arp=0.4, bass=0.6, beat="build"),
             p(cut("rob"), cut("stop"), dark, pad=1.1, bright=(0.15, 0.4), arp=0.3, step=2),
             p(cut("stop"), cut("moral"), bright, pad=1.1, bright=(0.4, 0.8), arp=0.5, bass=0.4),
             p(cut("moral"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("impact", cut("rob") + film.mark("rob", 1), 0.5), ("swell", cut("stop"), 1.2),
            ("crash", cut("stop"), 0.4)]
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
