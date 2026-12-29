"""Top five rashis of 2027 as a countdown (owner, 2026-12-29: "lucky zodiac signs"). Months are the three best of
each rashi in content/rashi_year scores. Draws on freetime_film. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.lucky_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image

from channels.stories import freetime_film as ff
from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

lf.STORY = json.loads((Path(__file__).parent / "rashi_lucky_2027.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = lf.STORY["traits"]
ORDER = (10, 6, 9, 11, 7)  # కుంభం, తుల, మకరం, మీనం, వృశ్చికం: fifth place first
PLACES = ("5వ స్థానం", "4వ స్థానం", "3వ స్థానం", "2వ స్థానం", "1వ స్థానం")


class Film(ff.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.sign = [self.signs[i] for i in ORDER]
        self.places = [mf.words(p, 84, lf.ROSE, 800) for p in PLACES]
        self.months = [mf.words(m, 66, mf.GOLD, 880) for _, m, _ in lf.TRAITS]
        self.lines = [mf.words(t, 60, mf.CREAM, 840) for _, _, t in lf.TRAITS]
        self.h1 = mf.words("2027 అదృష్టం", 132, mf.CREAM, 880)
        self.h2 = mf.words("టాప్ 5 రాశులు", 124, mf.GOLD, 900)
        self.laugh = mf.words("నంబర్ 1 ఊహించలేరు!", 100, lf.ROSE, 840)
        self.ask = mf.words("మీ రాశి ఏది?", 108, mf.CREAM, 860)

    def rashi(self, f, i, key, t, begin, end, out):
        _, months_at, line_at = self.c[key]
        f.put(self.places[i], 540, 352, 1.0, out)
        s, o = mf.pop(t, begin + 0.02)
        self.wheel(f, t, 625, 215, o * out, ORDER[i])
        f.put(self.disc, 540, 625, s * (1 + 0.02 * math.sin(t * 3)), o * out)
        f.put(self.sign[i], 540, 625, s * (1 + 0.03 * math.sin(t * 3)), o * out)
        f.put(self.names[i], 540, 920, s, o * out)
        s, o = mf.pop(t, months_at - 0.1, 0.55)
        f.put(self.months[i], lf.CX, 1070, s, o * out)
        s, o = mf.pop(t, line_at - 0.1)
        f.put(self.lines[i], lf.CX, 1180, s, o * out)


ff.Film = Film


def cover(d: Path) -> None:
    film = Film({"total": 20.0, "keys": ["hook"], "starts": [0.0], "hook": [0, 1, 2]})
    f = mf.Frame(lf.cv2.addWeighted(film.night, 0.45, film.dawn, 0.55, 0))
    f.put(mf.words("2027", 210, mf.GOLD, 900), 540, 500)
    f.put(mf.words("అదృష్ట రాశులు", 128, mf.CREAM, 900), 540, 690)
    film.wheel(f, 0.0, 1030, 215, 1.0)
    f.put(mf.words("టాప్ 5", 120, mf.GOLD, 420), 540, 1030)
    f.put(mf.words("మీ రాశి ఉందా?", 130, lf.WHITE, 900), 540, 1370)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def stills(d: Path) -> None:
    film, _ = ff.load(d, "yt")
    shots = []
    for k in ("hook", "r0", "r1", "r2", "r3", "r4", "end_yt"):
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
