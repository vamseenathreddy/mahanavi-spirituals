"""Which deity was born under which nakshatra (owner, 2026-12-29). Draws on freetime_film. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.nakshatra_gods_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image

from channels.stories import freetime_film as ff
from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

lf.STORY = json.loads((Path(__file__).parent / "nakshatra_gods.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = lf.STORY["traits"]


class Film(ff.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.header = mf.words("మీ నక్షత్రం ఏ దేవుడిది?", 58, mf.GOLD, 860)
        self.stars = [mf.words(n, 100, mf.CREAM, 330) for n, _, _ in lf.TRAITS]
        self.gods = [mf.words(g, 112, mf.GOLD, 880) for _, g, _ in lf.TRAITS]
        self.lines = [mf.words(x, 58, lf.ROSE, 840) for _, _, x in lf.TRAITS]
        self.star = lf.glyph("★", 92, (255, 222, 120))
        self.spark = lf.glyph("✦", 40, (255, 232, 170))

    def ring(self, f, t, cy, r, out, lit=-1):
        """the twenty seven nakshatras as a turning ring of stars"""
        for k in range(27):
            a = -math.pi / 2 + k * math.tau / 27 + t * 0.10
            f.put(self.spark, 540 + r * math.cos(a), cy + r * math.sin(a), 1.3 if k % 3 == 0 else 0.8,
                  out * (0.95 if k % 3 == 0 else 0.55))

    def rashi(self, f, i, key, t, begin, end, out):
        _, god_at, line_at = self.c[key]
        f.put(self.header, 540, 346, 1.0, out)
        s, o = mf.pop(t, begin + 0.02)
        self.ring(f, t, 680, 255, o * out)
        f.put(self.disc_big, 540, 680, 0.78 * s, o * out)
        f.put(self.stars[i], 540, 680, s, o * out)
        s, o = mf.pop(t, god_at - 0.1, 0.55)
        f.put(self.star, lf.CX, 1010, s, o * out)
        f.put(self.gods[i], lf.CX, 1112, s, o * out)
        s, o = mf.pop(t, line_at - 0.1)
        f.put(self.lines[i], lf.CX, 1222, s, o * out)
        for k in range(12):
            f.put(self.lit if k <= i else self.unlit, 540 + (k - 5.5) * 52, 1484, 1.0, out)

    def hook(self, f, t, key, begin, end, out):
        self.ring(f, t * 3, 880, 290, out)
        f.put(self.disc_big, 540, 880, 0.85 + 0.02 * math.sin(t * 4), out)
        f.put(self.stars[int(t * 2.5) % 12], 540, 880, 1.1, out)
        f.put(mf.words("మీ నక్షత్రంలో", 124, mf.CREAM, 900), 540, 390, 1.0, out)
        f.put(mf.words("పుట్టిన దేవుడు ఎవరు?", 104, mf.GOLD, 900), 540, 520, 1.0, out)

    def finish(self, f, t, begin):
        self.ring(f, t, 720, 290, 1.0)
        f.put(self.disc_big, 540, 720, 0.85, 1.0)
        f.put(mf.words("27", 190, mf.GOLD, 300), 540, 690)
        f.put(mf.words("నక్షత్రాలు", 70, mf.CREAM, 330), 540, 830)
        f.put(mf.words("మీ నక్షత్రం ఏది?", 108, mf.CREAM, 860), lf.CX, 380, 1.0, mf.ease((t - begin) / 0.4))

    def end_yt(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.finish(f, t, begin)
        s, o = mf.pop(t, b)
        f.put(self.cmt, lf.CX, 1100, s, o)
        s, o = mf.pop(t, c)
        f.put(self.button, lf.CX, 1210, s, o)
        f.put(self.press, lf.CX + 48, 1212, s, o)

    def end_meta(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.finish(f, t, begin)
        s, o = mf.pop(t, c)
        f.put(self.fplate, lf.CX, 1190, s, o)
        f.put(self.follow, lf.CX, 1190, s, o)


ff.Film = Film


def cover(d: Path) -> None:
    film = Film({"total": 20.0, "keys": ["hook"], "starts": [0.0], "hook": [0, 1, 2]})
    f = mf.Frame(lf.cv2.addWeighted(film.night, 0.7, film.dawn, 0.3, 0))
    f.put(mf.words("మీ నక్షత్రంలో", 140, mf.CREAM, 900), 540, 500)
    f.put(mf.words("పుట్టిన దేవుడు", 140, mf.GOLD, 900), 540, 680)
    film.ring(f, 0.0, 1040, 230, 1.0)
    f.put(film.disc_big, 540, 1040, 0.62)
    f.put(mf.words("?", 230, mf.CREAM, 300), 540, 1040)
    f.put(mf.words("ఎవరు?", 180, lf.WHITE, 900), 540, 1390)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def stills(d: Path) -> None:
    film, _ = ff.load(d, "yt")
    shots = []
    for k in ("hook", "r0", "r3", "r4", "r7", "r8", "r11", "end_yt"):
        n = film.keys.index(k)
        f = film.draw(film.edges[n] + 0.85 * (film.edges[n + 1] - film.edges[n]))
        for line in mf.unsafe(f.boxes):
            print(k, line)
        shots.append(Image.fromarray(f.img).resize((360, 640), Image.LANCZOS))
    sheet = Image.new("RGB", (1440, 1280))
    for k, s in enumerate(shots):
        sheet.paste(s, (360 * (k % 4), 640 * (k // 4)))
    sheet.save(d / "sheet.jpg", quality=90)


ff.cover = cover

if __name__ == "__main__":
    import sys

    at = Path(sys.argv[sys.argv.index("--dir") + 1])
    if "timing" in sys.argv:
        ff.timing(at)
    elif "stills" in sys.argv:
        stills(at)
    else:
        ff.main()
