"""Noah's ark (Genesis 6-9) as a toon cartoon for the Jesus channel (daily Bible story, 3 Jan 2027). Nothing here posts anything.

  python3 -m channels.stories.toon.noah_film --dir out/noah --end meta --out out/noah/meta.mp4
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


def noah(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(150, 96, 60), belt=(214, 176, 80), beard=(232, 232, 228), **kw)


WOOD, DARK = (150, 100, 56), (108, 70, 40)


def ark(roof=True, grown=1.0) -> Soup:
    """the ark seen from the side; grown below 1 shows it half built"""
    s = Soup()
    for i in range(5):
        if i / 5 >= grown:
            break
        w = 2.5 + 0.22 * i
        s.add(box((0.0, 0.12 + 0.19 * i, -0.4), (w, 0.17, 0.9)), rgb(*(WOOD if i % 2 else DARK)))
    if roof:
        s.add(box((0.0, 1.3, -0.4), (1.9, 0.55, 0.75)), rgb(*WOOD))
        s.add(box((0.0, 1.64, -0.4), (2.15, 0.14, 0.9)), rgb(*DARK))
        s.add(box((0.0, 1.28, 0.0), (0.34, 0.34, 0.06)), rgb(60, 36, 22))
    else:
        for x in (-1.2, -0.4, 0.4, 1.2):
            s.add(box((x, 0.9, -0.4), (0.1, 1.1, 0.1)), rgb(*DARK))
    return s


def beast(t, kind: int) -> Soup:
    """0 elephant, 1 giraffe, 2 lion, 3 sheep; faces right"""
    s = Soup()
    hide = rgb(*((150, 156, 168), (232, 182, 72), (214, 140, 52), (244, 240, 232))[kind])
    bob = 0.02 * np.sin(t * 6.0 + kind)
    body = s.add(ball((0.0, 0.5 + bob, 0.0), (0.42, 0.28, 0.24)), hide)
    for x in (-0.24, 0.24):
        s.add(capsule((x, 0.4, 0.0), (x, 0.06, 0.0), 0.09, 0.08), hide, oid=body)
    neck = {0: (0.42, 0.68), 1: (0.52, 1.3), 2: (0.44, 0.78), 3: (0.42, 0.72)}[kind]
    if kind == 1:
        s.add(capsule((0.25, 0.6, 0.0), (neck[0], neck[1], 0.0), 0.1, 0.08), hide, oid=body)
    if kind == 2:
        s.add(ball((neck[0], neck[1] + bob, -0.02), (0.27, 0.27, 0.18)), rgb(140, 78, 32))
    head = rgb(60, 50, 46) if kind == 3 else hide
    s.add(ball((neck[0], neck[1] + bob, 0.06), (0.2, 0.18, 0.18)), head)
    if kind == 0:
        s.add(capsule((0.56, 0.64, 0.08), (0.68, 0.2, 0.08), 0.08, 0.05), hide)
        s.add(ball((0.3, 0.72, 0.14), (0.14, 0.2, 0.05)), rgb(176, 160, 172))
    for dx in (0.04, 0.16):
        s.add(ball((neck[0] + dx, neck[1] + 0.05 + bob, 0.23), (0.03, 0.035, 0.02)), rgb(20, 18, 24))
    return s


def dove(t, leaf=False) -> Soup:
    s = Soup()
    white = rgb(250, 250, 252)
    s.add(ball((0.0, 0.0, 0.0), (0.24, 0.13, 0.13)), white)
    s.add(ball((0.22, 0.1, 0.02), (0.1, 0.09, 0.09)), white)
    flap = 0.2 * np.sin(t * 9.0)
    for side in (1, -1):
        s.add(capsule((0.0, 0.04, 0.08 * side), (-0.12, 0.28 + flap, 0.3 * side), 0.08, 0.02), white)
    s.add(capsule((0.3, 0.1, 0.02), (0.38, 0.08, 0.02), 0.025, 0.005), rgb(232, 150, 40))
    s.add(ball((0.26, 0.13, 0.11), (0.018, 0.018, 0.012)), rgb(20, 18, 24))
    if leaf:
        for k in (0.0, 0.07):
            s.add(ball((0.38 + k, 0.03, 0.04), (0.07, 0.03, 0.02)), rgb(70, 150, 66))
    return s


def rainbow(k: float = 1.0) -> Soup:
    s = Soup()
    colours = ((220, 48, 60), (240, 132, 36), (246, 208, 48), (66, 166, 78), (52, 120, 214), (126, 76, 184))
    for i, c in enumerate(colours):
        r = 2.5 - 0.13 * i
        pts = [(-r * np.cos(a), r * np.sin(a) + 0.2, -2.4) for a in np.linspace(0.0, np.pi * max(0.05, k), 24)]
        for p, q in zip(pts, pts[1:]):
            s.add(capsule(p, q, 0.07, 0.07), rgb(*c))
    return s


class Film(dv.Film):
    def texts(self) -> None:
        texts_common(self, "ఆదికాండము 6-9", [
            ("hook", "", [("వాన లేదు...\nఅయినా ఓడ!", 112, WHITE), ("ఒక్కడే\nకట్టాడు!", 124, PINK), ("ఎందుకు?", 150, YELLOW)]),
            ("call", "దేవుని మాట", [("దేవుడు\nనోవహుతో", 112, WHITE), ("\"జలప్రళయం\nవస్తోంది\"", 108, PINK), ("\"ఓడ\nకట్టు\"", 130, YELLOW)]),
            ("build", "విశ్వాసం", [("అందరూ\nనవ్వారు!", 120, PINK), ("అయినా\nఆగలేదు", 124, WHITE), ("మాట\nనమ్మాడు!", 124, YELLOW)]),
            ("animals", "ఓడలోకి", [("జంతువులు\nపక్షులు", 112, WHITE), ("నోవహు\nకుటుంబం", 112, YELLOW), ("అందరూ\nలోపలికి!", 116, WHITE)]),
            ("rain", "జలప్రళయం", [("వాన\nమొదలైంది!", 116, WHITE), ("40 పగళ్ళు\n40 రాత్రులు", 104, PINK), ("భూమి అంతా\nనీళ్ళే!", 104, PINK)]),
            ("dove", "పావురం", [("నీళ్ళు\nతగ్గాయి", 120, WHITE), ("పావురం\nవెళ్ళింది", 116, WHITE), ("ఒలీవ ఆకు\nతెచ్చింది!", 108, YELLOW)]),
            ("bow", "వాగ్దానం", [("ఆకాశంలో\nఇంద్రధనుస్సు", 100, YELLOW), ("\"మళ్ళీ\nప్రళయం రాదు\"", 100, WHITE), ("దేవుని\nవాగ్దానం!", 120, YELLOW)]),
            ("moral", "మీ కోసం", [("ఎవరు\nనవ్వినా...", 116, WHITE), ("వాగ్దానం\nతప్పడు!", 120, YELLOW), ("ఆమేన్!", 150, YELLOW)])])

    def land(self, t, u, d, look, a=(0.0, 2.2, 8.0), b=(0.0, 1.9, 6.6), aim=1.15, sand=(214, 180, 120)):
        shot = self.stage(ease(u / d), look, a, b, aim)
        shot.add(self.ground(f"land{sand[0]}", sand, tuple(int(c * 0.88) for c in sand)))
        return shot

    def sea_shot(self, t, u, d, look, wild, a=(0.0, 2.2, 8.4), b=(0.0, 2.0, 7.2), aim=1.15):
        shot = self.stage(ease(u / d), look, a, b, aim)
        shot.add(cs.sea(t, wild))
        if wild > 0.5:
            shot.add(cs.rain(t))
        return shot

    def floating(self, t, wild) -> Soup:
        tilt = wild * 0.09 * float(np.sin(t * 2.2))
        return put(ark().moved(cast.about((0, 0.3, 0), rz(tilt))), (0.0, 0.1 + 0.07 * float(np.sin(t * 2.6)) * wild, 0.0))

    def shot_hook(self, t, u, d):
        shot = self.land(t, u, d, day(), a=(0.0, 2.2, 8.2), b=(0.0, 1.7, 6.4))
        shot.add(put(ark(roof=False, grown=0.8), (0.1, 0, -0.9)))
        shot.add(put(noah(t, "raise", "chest"), (-0.3, 0, 1.4), 0.25, 0.95))
        return shot

    def shot_call(self, t, u, d):
        shot = self.land(t, u, d, vf.COSMIC, aim=1.2)
        shot.add(put(noah(t, "chest", "down"), (0.0, 0, 0.8), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 2.35, -0.6), 0.9))
        shot.add(self.kept("stars", lambda: vc.stars(2, 300, -9.0, 9.0, -1.0, 12.0)))
        return shot

    def shot_build(self, t, u, d):
        shot = self.land(t, u, d, vf.GOLDEN, a=(0.0, 2.3, 8.6), b=(0.0, 2.0, 7.0))
        shot.add(put(ark(roof=u > d * 0.6), (-0.3, 0, -1.0)))
        shot.add(put(noah(t, "raise", "out"), (-0.85, 0, 1.0), 0.4, 0.9))
        for i, x in enumerate((0.55, 1.15)):
            shot.add(put(cs.friend(t, i, "out", "chest"), (x, 0, 0.9 - 0.3 * i), -0.55, 0.75))
        return shot

    def shot_animals(self, t, u, d):
        shot = self.land(t, u, d, day(), a=(0.0, 2.2, 8.4), b=(0.0, 1.9, 7.2))
        shot.add(put(ark(), (0.5, 0, -1.2)))
        for i, kind in enumerate((0, 1, 2, 3)):
            x = -1.75 + 0.8 * i + 0.9 * ease(u / d)
            shot.add(put(beast(t, kind), (x, 0, 0.9 - 0.18 * i), 0.0, 0.85))
            shot.add(put(beast(t + 1.0, kind), (x - 0.18, 0, 0.35 - 0.18 * i), 0.0, 0.72))
        shot.add(put(dove(t), (-0.4 + 0.8 * ease(u / d), 2.4, 0.2), 0.0, 1.0))
        return shot

    def shot_rain(self, t, u, d):
        wild = 1.2
        shot = self.sea_shot(t, u, d, vf.NIGHT, wild)
        shot.add(self.floating(t, 1.0))
        return shot

    def shot_dove(self, t, u, d):
        back = self.mark("dove", 2)
        shot = self.sea_shot(t, u, d, vf.GOLDEN, 0.1, a=(0.0, 2.2, 7.8), b=(0.0, 2.1, 6.4), aim=1.4)
        shot.add(put(ark(), (-0.5, 0.05, -0.9), 0.0, 0.85))
        if u < back - 0.2:
            k = ease(u / max(0.5, back))
            shot.add(put(dove(t), (-0.5 + 1.5 * k, 1.9 + 0.5 * k, 1.0), 0.0, 1.3))
        else:
            k = ease((u - back + 0.2) / 1.5)
            shot.add(put(dove(t, leaf=True), (1.1 - 0.9 * k, 2.4 - 0.5 * k, 1.4), 3.14 * 0.0, 1.5))
        return shot

    def shot_bow(self, t, u, d):
        shot = self.land(t, u, d, day(), a=(0.0, 2.3, 9.0), b=(0.0, 2.0, 7.8), aim=1.3, sand=(112, 162, 84))
        shot.add(rainbow(ease(u / 2.5)))
        shot.add(put(ark(), (1.0, 0, -1.6), 0.0, 0.7))
        shot.add(put(noah(t, "raise", "raise"), (-0.4, 0, 1.0), 0.15, 0.9))
        for i, kind in enumerate((3, 2)):
            shot.add(put(beast(t, kind), (0.45 + 0.7 * i, 0, 1.0 - 0.4 * i), 0.0, 0.7))
        return shot

    def shot_moral(self, t, u, d):
        shot = self.land(t, u, d, vf.GOLDEN, a=(0.0, 1.8, 6.4), b=(0.0, 1.6, 5.2))
        shot.add(put(sm.jesus(t, "out", "out"), (0.0, 0, 0.8), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 1.62, 0.5), 0.8))
        return shot

    def ending(self, t, u, d):
        shot = self.sea_shot(t, u, d, day(), 0.1)
        shot.add(rainbow())
        shot.add(put(ark(), (0.0, 0.1, -0.4), 0.0, 0.95))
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
    parts = [p(0.0, cut("rain"), bright, pad=1.1, bright=(0.35, 0.65), arp=0.45, bass=0.4),
             p(cut("rain"), cut("dove"), dark, pad=1.1, bright=(0.15, 0.45), arp=0.35, step=2),
             p(cut("dove"), cut("moral"), bright, pad=1.1, bright=(0.5, 0.85), arp=0.55, bass=0.5),
             p(cut("moral"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("swell", cut("dove"), 1.2), ("crash", cut("dove"), 0.35)]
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
