"""Daniel in the lions' den (Daniel 6) as a toon cartoon for the Jesus channel (owner, 2026-12-28: a Bible story Short
every day). Built on the David film. Nothing here posts anything.

  python3 -m channels.stories.toon.daniel_film --dir out/daniel --end meta --out out/daniel/meta.mp4
"""
from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, trance
from channels.stories.toon import david_film as dv
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, rgb
from channels.stories.toon.film import ease, mix, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = dv.WHITE, dv.YELLOW, dv.PINK
STONE = rgb(120, 108, 112)


def daniel(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(60, 110, 160), belt=(214, 160, 40), hair=dv.GREY, beard=dv.GREY, **kw)


def king(t, left="down", right="down", **kw):
    return dv.man(t, left, right, tunic=(70, 60, 150), belt=(214, 160, 40), beard=dv.HAIR, crown=0.85, cloak=(170, 30, 60), **kw)


def official(t, i, left="chest", right="hold"):
    return dv.man(t + i, left, right, tunic=((130, 80, 50), (70, 100, 70), (110, 50, 90))[i % 3], beard=dv.HAIR, angry=True)


def lion(t):
    return dv.beast(t, rgb(226, 160, 70), rgb(150, 84, 36))


class Film(dv.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        say("hook", 0.0, None, title("బైబిల్ కథ", 0), 0.0)
        chain("hook", [(0.0, "ఆకలితో ఉన్న\nసింహాల గుహ!", 100, WHITE), (m("hook", 1) - 0.1, "ఒక్క గాయం\nకూడా లేదు!", 108, WHITE),
                       (m("hook", 2) - 0.1, "ఎలా?", 160, YELLOW)])
        part("envy", "దానియేలు", [("రాజుకు\nనమ్మకస్థుడు", 108, WHITE), ("అది చూసి...", 112, WHITE), ("అసూయ!", 150, PINK)])
        part("law", "కుట్ర", [("రాజుకు తప్ప\nప్రార్థన వద్దు!", 100, WHITE), ("కఠిన\nశాసనం", 130, YELLOW)])
        part("kneel", "విశ్వాసం", [("భయపడలేదు!", 130, YELLOW), ("కిటికీలు\nతెరిచి...", 112, WHITE), ("మోకరించి\nప్రార్థన", 120, YELLOW)])
        part("den", "శిక్ష", [("రాజు\nబాధ", 130, WHITE), ("శాసనం\nమారదు", 120, WHITE), ("సింహాల\nగుహలోకి!", 130, PINK),
                              ("రాతితో\nమూత", 120, WHITE)])
        part("night", "ఆ రాత్రి", [("రాజుకు\nనిద్ర లేదు", 112, WHITE), ("తెల్లవారగానే\nపరుగు!", 108, WHITE),
                                    ("\"దానియేలూ!\"", 110, YELLOW)])
        part("answer", "అద్భుతం!", [("లోపలి నుంచి\nస్వరం!", 112, YELLOW), ("\"నా దేవుడు\nదూతను పంపాడు\"", 92, WHITE),
                                      ("సింహాల నోళ్ళు\nమూయించాడు!", 100, YELLOW)])
        part("moral", "మీ కోసం", [("మీకూ\nసమస్యలా?", 120, WHITE), ("ప్రార్థన\nమానకండి!", 120, YELLOW),
                                    ("దేవుడు\nమీతో ఉన్నాడు", 112, YELLOW)])
        part("pray", "ధైర్యం", [("భయపడకండి!\nమోకరించండి", 108, WHITE), ("ఆమేన్!", 150, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("దానియేలు 6"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    def palace_yard(self, shot):
        self.palace(shot)

    def cave(self) -> Soup:
        s = Soup()
        rng = np.random.default_rng(11)
        for x in np.linspace(-3.2, 3.2, 12):
            for y in (0.2, 0.9, 1.6, 2.3, 3.0):
                if abs(x) > 1.5 or y > 2.6:
                    r = float(rng.uniform(0.45, 0.65))
                    s.add(ball((float(x), y, float(rng.uniform(-1.9, -1.4))), (r, r * 0.8, 0.4), detail=(10, 8)), STONE)
        s.add(box((0, 1.6, -2.3), (8.0, 4.5, 0.1)), rgb(52, 40, 48))
        return s

    def pit(self, shot, t):
        shot.add(self.ground("den", (112, 88, 72), (84, 66, 60)), self.kept("cave", self.cave))

    def lions(self, shot, t, sleeping):
        for i, (x, z, yaw, k) in enumerate(((-0.95, 0.15, 0.45, 0.95), (0.95, 0.2, -0.45, 0.95), (-0.55, -0.7, 0.2, 0.8))):
            bob = 0.0 if sleeping else 0.03 * abs(np.sin(t * 5 + i))
            shot.add(put(lion(t + i), (x, bob - (0.18 if sleeping else 0.0), z), yaw, k))

    def shot_hook(self, t, u, d):
        shot = self.stage(ease(u / d), vf.NIGHT, (-0.3, 1.0, 7.4), (0.1, 1.5, 6.0), 1.2)
        self.pit(shot, t)
        self.lions(shot, t, False)
        shot.add(put(daniel(t, "fold", "fold"), (0.1, 0, 0.55), 0.0, 0.92), vc.halo(t, (0.1, 1.25, -0.2), 0.6))
        return shot

    def shot_envy(self, t, u, d):
        saw = self.mark("envy", 1)
        shot = self.stage(ease(u / d), DAY if u < saw - 0.2 else vf.BLOOD, (0.0, 1.8, 6.8), (0.0, 1.6, 6.0), 1.0)
        self.palace_yard(shot)
        shot.add(put(king(t, "out", "chest"), (-0.62, 0, 0.15), 0.45, 1.02))
        shot.add(put(daniel(t, "chest", "hold"), (0.55, 0, 0.35), -0.45, 0.95))
        if u >= saw - 0.2:
            for i, x in enumerate((0.95, -0.05, -1.05)):
                shot.add(put(official(t, i), (x, 0, -0.75), -x * 0.3, 0.9))
        return shot

    def shot_law(self, t, u, d):
        sign = self.mark("law", 1)
        shot = self.stage(ease(u / d), vf.BLOOD, (0.2, 1.7, 6.6), (-0.1, 1.5, 5.6), 1.0)
        self.palace_yard(shot)
        shot.add(put(king(t, "raise" if u >= sign - 0.2 else "out", "hold"), (-0.55, 0, 0.3), 0.4, 1.05))
        for i, x in enumerate((0.5, 1.05)):
            shot.add(put(official(t, i, "out", "chest"), (x, 0, 0.3 - 0.4 * i), -0.55, 0.92))
        return shot

    def shot_kneel(self, t, u, d):
        kneel = self.mark("kneel", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.6, 6.0), (0.0, 1.3, 4.8), 0.9)
        self.palace_yard(shot)
        down = -0.34 * ease((u - kneel + 0.2) / 0.5)
        shot.add(vc.halo(t, (0.0, 1.35, -0.7), 0.85))
        shot.add(put(daniel(t, "fold" if u >= kneel - 0.2 else "out", "fold" if u >= kneel - 0.2 else "out"), (0.0, down, 0.4), 0.0, 1.0))
        return shot

    def shot_den(self, t, u, d):
        cannot, thrown, seal = (self.mark("den", i) for i in (1, 2, 3))
        if u < thrown - 0.2:
            shot = self.stage(ease(u / d), vf.BLOOD, (0.0, 1.8, 6.4), (0.0, 1.5, 5.6), 1.0)
            self.palace_yard(shot)
            shot.add(put(king(t, "chest", "down", nod=0.3), (-0.55, 0, 0.3), 0.35, 1.05))
            shot.add(put(daniel(t, "fold", "fold"), (0.6, 0, 0.3), -0.35, 0.95))
            return shot
        shot = self.stage(ease((u - thrown) / max(0.5, d - thrown)), vf.NIGHT, (0.0, 2.0, 7.0), (0.0, 1.6, 6.4), 1.0)
        self.pit(shot, t)
        self.lions(shot, t, False)
        shot.add(put(daniel(t, "chest", "chest"), (0.0, 0, 0.55), 0.0, 0.9))
        if u >= seal - 0.2:
            k = ease((u - seal + 0.2) / 0.8)
            rock = Soup()
            rock.add(ball((0, 0, 0), (0.85, 0.8, 0.3)), rgb(150, 140, 140))
            shot.add(put(rock, (float(mix((3.0, 0, 0), (1.15, 0, 0), k)[0]), 0.75, 1.3), 0.0, 1.0))
        return shot

    def shot_night(self, t, u, d):
        dawn, call = self.mark("night", 1), self.mark("night", 2)
        shot = self.stage(ease(u / d), vf.NIGHT if u < dawn - 0.2 else vf.GOLDEN, (0.2, 1.7, 6.6), (-0.1, 1.5, 5.4), 1.0)
        if u < dawn - 0.2:
            self.palace_yard(shot)
            shot.add(put(king(t, "chest", "chest", nod=0.25), (0.2 * np.sin(t * 1.3), 0, 0.3), 0.3 * np.sin(t * 1.3), 1.1))
        else:
            self.valley(shot, tents=False)
            run = ease((u - dawn + 0.2) / max(0.6, call - dawn))
            step = 0.04 * abs(np.sin(t * 11)) * (run < 0.99)
            shot.add(put(king(t, "raise" if u >= call - 0.2 else "out", "out", open_mouth=0.5 if u >= call - 0.2 else 0.0),
                         (-0.75 + 0.75 * run, step, 0.3), 0.3, 1.05))
        return shot

    def shot_answer(self, t, u, d):
        god, shut = self.mark("answer", 1), self.mark("answer", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN if u >= god - 0.2 else vf.NIGHT, (0.3, 1.3, 6.8), (-0.1, 1.5, 5.8), 1.1)
        self.pit(shot, t)
        self.lions(shot, t, u >= shut - 0.2)
        shot.add(put(daniel(t, "fold" if u >= shut else "out", "raise", open_mouth=0.3 * abs(np.sin(t * 8))), (0.0, 0, 0.55), 0.0, 0.95))
        if u >= god - 0.2:
            shot.add(vc.halo(t * 3, (0.0, 1.6, -0.6), 0.95))
            shot.glows.append(((0.0, 2.2, -0.2), 1.0, 0.5))
        return shot

    def shot_moral(self, t, u, d):
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.6, 6.4), (0.0, 1.4, 5.4), 1.0)
        self.valley(shot, tents=False)
        shot.add(vc.halo(t, (0.0, 1.45, -0.7), 0.95))
        shot.add(put(daniel(t, "chest", "raise"), (0.0, 0, 0.4), 0.0, 0.98))
        shot.add(put(lion(t), (-0.95, -0.15, 0.2), 0.5, 0.75), put(lion(t + 1), (0.95, -0.15, 0.2), -0.5, 0.75))
        shot.add(cast.petals(u * 0.9))
        return shot

    def shot_pray(self, t, u, d):
        shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.5, 5.4), (0.0, 1.2, 4.4), 0.95)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-p", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 1.3, -0.8), 1.0))
        shot.add(put(daniel(t, "fold", "fold"), (0.0, 0.05, 0.3), 0.0, 1.0))
        return shot

    def ending(self, t, u, d):
        shot = self.stage(ease(u / d), DAY, (0.0, 1.8, 6.4), (0.0, 1.5, 5.4), 0.95)
        self.valley(shot, tents=False)
        shot.add(put(daniel(t, "down", "raise"), (0.0, 0, 0.0), 0.0, 0.98))
        shot.add(put(lion(t), (-0.85, -0.2, 0.5), 0.3, 0.7), put(lion(t + 1), (0.85, -0.2, 0.5), -0.3, 0.7))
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
    parts = [p(0.0, cut("envy"), dark, pad=1.0, bright=(0.3, 0.7), arp=0.4, bass=0.6, beat="build"),
             p(cut("envy"), cut("kneel"), dark, pad=1.1, bright=(0.15, 0.45), arp=0.35, step=2),
             p(cut("kneel"), cut("den"), bright, pad=1.1, bright=(0.3, 0.55), arp=0.3, step=2),
             p(cut("den"), cut("answer"), dark, pad=1.0, bright=(0.2, 0.6), arp=0.45, bass=0.6),
             p(cut("answer"), cut("moral"), bright, pad=0.9, bright=(0.55, 0.95), arp=0.8, bass=0.8, kick=0.6, hats=0.4),
             p(cut("moral"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("impact", cut("den") + film.mark("den", 2), 0.6), ("swell", cut("answer"), 1.2),
            ("crash", cut("answer"), 0.5)]
    tune = trance.render(n / rate, parts, hits)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-23.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= af.ducking(tune, voice, rate, under=10.0)[:, None]
    extra = np.zeros(n, np.float32)
    for name in ("hook", "den"):  # a heartbeat while the danger lasts
        beat, end = cut(name), cut(name) + film.span(name) - 0.4
        while beat < end:
            for at, pitch, level in ((beat, 100, 0.22), (beat + 0.25, 124, 0.16)):
                a, piece = int(at * rate), rk.thump(rate, pitch)
                if a < n:
                    extra[a: a + len(piece)] += piece[: n - a] * level
            beat += 0.85
    both = voice + extra
    track = tune + np.stack([both + 0.10 * af.room(voice, rate, 41), both + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


af.Film, af.soundtrack = Film, soundtrack

if __name__ == "__main__":
    raise SystemExit(af.main())
