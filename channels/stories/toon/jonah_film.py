"""Jonah and the great fish (Jonah 1-3) as a toon cartoon for the Jesus channel (daily Bible story, 2 Jan 2027). Nothing here posts anything.

  python3 -m channels.stories.toon.jonah_film --dir out/jonah --end meta --out out/jonah/meta.mp4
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


def jonah(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(70, 130, 140), belt=(200, 150, 50), beard=dv.HAIR, **kw)


def sailor(t, i):
    return cs.friend(t, i, "raise", "out")


def fish(t, mouth: float = 0.3) -> Soup:
    """a great fish seen from the side, head to the right"""
    s = Soup()
    skin, belly = rgb(70, 110, 150), rgb(190, 214, 226)
    oid = s.add(ball((0.0, 0.55, 0.0), (1.25, 0.62, 0.55), detail=(36, 26)), skin)
    s.add(ball((0.25, 0.34, 0.06), (0.9, 0.38, 0.52), detail=(28, 20)), belly)
    s.add(ball((0.98, 0.42 - 0.12 * mouth, 0.16), (0.36, 0.06 + 0.18 * mouth, 0.34)), rgb(110, 30, 40))
    s.add(ball((0.78, 0.74, 0.46), (0.13, 0.13, 0.08)), rgb(255, 255, 255))
    s.add(ball((0.81, 0.74, 0.53), (0.065, 0.065, 0.04)), rgb(20, 20, 30))
    wag = 0.08 * np.sin(t * 3.0)
    for sy in (1, -1):
        s.add(capsule((-1.1, 0.55, 0.0), (-1.7, 0.55 + sy * 0.52 + wag, 0.0), 0.2, 0.05), skin, oid=oid)
    s.add(capsule((-0.2, 1.08, 0.0), (-0.55, 1.46, 0.0), 0.18, 0.03), skin, oid=oid)
    s.add(capsule((0.1, 0.4, 0.45), (-0.35, 0.05, 0.75), 0.13, 0.04), skin)
    return s


def wall() -> Soup:
    s = Soup()
    for x in (-2.4, -1.5, -0.6, 0.3, 1.2, 2.1):
        h = 1.5 + 0.3 * (int(x * 10) % 3)
        s.add(box((x, h / 2, -2.6), (0.85, h, 0.5)), rgb(214, 174, 116))
        for k in (-0.28, 0.0, 0.28):
            s.add(box((x + k, h + 0.08, -2.6), (0.16, 0.16, 0.5)), rgb(190, 150, 98))
    return s


class Film(dv.Film):
    def texts(self) -> None:
        texts_common(self, "యోనా 1-3", [
            ("hook", "", [("దేవుని నుంచి\nపారిపోయాడు!", 100, WHITE), ("చేప\nమింగేసింది!", 124, PINK), ("తర్వాత?", 150, YELLOW)]),
            ("call", "పిలుపు", [("దేవుడు\nయోనాతో", 112, WHITE), ("\"నీనెవెకు\nవెళ్ళు\"", 112, YELLOW), ("\"నా మాట\nచెప్పు\"", 112, YELLOW)]),
            ("flee", "పారిపోయాడు", [("కానీ\nయోనా", 130, WHITE), ("మరో\nవైపు", 130, PINK), ("ఓడలో\nపరార్!", 124, PINK)]),
            ("storm", "తుఫాను", [("సముద్రంలో...", 100, WHITE), ("భయంకర\nతుఫాను!", 120, PINK), ("ఓడ\nబద్దలా?", 124, PINK)]),
            ("throw", "ఒప్పుకోలు", [("\"ఇది నా\nవల్లే\"", 116, WHITE), ("\"నన్ను\nవేయండి\"", 116, YELLOW), ("సముద్రం\nశాంతం!", 116, YELLOW)]),
            ("fish", "పెద్ద చేప", [("దేవుడు\nపంపాడు", 116, WHITE), ("యోనా\nలోపల!", 130, PINK), ("3 రోజులు\nకడుపులో", 108, YELLOW)]),
            ("pray", "ప్రార్థన", [("చీకటిలో\nప్రార్థన", 112, WHITE), ("దేవుడు\nవిన్నాడు!", 116, YELLOW), ("ఒడ్డున\nపడ్డాడు", 116, WHITE)]),
            ("city", "నీనెవె", [("ఈసారి\nవెళ్ళాడు", 116, WHITE), ("ప్రజలు\nమారారు", 120, WHITE), ("దేవుడు\nక్షమించాడు!", 108, YELLOW)]),
            ("moral", "మీ కోసం", [("పారిపోతున్నారా?", 88, WHITE), ("రెండో\nఅవకాశం!", 124, YELLOW), ("ఆమేన్!", 150, YELLOW)])])

    def sea_shot(self, t, u, d, look, wild, a=(0.0, 2.2, 8.4), b=(0.0, 2.0, 7.2), aim=1.15):
        shot = self.stage(ease(u / d), look, a, b, aim)
        shot.add(cs.sea(t, wild))
        if wild > 0.5:
            shot.add(cs.rain(t))
        return shot

    def ship(self, t, wild, aboard=True, x=0.0) -> Soup:
        s = cs.boat()
        for i, px in enumerate((0.45, 0.95)):
            s.extend(put(sailor(t * (1.0 + wild), i), (px, 0.2, -0.08), -0.5, 0.68))
        if aboard:
            s.extend(put(jonah(t, "chest", "out"), (-0.6, 0.2, 0.1), 0.35, 0.8))
        tilt = wild * 0.15 * float(np.sin(t * 2.6))
        return put(s.moved(cast.about((0, 0.2, 0), rz(tilt))), (x, 0.08 * wild * float(np.sin(t * 3.4)), 0.0), 0.0, 1.0)

    def land(self, t, u, d, look, a=(0.0, 2.0, 7.4), b=(0.0, 1.7, 6.0), aim=1.1):
        shot = self.stage(ease(u / d), look, a, b, aim)
        shot.add(self.ground("sand", (214, 180, 120), (188, 154, 100)))
        return shot

    def belly(self, t, u, d, glow=False):
        shot = self.stage(ease(u / d), vf.BLOOD if not glow else vf.COSMIC, (0.0, 1.4, 5.8), (0.0, 1.2, 4.4), 0.9)
        shot.add(self.ground("belly", (120, 46, 56), (94, 34, 44)))
        ribs = Soup()
        for k in range(4):
            ribs.add(capsule((-1.5, 0.0, -0.5 - 0.8 * k), (-0.9, 1.9, -0.5 - 0.8 * k), 0.09, 0.07), rgb(232, 200, 196))
            ribs.add(capsule((-0.9, 1.9, -0.5 - 0.8 * k), (0.0, 2.3, -0.5 - 0.8 * k), 0.07, 0.07), rgb(232, 200, 196))
            ribs.add(capsule((1.5, 0.0, -0.5 - 0.8 * k), (0.9, 1.9, -0.5 - 0.8 * k), 0.09, 0.07), rgb(232, 200, 196))
            ribs.add(capsule((0.9, 1.9, -0.5 - 0.8 * k), (0.0, 2.3, -0.5 - 0.8 * k), 0.07, 0.07), rgb(232, 200, 196))
        shot.add(ribs)
        shot.add(put(jonah(t, "chest", "chest", closed=glow), (0.0, -0.22, 0.8), 0.0, 0.95))
        if glow:
            shot.add(vc.halo(t, (0.0, 1.3, 0.4), 0.75))
        return shot

    def shot_hook(self, t, u, d):
        big = self.mark("hook", 1)
        if u < big - 0.2:
            shot = self.sea_shot(t, u, d, vf.NIGHT, 1.0)
            shot.add(self.ship(t, 1.0))
            return shot
        shot = self.sea_shot(t, u, d, vf.BLOOD, 0.5, a=(0.0, 1.8, 7.0), b=(0.0, 1.5, 5.4), aim=0.85)
        shot.add(put(fish(t, 0.9), (-0.35, 0.05, 0.6), 0.0, 0.95))
        shot.add(put(jonah(t, "raise", "raise", open_mouth=0.5), (1.15, 0.2, 0.75), -0.3, 0.55))
        return shot

    def shot_call(self, t, u, d):
        shot = self.land(t, u, d, vf.COSMIC, aim=1.2)
        shot.add(put(jonah(t, "chest", "down"), (0.0, 0, 0.8), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 2.35, -0.6), 0.9))
        shot.add(self.kept("stars", lambda: vc.stars(2, 300, -9.0, 9.0, -1.0, 12.0)))
        return shot

    def shot_flee(self, t, u, d):
        shot = self.sea_shot(t, u, d, vf.GOLDEN, 0.1)
        shot.add(self.ship(t, 0.1, x=-0.9 + 1.5 * ease(u / d)))
        return shot

    def shot_storm(self, t, u, d):
        big = self.mark("storm", 1)
        shot = self.sea_shot(t, u, d, vf.BLOOD if u < big - 0.2 else vf.NIGHT, 0.35 if u < big - 0.2 else 1.25)
        shot.add(self.ship(t, 0.35 if u < big - 0.2 else 1.25))
        return shot

    def shot_throw(self, t, u, d):
        go, calm = self.mark("throw", 1), self.mark("throw", 2)
        wild = 1.0 if u < calm - 0.3 else 0.1
        shot = self.sea_shot(t, u, d, vf.NIGHT if wild > 0.5 else vf.GOLDEN, wild)
        inwater = u > go + 1.6
        shot.add(self.ship(t, wild, aboard=not inwater, x=0.3))
        if inwater:
            shot.add(put(jonah(t, "raise", "raise", open_mouth=0.4), (-1.35, -0.45, 1.0), 0.3, 0.8))
        return shot

    def shot_fish(self, t, u, d):
        inside = self.mark("fish", 2)
        if u >= inside - 0.2:
            return self.belly(t, u, d)
        shot = self.sea_shot(t, u, d, vf.COSMIC, 0.3, a=(0.0, 1.8, 7.2), b=(0.0, 1.5, 5.8), aim=0.85)
        k = ease(u / max(0.5, self.mark("fish", 1)))
        shot.add(put(fish(t, 0.9), (-1.6 + 1.5 * k, 0.05, 0.4), 0.0, 1.0))
        if u < self.mark("fish", 1):
            shot.add(put(jonah(t, "raise", "raise", open_mouth=0.4), (1.25, -0.3, 0.7), -0.3, 0.75))
        return shot

    def shot_pray(self, t, u, d):
        out = self.mark("pray", 2)
        if u < out - 0.2:
            return self.belly(t, u, d, glow=True)
        shot = self.land(t, u, d, vf.GOLDEN)
        shot.add(put(fish(t, 0.9), (-1.5, 0.0, -0.6), 0.0, 0.9))
        shot.add(put(jonah(t, "raise", "chest"), (0.65, 0, 1.0), -0.2, 0.95))
        return shot

    def shot_city(self, t, u, d):
        shot = self.land(t, u, d, day(), a=(0.0, 2.3, 8.4), b=(0.0, 2.0, 7.0), aim=1.15)
        shot.add(self.kept("wall", wall))
        changed = u >= self.mark("city", 1) - 0.2
        shot.add(put(jonah(t, "raise", "out", open_mouth=0.25), (-0.9, 0, 1.0), 0.5, 0.95))
        for i, x in enumerate((0.2, 0.75, 1.3, 0.5, 1.05)):
            shot.add(put(cs.friend(t, i, "chest" if changed else "down", "chest" if changed else "out", closed=changed),
                         (x, 0, 0.6 - 0.55 * (i // 3)), -0.5, 0.75))
        if u >= self.mark("city", 2):
            shot.add(cast.petals((u - self.mark("city", 2)) * 0.9))
        return shot

    def shot_moral(self, t, u, d):
        shot = self.land(t, u, d, vf.GOLDEN, a=(0.0, 1.8, 6.4), b=(0.0, 1.6, 5.2))
        shot.add(put(sm.jesus(t, "out", "out"), (0.0, 0, 0.8), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 1.62, 0.5), 0.8))
        return shot

    def ending(self, t, u, d):
        shot = self.sea_shot(t, u, d, day(), 0.1)
        shot.add(put(fish(t, 0.3), (0.0, 0.05, 0.8), 0.0, 0.9))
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
    parts = [p(0.0, cut("storm"), bright, pad=1.1, bright=(0.35, 0.65), arp=0.45, bass=0.4),
             p(cut("storm"), cut("pray"), dark, pad=1.1, bright=(0.15, 0.45), arp=0.35, step=2),
             p(cut("pray"), cut("moral"), bright, pad=1.1, bright=(0.5, 0.85), arp=0.55, bass=0.5),
             p(cut("moral"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("swell", cut("pray"), 1.2), ("crash", cut("pray"), 0.35)]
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
