"""Jesus calms the storm (Mark 4:35-41) as a toon cartoon for the Jesus channel (daily Bible story, 2 Jan 2027).
Nothing here posts anything.

  python3 -m channels.stories.toon.calm_storm_film --dir out/calm_storm --end meta --out out/calm_storm/meta.mp4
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
from channels.stories.toon.engine import Soup, ball, box, capsule, frustum, rgb, rz
from channels.stories.toon.film import Shot, ease, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = dv.WHITE, dv.YELLOW, dv.PINK
jesus = sm.jesus


def friend(t, i, left="down", right="down", **kw):
    tunic = ((150, 110, 80), (90, 120, 100), (110, 100, 140), (170, 130, 90))[i % 4]
    return dv.man(t + i * 1.7, left, right, tunic=tunic, belt=(80, 60, 50), beard=dv.HAIR if i % 2 == 0 else dv.GREY, **kw)


def boat() -> Soup:
    """a wooden fishing boat, stern to the left, with a mast and a furled-down sail"""
    s = Soup()
    wood, dark, trim = rgb(150, 96, 54), rgb(108, 68, 40), rgb(196, 140, 82)
    s.add(box((0.0, 0.10, 0.0), (2.5, 0.20, 0.9)), dark)
    for z in (-0.46, 0.46):
        s.add(box((0.0, 0.33, z), (2.5, 0.34, 0.08)), wood)
        s.add(capsule((-1.25, 0.52, z), (1.25, 0.52, z), 0.06, 0.06), trim)
    for side in (-1, 1):  # both ends rise to a point
        for z in (-0.46, 0.46):
            s.add(capsule((side * 1.22, 0.36, z), (side * 1.68, 0.68, 0.0), 0.17, 0.07), wood)
        s.add(capsule((side * 1.22, 0.12, 0.0), (side * 1.66, 0.64, 0.0), 0.16, 0.07), dark)
    s.add(frustum((0.15, 0.1, -0.2), (0.15, 2.7, -0.2), 0.055, 0.04, sides=10), dark)
    s.add(capsule((-0.55, 2.45, -0.2), (0.85, 2.45, -0.2), 0.035, 0.035), dark)
    s.add(box((0.15, 1.95, -0.24), (1.25, 0.95, 0.04)), rgb(228, 214, 180))
    return s


def sea(t, wild: float) -> Soup:
    s = Soup()
    s.add(box((0.0, -0.35, -8.0), (40.0, 0.7, 40.0)), rgb(30, 78, 128))
    for row in range(12):
        z = 2.4 - row * 0.95
        if -0.9 < z < 0.75:
            continue
        colour = rgb(48, 108, 162) if row % 2 else rgb(70, 138, 188)
        for k in range(-6, 7):
            x = k * 0.85 + (row % 3) * 0.28 + 0.25 * math.sin(t * (0.8 + wild) + row)
            h = 0.05 + wild * 0.22 * (0.5 + 0.5 * math.sin(t * 4.2 + k * 1.3 + row * 2.1))
            s.add(ball((x, 0.0, z), (0.52, h, 0.24), detail=(12, 8)), colour)
    return s


def rain(t) -> Soup:
    s = Soup()
    for i in range(70):
        x = -2.6 + (i * 0.731) % 5.2
        y = 4.2 - (t * 6.0 + i * 0.37) % 4.2
        z = -1.5 + (i * 0.419) % 2.8
        s.add(capsule((x, y, z), (x - 0.07, y - 0.24, z), 0.006, 0.006, sides=5), rgb(190, 214, 240))
    return s


class Film(dv.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        say("hook", 0.0, None, title("బైబిల్ కథ", 0), 0.0)
        chain("hook", [(0.0, "పడవ\nమునిగిపోతోంది!", 100, WHITE), (m("hook", 1) - 0.1, "యేసు\nనిద్రలో!", 120, YELLOW),
                       (m("hook", 2) - 0.1, "ఎందుకు?", 150, YELLOW)])
        part("eve", "సాయంత్రం", [("యేసు\nశిష్యులు", 116, WHITE), ("\"అవతలి\nఒడ్డుకు!\"", 112, YELLOW), ("పడవ\nఎక్కారు", 116, WHITE)])
        part("storm", "తుఫాను", [("ఒక్కసారిగా...", 104, WHITE), ("పెద్ద\nతుఫాను!", 130, PINK), ("పడవలోకి\nఅలలు!", 116, PINK)])
        part("sleep", "ప్రశాంతత", [("యేసు\nమాత్రం...", 116, WHITE), ("పడవ\nవెనుక", 116, WHITE), ("హాయిగా\nనిద్ర!", 130, YELLOW)])
        part("wake", "భయం", [("శిష్యులు\nలేపారు", 112, WHITE), ("\"బోధకుడా!\"", 118, PINK), ("\"నీకు\nచింత లేదా?\"", 104, PINK)])
        part("rebuke", "ఆజ్ఞ", [("ఆయన\nలేచాడు", 120, WHITE), ("సముద్రంతో\nఅన్నాడు", 108, WHITE), ("\"ఊరకుండుము!\"", 100, YELLOW)])
        part("calm", "నెమ్మది", [("గాలి\nఆగింది", 124, YELLOW), ("సముద్రం...", 112, WHITE), ("పూర్తి\nనిశ్శబ్దం!", 118, YELLOW)])
        part("ask", "యేసు ప్రశ్న", [("ఆయన\nఅడిగాడు", 116, WHITE), ("\"ఎందుకు\nభయం?\"", 120, YELLOW), ("\"విశ్వాసం\nలేదా?\"", 116, YELLOW)])
        part("pray", "మీ కోసం", [("మీ జీవితంలో\nతుఫానా?", 96, WHITE), ("ప్రభువు\nమీతోనే!", 120, YELLOW), ("ఆమేన్!", 150, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("మార్కు 4"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    def crew(self, t, mode: str) -> Soup:
        """the boat with everyone in it; mode says what Jesus and the friends are doing"""
        s = self.boat_soup()
        if mode == "sleep":
            s.add(box((-0.9, 0.58, 0.02), (0.34, 0.16, 0.34)), rgb(190, 60, 70))
            s.extend(put(jesus(t, "chest", "chest", closed=True).moved(cast.about((0, 0, 0), rz(math.pi / 2))), (0.24, 0.66, 0.24), 0.0, 0.72))
        elif mode == "command":
            s.extend(put(jesus(t, "raise", "out"), (-0.55, 0.22, 0.12), 0.15, 0.86))
        else:
            s.extend(put(jesus(t, "out", "chest"), (-0.6, 0.2, 0.1), 0.3, 0.8))
        scared = mode in ("scared", "sleep", "command")
        for i, x in enumerate((0.35, 0.72, 1.08)):
            pose = ("raise", "out") if scared else ("chest", "chest") if mode == "awe" else ("down", "out")
            s.extend(put(friend(t * (2.2 if scared else 1.0), i, *pose), (x + (0.18 if mode == "sleep" else 0.0), 0.2, -0.12 + 0.14 * (i % 2)), -0.6 - 0.1 * i, 0.68))
        return s

    def boat_soup(self) -> Soup:
        s = Soup()
        s.extend(boat())
        return s

    def sail(self, shot, t, wild: float, mode: str, drift: float = 0.0):
        shot.add(sea(t, wild))
        tilt = wild * 0.16 * math.sin(t * 2.6) + 0.015 * math.sin(t * 1.3)
        b = self.crew(t, mode).moved(cast.about((0, 0.2, 0), rz(tilt)))
        shot.add(put(b, (drift, wild * 0.10 * math.sin(t * 3.4) + 0.02, 0.0), 0.0, 1.0))
        if wild > 0.5:
            shot.add(rain(t))

    def sky(self, t, u, d, look, a=(0.0, 2.2, 8.4), b=(0.0, 2.0, 7.4), aim=1.25):
        return self.stage(ease(u / d), look, a, b, aim)

    def rough(self, t, u, d, wild=1.0, mode="scared", **kw):
        flash = (t % 2.9) < 0.12
        shot = self.sky(t, u, d, vf.COSMIC if flash else vf.NIGHT, **kw)
        self.sail(shot, t, wild, mode)
        return shot

    def shot_hook(self, t, u, d):
        jes = self.mark("hook", 1)
        if u < jes - 0.2:
            return self.rough(t, u, d, mode="scared")
        return self.rough(t, u, d, wild=0.8, mode="sleep", a=(-0.4, 2.2, 7.2), b=(-0.4, 2.0, 6.2), aim=1.05)

    def shot_eve(self, t, u, d):
        shot = self.sky(t, u, d, vf.GOLDEN)
        self.sail(shot, t, 0.08, "talk", drift=-0.5 + 0.6 * ease(u / d))
        return shot

    def shot_storm(self, t, u, d):
        big = self.mark("storm", 1)
        if u < big - 0.2:
            shot = self.sky(t, u, d, vf.BLOOD)
            self.sail(shot, t, 0.35, "talk")
            return shot
        return self.rough(t, u, d, wild=1.25)

    def shot_sleep(self, t, u, d):
        return self.rough(t, u, d, wild=0.8, mode="sleep", a=(-0.4, 2.2, 7.2), b=(-0.4, 1.9, 5.9), aim=1.0)

    def shot_wake(self, t, u, d):
        call = self.mark("wake", 1)
        return self.rough(t, u, d, mode="sleep" if u < call - 0.2 else "scared")

    def shot_rebuke(self, t, u, d):
        peace = self.mark("rebuke", 2)
        shot = self.sky(t, u, d, vf.COSMIC, b=(-0.2, 1.9, 6.4))
        self.sail(shot, t, 1.1 if u < peace else 0.7, "command")
        shot.add(vc.halo(t, (-0.55, 1.35, -0.5), 0.8))
        return shot

    def shot_calm(self, t, u, d):
        k = ease(u / max(0.8, self.mark("calm", 2)))
        shot = self.sky(t, u, d, vf.GOLDEN)
        self.sail(shot, t, 0.45 * (1 - k), "command")
        return shot

    def shot_ask(self, t, u, d):
        shot = self.sky(t, u, d, vf.GOLDEN, a=(-0.2, 2.0, 7.0), b=(-0.2, 1.7, 5.8), aim=1.05)
        self.sail(shot, t, 0.04, "talk")
        return shot

    def shot_pray(self, t, u, d):
        shot = self.sky(t, u, d, vf.COSMIC)
        self.sail(shot, t, 0.06, "awe")
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(vc.halo(t, (-0.6, 1.25, -0.5), 0.9))
        return shot

    def ending(self, t, u, d):
        shot = self.sky(t, u, d, dv.DAY if hasattr(dv, "DAY") else DAY)
        self.sail(shot, t, 0.08, "talk", drift=0.3 * ease(u / d))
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
    parts = [p(0.0, cut("storm"), dark, pad=1.0, bright=(0.3, 0.6), arp=0.4, bass=0.6, beat="build"),
             p(cut("storm"), cut("calm"), dark, pad=1.1, bright=(0.15, 0.4), arp=0.3, step=2),
             p(cut("calm"), cut("ask"), bright, pad=1.1, bright=(0.4, 0.8), arp=0.5, bass=0.4),
             p(cut("ask"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("impact", cut("storm") + film.mark("storm", 2), 0.5), ("swell", cut("calm"), 1.2),
            ("crash", cut("calm"), 0.4)]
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
