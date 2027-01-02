"""The prodigal son (Luke 15:11-32) as a toon cartoon for the Jesus channel (daily Bible story, 2 Jan 2027). Nothing here posts anything.

  python3 -m channels.stories.toon.prodigal_film --dir out/prodigal --end meta --out out/prodigal/meta.mp4
"""
from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import calm_storm_film as cs
from channels.stories.toon import cast, homes, trance
from channels.stories.toon import david_film as dv
from channels.stories.toon import samaritan_film as sm
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, capsule, frustum, rgb, rz, torus
from channels.stories.toon.film import ease, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = dv.WHITE, dv.YELLOW, dv.PINK
jesus = sm.jesus



def texts_common(self, ref, parts):
    m, say, chain, title = self.mark, self.say, self.chain_of, af.title
    for key, head, pieces in parts:
        say(key, 0.0, None, title("బైబిల్ కథ", 0) if key == "hook" else title(head), *((0.0,) if key == "hook" else ()))
        chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])
    for end, youtube in (("end_yt", True), ("end_meta", False)):
        if end not in self.order:
            continue
        say(end, 0.0, None, title(ref), 0.2)
        say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
        say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))


def day():
    return dv.DAY if hasattr(dv, "DAY") else DAY


def son(t, left="down", right="down", rich=True, **kw):
    return dv.man(t, left, right, tunic=(60, 110, 200) if rich else (140, 128, 108), belt=(214, 170, 50) if rich else (90, 70, 50),
                  beard=None, **kw)


def father(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(236, 228, 206), belt=(120, 60, 40), hair=dv.GREY, beard=dv.GREY, cloak=(110, 70, 140), **kw)


def house(x=0.0, z=-2.4) -> Soup:
    s = Soup()
    s.add(box((x, 0.75, z), (2.2, 1.5, 0.8)), rgb(232, 196, 140))
    s.add(frustum((x, 1.5, z), (x, 2.3, z), 1.55, 0.05, sides=4), rgb(170, 80, 56))
    s.add(box((x, 0.5, z + 0.42), (0.5, 1.0, 0.05)), rgb(110, 70, 44))
    for sx in (-0.65, 0.65):
        s.add(box((x + sx, 0.9, z + 0.42), (0.34, 0.34, 0.05)), rgb(90, 130, 170))
    return s


def pig(t, x, z, yaw=1.0) -> Soup:
    s = Soup()
    pink, dark = rgb(236, 160, 160), rgb(170, 100, 104)
    oid = s.add(ball((0, 0.24, 0), (0.28, 0.2, 0.19)), pink)
    nod = 0.02 * float(np.sin(t * 5 + x * 3))
    s.add(ball((0.28, 0.24 + nod, 0), (0.14, 0.13, 0.13)), pink, oid=oid)
    s.add(ball((0.41, 0.21 + nod, 0), (0.05, 0.06, 0.07)), dark)
    for sz in (-0.08, 0.08):
        s.add(ball((0.27, 0.37 + nod, sz), (0.04, 0.06, 0.02)), dark)
        s.add(ball((0.38, 0.29 + nod, sz * 0.8), (0.02, 0.02, 0.02)), rgb(30, 20, 20))
        for sx in (-0.15, 0.13):
            s.add(capsule((sx, 0.12, sz * 1.3), (sx, 0.0, sz * 1.3), 0.045, 0.04), dark)
    return put(s, (x, 0.0, z), yaw, 1.0)


def coins(t, many=40) -> Soup:
    s = Soup()
    for i in range(many):
        x = -1.6 + (i * 0.731) % 3.2
        y = 2.9 - (t * 1.4 + i * 0.29) % 2.9
        s.add(ball((x, y, -0.4 + (i * 0.37) % 1.4), (0.07, 0.07, 0.02), detail=(12, 8)), rgb(255, 204, 50))
    return s


class Film(dv.Film):
    def texts(self) -> None:
        texts_common(self, "లూకా 15", [
            ("hook", "", [("ఆస్తి తీసుకొని\nవెళ్ళిపోయాడు!", 96, WHITE), ("తిరిగి\nవస్తే?", 130, PINK), ("తండ్రి\nఏం చేశాడు?", 108, YELLOW)]),
            ("ask", "ఆస్తి", [("చిన్న\nకొడుకు", 124, WHITE), ("\"నా వాటా\nఇవ్వు!\"", 112, PINK), ("దూర\nదేశానికి", 124, WHITE)]),
            ("waste", "వృథా", [("అక్కడ...", 130, WHITE), ("డబ్బంతా\nఖర్చు!", 120, PINK), ("స్నేహితులు\nమాయం!", 108, PINK)]),
            ("pigs", "ఆకలి", [("చివరికి...", 124, WHITE), ("పందుల\nమధ్య!", 130, PINK), ("తిండి\nలేదు", 130, PINK)]),
            ("think", "బుద్ధి", [("బుద్ధి\nవచ్చింది", 116, WHITE), ("\"నాన్న\nదగ్గరికి\"", 112, YELLOW), ("\"పనివాడిగా\nఅయినా\"", 104, WHITE)]),
            ("run", "ఎదురుచూపు", [("దూరం\nనుంచే", 124, WHITE), ("తండ్రి\nచూశాడు!", 120, YELLOW), ("పరుగెత్తి\nకౌగిలి!", 116, YELLOW)]),
            ("feast", "విందు", [("కొత్త\nబట్టలు", 124, WHITE), ("పెద్ద\nవిందు!", 130, YELLOW), ("\"నా కొడుకు\nదొరికాడు!\"", 96, YELLOW)]),
            ("moral", "మీ కోసం", [("ఎంత దూరం\nవెళ్ళినా", 104, WHITE), ("తండ్రి\nఎదురుచూస్తున్నాడు", 80, YELLOW), ("తిరిగి\nరండి!", 130, YELLOW)])])

    def land(self, t, u, d, look, a=(0.0, 2.0, 7.4), b=(0.0, 1.7, 6.0), aim=1.1, home=True, grass=(150, 170, 96), rim=(128, 146, 80)):
        shot = self.stage(ease(u / d), look, a, b, aim)
        shot.add(self.ground("land" + str(grass), grass, rim))
        shot.add(self.kept("far", lambda: homes.hills(-24.0, 8, (112, 134, 96))))
        if home:
            shot.add(self.kept("house", house))
        return shot

    def hug(self, t, x=0.0, z=0.9, size=1.0, rich=False) -> Soup:
        s = put(father(t, "hold", "hold", closed=True), (-0.24, 0, 0.0), 1.1, 1.0)
        s.extend(put(son(t, "hold", "hold", rich=rich, closed=True), (0.24, 0, 0.06), -1.1, 0.94))
        return put(s, (x, 0, z), 0.0, size)

    def shot_hook(self, t, u, d):
        back = self.mark("hook", 1)
        if u < back - 0.2:
            shot = self.land(t, u, d, vf.GOLDEN)
            shot.add(put(son(t, "out", "raise"), (-0.4 - 0.9 * ease(u / max(0.5, back)), 0, 1.0), -0.9, 0.95))
            shot.add(put(father(t, "out", "down"), (0.75, 0, 0.5), -0.5, 0.95))
            return shot
        shot = self.land(t, u, d, vf.BLOOD, a=(0.2, 1.7, 6.4), b=(0.1, 1.4, 5.0), aim=0.95)
        shot.add(put(son(t, "chest", "down", rich=False), (-0.85, 0, 1.1), 0.7, 0.9))
        shot.add(put(father(t, "out", "out"), (0.7, 0, 0.6), -0.6, 1.0))
        return shot

    def shot_ask(self, t, u, d):
        go = self.mark("ask", 2)
        shot = self.land(t, u, d, day())
        if u < go - 0.2:
            shot.add(put(son(t, "out", "down", open_mouth=0.3), (-0.7, 0, 1.0), 0.6, 0.95))
            shot.add(put(father(t, "chest", "down"), (0.7, 0, 0.8), -0.5, 1.0))
        else:
            k = ease((u - go) / max(0.6, d - go))
            shot.add(put(son(t, "hold", "down"), (-0.5 - 1.2 * k, 0, 1.2 - 1.2 * k), -1.2, 0.95))
            shot.add(put(father(t, "down", "out"), (0.7, 0, 0.6), -0.9, 1.0))
        return shot

    def shot_waste(self, t, u, d):
        gone = self.mark("waste", 2)
        shot = self.land(t, u, d, vf.COSMIC, home=False, grass=(110, 96, 130), rim=(92, 80, 110))
        shot.add(put(son(t, "raise", "raise" if u < gone else "down"), (0.0, 0, 0.9), 0.0, 1.0))
        if u < gone - 0.2:
            shot.add(coins(t))
            for i, x in enumerate((-1.15, 1.15, -0.65, 0.7)):
                shot.add(put(cs.friend(t * 2, i, "raise", "raise"), (x, 0, 0.5 - 0.5 * (i // 2)), -0.4 if x > 0 else 0.4, 0.8))
        return shot

    def shot_pigs(self, t, u, d):
        shot = self.land(t, u, d, vf.NIGHT if u > self.mark("pigs", 2) else vf.BLOOD, a=(0.0, 1.8, 6.6), b=(0.0, 1.4, 5.0),
                         aim=0.8, home=False, grass=(122, 98, 70), rim=(100, 80, 56))
        shot.add(put(son(t, "chest", "chest", rich=False, closed=u > self.mark("pigs", 2)), (0.0, -0.18, 0.5), 0.0, 0.95))
        for x, z, yaw in ((-0.85, 1.1, 0.4), (0.8, 1.2, 2.7), (-1.1, -0.2, 0.2), (1.05, 0.0, 3.0), (0.25, 1.65, 2.9)):
            shot.add(pig(t, x, z, yaw))
        return shot

    def shot_think(self, t, u, d):
        walk = self.mark("think", 1)
        shot = self.land(t, u, d, vf.GOLDEN, home=u >= walk - 0.2)
        k = ease(max(0.0, u - walk) / max(0.6, d - walk))
        shot.add(put(son(t, "chest", "down", rich=False), (-1.0 + 0.9 * k, 0, 1.4 - 0.5 * k), 0.4 * k, 0.95))
        return shot

    def shot_run(self, t, u, d):
        saw, ran = self.mark("run", 1), self.mark("run", 2)
        shot = self.land(t, u, d, vf.GOLDEN, a=(0.0, 2.2, 8.0), b=(0.0, 1.6, 5.6), aim=1.0)
        if u < ran - 0.2:
            shot.add(put(son(t, "down", "down", rich=False), (-1.25, 0, 1.3), 0.7, 0.9))
            shot.add(put(father(t, "raise" if u > saw else "chest", "down"), (0.75, 0, -0.5), -0.6, 0.95))
        elif u < ran + 0.9:
            k = ease((u - ran + 0.2) / 1.1)
            shot.add(put(son(t, "out", "out", rich=False), (-1.25 + 1.0 * k, 0, 1.3 - 0.4 * k), 0.8, 0.92))
            shot.add(put(father(t * 3, "out", "out"), (0.75 - 0.75 * k, 0, -0.5 + 1.4 * k), -0.9, 0.98))
        else:
            shot.add(self.hug(t, 0.0, 0.9, 1.05))
            shot.add(cast.petals((u - ran) * 0.9))
        return shot

    def shot_feast(self, t, u, d):
        shot = self.land(t, u, d, day(), a=(0.0, 2.2, 7.6), b=(0.0, 1.9, 6.4), aim=1.05)
        table = Soup()
        table.add(box((0.0, 0.40, 1.35), (1.9, 0.09, 0.55)), rgb(150, 96, 54))
        for i, x in enumerate((-0.7, -0.25, 0.25, 0.7)):
            table.add(ball((x, 0.52, 1.35), (0.16, 0.09, 0.16)), rgb(*((230, 140, 60), (200, 60, 60), (240, 200, 80), (120, 170, 80))[i]))
        shot.add(table)
        shot.add(put(son(t, "raise", "chest"), (-0.4, 0, 0.75), 0.1, 0.95))
        shot.add(put(father(t, "out", "raise"), (0.45, 0, 0.75), -0.1, 1.0))
        for i, x in enumerate((-1.35, 1.35)):
            shot.add(put(cs.friend(t * 1.6, i, "raise", "raise"), (x, 0, 0.3), -0.4 if x > 0 else 0.4, 0.8))
        shot.add(cast.petals(u * 0.8))
        return shot

    def shot_moral(self, t, u, d):
        shot = self.land(t, u, d, vf.COSMIC, a=(0.0, 1.8, 6.4), b=(0.0, 1.6, 5.2), home=True)
        shot.add(put(sm.jesus(t, "out", "out"), (0.0, 0, 0.8), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 1.62, 0.5), 0.8))
        shot.add(self.kept("stars", lambda: vc.stars(2, 300, -9.0, 9.0, -1.0, 12.0)))
        return shot

    def ending(self, t, u, d):
        shot = self.land(t, u, d, day())
        shot.add(self.hug(t, 0.0, 1.0, 1.0, rich=True))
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
    parts = [p(0.0, cut("pigs"), bright, pad=1.1, bright=(0.35, 0.65), arp=0.45, bass=0.4),
             p(cut("pigs"), cut("run"), dark, pad=1.1, bright=(0.15, 0.45), arp=0.35, step=2),
             p(cut("run"), cut("moral"), bright, pad=1.1, bright=(0.5, 0.85), arp=0.55, bass=0.5),
             p(cut("moral"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("swell", cut("run"), 1.2), ("crash", cut("run"), 0.35)]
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
