"""The lost sheep (Luke 15:3-7) as a toon cartoon for the Jesus channel (daily Bible story, 2 Jan 2027).
Nothing here posts anything.

  python3 -m channels.stories.toon.lost_sheep_film --dir out/lost_sheep --end meta --out out/lost_sheep/meta.mp4
"""
from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, homes, trance
from channels.stories.toon import david_film as dv
from channels.stories.toon import samaritan_film as sm
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, capsule, rgb
from channels.stories.toon.film import ease, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = dv.WHITE, dv.YELLOW, dv.PINK
jesus = sm.jesus


def shepherd(t, left="hold", right="down", staff=True, **kw):
    s = dv.man(t, left, right, tunic=(120, 110, 160), belt=(140, 90, 50), beard=dv.HAIR, cloak=(150, 100, 60), **kw)
    if staff:
        wood = rgb(120, 82, 46)
        s.add(capsule((-0.36, 0.02, 0.28), (-0.34, 1.55, 0.28), 0.028, 0.028), wood)
        s.add(capsule((-0.34, 1.55, 0.28), (-0.18, 1.64, 0.28), 0.028, 0.026), wood)
        s.add(capsule((-0.18, 1.64, 0.28), (-0.10, 1.52, 0.28), 0.026, 0.022), wood)
    return s


def lamb(t, seed, x, z, size=1.0, yaw=0.0) -> Soup:
    return put(dv.sheep(t, seed), (x, 0.0, z), yaw, size)


def flock(t, many: int = 22) -> Soup:
    s = Soup()
    for i in range(many):
        x = -2.2 + (i * 1.37) % 4.4
        z = -0.4 - (i * 0.53) % 3.2
        s.extend(lamb(t, i, x, z, 0.9, 0.5 * ((i % 3) - 1) + (3.14 if i % 4 == 0 else 0.0)))
    return s


def bush(x, z, k=1.0) -> Soup:
    s = Soup()
    for i in range(9):
        a = i * 0.7
        s.add(capsule((x, 0.05, z), (x + 0.42 * k * np.cos(a), (0.25 + 0.3 * ((i % 3) / 2)) * k, z + 0.2 * k * np.sin(a)),
                      0.025, 0.008, sides=5), rgb(96, 76, 52))
    return s


class Film(dv.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        say("hook", 0.0, None, title("బైబిల్ కథ", 0), 0.0)
        chain("hook", [(0.0, "100\nగొర్రెలు!", 130, WHITE), (m("hook", 1) - 0.1, "ఒక్కటి\nతప్పిపోయింది!", 104, PINK),
                       (m("hook", 2) - 0.1, "వదిలేస్తాడా?", 118, YELLOW)])
        part("tale", "యేసు కథ", [("యేసు\nచెప్పాడు", 120, WHITE), ("ఒక\nకాపరి", 130, WHITE), ("వంద\nగొర్రెలు", 124, YELLOW)])
        part("gone", "సాయంత్రం", [("లెక్క\nచూశాడు", 120, WHITE), ("99\nమాత్రమే!", 130, PINK), ("ఒకటి\nలేదు!", 140, PINK)])
        part("search", "అన్వేషణ", [("99\nవిడిచి...", 124, WHITE), ("ఆ ఒక్కదాని\nకోసం", 108, YELLOW), ("బయలుదేరాడు!", 104, WHITE)])
        part("night", "చీకటి", [("కొండలు,\nముళ్ళు", 116, WHITE), ("చీకటి...", 130, WHITE), ("అయినా\nఆపలేదు!", 124, YELLOW)])
        part("found", "దొరికింది", [("దొరికింది!", 130, YELLOW), ("కోపం\nలేదు", 130, WHITE), ("భుజాలపై\nమోశాడు!", 112, YELLOW)])
        part("joy", "సంతోషం", [("అందరినీ\nపిలిచాడు", 116, WHITE), ("\"నా గొర్రె\nదొరికింది!\"", 100, YELLOW), ("\"నాతో\nసంతోషించండి\"", 100, YELLOW)])
        part("heaven", "పరలోకం", [("యేసు\nఅన్నాడు", 120, WHITE), ("ఒక్క పాపి\nమారితే", 108, WHITE), ("పరలోకంలో\nపండుగ!", 108, YELLOW)])
        part("pray", "మీ కోసం", [("దారి\nతప్పారా?", 124, WHITE), ("ప్రభువు\nవెతుకుతున్నాడు!", 96, YELLOW), ("ఆమేన్!", 150, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("లూకా 15"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nబైబిల్ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    def hills(self, shot, grass=(132, 168, 92), rim=(112, 140, 78)):
        shot.add(self.ground("meadow" + str(grass), grass, rim))
        shot.add(self.kept("far", lambda: homes.hills(-24.0, 8, (100, 132, 96))))

    def field(self, t, u, d, look, a=(0.0, 2.1, 7.8), b=(0.0, 1.8, 6.6), aim=1.1, **kw):
        shot = self.stage(ease(u / d), look, a, b, aim)
        self.hills(shot, **kw)
        return shot

    def carrying(self, t, x, z, size=1.0, yaw=0.0) -> Soup:
        s = shepherd(t, "raise", "raise", staff=False)
        s.extend(put(dv.sheep(t, 3), (-0.08, 1.24, -0.05), 0.0, 1.05))
        return put(s, (x, 0.0, z), yaw, size)

    def shot_hook(self, t, u, d):
        away = self.mark("hook", 1)
        if u < away - 0.2:
            shot = self.field(t, u, d, vf.GOLDEN)
            shot.add(flock(t))
            shot.add(put(shepherd(t), (-0.7, 0, 0.9), 0.3, 0.85))
            return shot
        shot = self.field(t, u, d, vf.NIGHT, a=(0.2, 1.4, 6.4), b=(0.2, 1.2, 5.4), aim=0.65, grass=(70, 92, 84), rim=(56, 74, 72))
        shot.add(lamb(t, 1, 0.2, 0.6, 1.4, -0.4))
        shot.add(bush(0.9, 0.5, 1.1))
        shot.add(bush(-0.5, -0.3))
        return shot

    def shot_tale(self, t, u, d):
        if u < self.mark("tale", 1) - 0.2:
            shot = self.field(t, u, d, vf.GOLDEN, a=(0.0, 1.9, 6.8), b=(0.0, 1.6, 5.6))
            shot.add(put(jesus(t, "out", "chest"), (0.0, 0, 0.8), 0.0, 1.0))
            shot.add(flock(t, 8))
            return shot
        shot = self.field(t, u, d, dv.DAY if hasattr(dv, "DAY") else DAY)
        shot.add(flock(t, 28))
        shot.add(put(shepherd(t), (-0.5, 0, 1.0), 0.25, 0.9))
        return shot

    def shot_gone(self, t, u, d):
        shot = self.field(t, u, d, vf.BLOOD, a=(0.0, 2.3, 8.0), b=(-0.2, 1.7, 6.0))
        shot.add(flock(t, 24))
        shot.add(put(shepherd(t, "hold", "out" if u < self.mark("gone", 2) else "chest"), (0.0, 0, 1.1), 0.5 * float(np.sin(u * 1.6)), 0.95))
        return shot

    def shot_search(self, t, u, d):
        shot = self.field(t, u, d, vf.NIGHT, grass=(86, 110, 88), rim=(68, 88, 76))
        shot.add(flock(t, 16))
        k = ease(u / d)
        shot.add(put(shepherd(t), (-0.4 + 2.0 * k, 0, 1.3 - 0.5 * k), -0.9, 0.9))
        return shot

    def shot_night(self, t, u, d):
        shot = self.field(t, u, d, vf.COSMIC, a=(0.0, 1.9, 7.2), b=(0.0, 1.5, 5.6), aim=0.95, grass=(66, 78, 92), rim=(52, 62, 78))
        for x, z, k in ((-1.5, 0.4, 1.3), (1.4, 0.2, 1.5), (-0.9, -1.4, 1.2), (0.8, -1.8, 1.4), (1.9, 1.1, 1.0)):
            shot.add(bush(x, z, k))
        k = ease(u / d)
        shot.add(put(shepherd(t), (-1.2 + 1.8 * k, 0, 0.7), 0.6 - 1.2 * k, 0.95))
        shot.add(self.kept("stars", lambda: vc.stars(2, 300, -9.0, 9.0, -1.0, 12.0)))
        return shot

    def shot_found(self, t, u, d):
        lift = self.mark("found", 2)
        shot = self.field(t, u, d, vf.GOLDEN, a=(0.0, 1.7, 6.0), b=(0.0, 1.6, 4.9), aim=0.95)
        if u < lift - 0.2:
            shot.add(put(shepherd(t, "out", "out", staff=False), (-0.6, 0, 0.6), 0.7, 0.95))
            shot.add(lamb(t, 1, 0.45, 0.9, 1.4, 3.14))
            shot.add(bush(1.3, 0.4))
        else:
            shot.add(self.carrying(t, 0.0, 0.9, 1.1))
            shot.add(cast.petals((u - lift) * 0.9))
        return shot

    def shot_joy(self, t, u, d):
        shot = self.field(t, u, d, dv.DAY if hasattr(dv, "DAY") else DAY)
        shot.add(self.carrying(t, 0.0, 0.9, 0.95))
        for i, x in enumerate((-1.25, 1.25, -0.75, 0.8)):
            shot.add(put(sm.keeper(t + i, "raise", "out") if i % 2 else sm.samaritan(t + i, "raise", "raise"),
                         (x, 0, 0.5 - 0.45 * (i // 2)), -0.4 if x > 0 else 0.4, 0.8))
        return shot

    def shot_heaven(self, t, u, d):
        shot = self.field(t, u, d, vf.COSMIC, a=(0.0, 1.9, 6.8), b=(0.0, 2.1, 5.6), aim=1.2, grass=(104, 132, 100), rim=(86, 110, 88))
        shot.add(put(jesus(t, "raise", "chest"), (0.0, 0, 0.6), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 1.62, 0.3), 0.75))
        shot.add(self.kept("stars", lambda: vc.stars(2, 300, -9.0, 9.0, -1.0, 12.0)))
        shot.add(cast.petals(u * 0.7))
        return shot

    def shot_pray(self, t, u, d):
        shot = self.field(t, u, d, vf.GOLDEN, a=(0.0, 1.8, 6.4), b=(0.0, 1.6, 5.2), aim=1.05)
        s = jesus(t, "chest", "chest")
        s.extend(put(dv.sheep(t, 3), (-0.06, 0.72, 0.28), 0.0, 0.8))
        shot.add(put(s, (0.0, 0, 0.8), 0.0, 1.05))
        shot.add(vc.halo(t, (0.0, 1.62, 0.5), 0.8))
        return shot

    def ending(self, t, u, d):
        shot = self.field(t, u, d, dv.DAY if hasattr(dv, "DAY") else DAY)
        shot.add(flock(t, 18))
        shot.add(self.carrying(t, 0.0, 1.0, 0.9))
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
    parts = [p(0.0, cut("gone"), bright, pad=1.1, bright=(0.35, 0.65), arp=0.45, bass=0.4),
             p(cut("gone"), cut("found"), dark, pad=1.1, bright=(0.15, 0.45), arp=0.35, step=2),
             p(cut("found"), cut("heaven"), bright, pad=1.1, bright=(0.5, 0.85), arp=0.55, bass=0.5),
             p(cut("heaven"), n / rate, bright, pad=1.3, bright=(0.3, 0.55), arp=0.25, step=2)]
    hits = [("impact", 0.02, 0.6), ("swell", cut("found"), 1.2), ("crash", cut("found"), 0.35)]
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
