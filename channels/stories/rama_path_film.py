"""Sri Rama's journey on an animated map (owner, 2026-12-29). Coastline only (Natural Earth, public domain), so no
political borders are drawn. Draws on freetime_film. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.rama_path_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from channels.stories import freetime_film as ff
from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

HERE = Path(__file__).parent
lf.STORY = json.loads((HERE / "rama_path.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = [["", "", ""]] * 12
PLACES = json.loads((HERE / "rama_path.json").read_text(encoding="utf-8"))["traits"]
S, LON0, LAT0, K = 120.0, 55.0, 44.0, math.cos(math.radians(18))


def at(lon, lat):
    return np.array([(lon - LON0) * K * S, (LAT0 - lat) * S])


def chart() -> np.ndarray:
    """the whole sea and land, drawn once"""
    w, h = int(52 * K * S), int(48 * S)
    img = np.zeros((h, w, 3), np.uint8)
    img[:] = (14, 34, 78)
    for y in range(40, h, 90):
        for x in range((y // 90 % 2) * 80, w, 170):
            cv2.ellipse(img, (x, y), (32, 12), 0, 200, 340, (40, 70, 126), 3, cv2.LINE_AA)
    rings = [np.array([at(*p) for p in r], np.int32) for r in json.loads((HERE / "asia_coast.json").read_text())]
    for dx, colour in ((34, (6, 18, 50)), (16, (90, 52, 30))):
        cv2.fillPoly(img, [r + (dx // 2, dx) for r in rings], colour, cv2.LINE_AA)
    cv2.fillPoly(img, rings, (226, 184, 112), cv2.LINE_AA)
    cv2.polylines(img, rings, True, (255, 226, 150), 7, cv2.LINE_AA)
    rng = np.random.default_rng(4)
    land = np.all(img == (226, 184, 112), axis=2)
    for x, y in zip(rng.integers(0, w, 9000), rng.integers(0, h, 9000)):
        if land[y, x]:
            cv2.circle(img, (int(x), int(y)), int(rng.integers(3, 8)), (212, 168, 98), -1, cv2.LINE_AA)
    return img


class Film(ff.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.chart = chart()
        self.header = mf.words("రాముడు నడిచిన దారి", 68, mf.GOLD, 860)
        self.card = mf.panel(880, 224, (0.20, 0.03, 0.08, 0.94), 40, 4)
        self.names = [mf.words(p[0], 96, mf.GOLD, 820) for p in PLACES]
        self.tags = [mf.words(p[1], 50, mf.CREAM, 800) for p in PLACES]
        self.nums = [mf.words(str(i + 1), 46, mf.CREAM, 90) for i in range(len(PLACES))]
        self.pins = [at(p[2], p[3]) for p in PLACES]
        self.wide = (at(79.0, 18.0), 0.40)
        self.h1 = mf.words("రాముడు మీ ఊరికి", 108, mf.CREAM, 880)
        self.h2 = mf.words("ఎంత దగ్గరగా నడిచాడు?", 98, mf.GOLD, 900)

    def view(self, n):
        """(centre on the chart, zoom) a scene rests on"""
        key = self.keys[n]
        if not key.startswith("r"):
            return self.wide
        return self.pins[int(key[1:])], 0.66

    def draw(self, t):
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        go = mf.clamp((t - begin) / 1.3)
        go = go * go * (3 - 2 * go)
        (c0, z0), (c1, z1) = self.view(max(n - 1, 0)), self.view(n)
        c, z = c0 + (c1 - c0) * go, z0 + (z1 - z0) * go
        z *= 1 + 0.05 * (t - begin) / max(end - begin, 0.1)
        m = np.float32([[z, 0, 540 - c[0] * z], [0, z, 930 - c[1] * z]])
        f = mf.Frame(cv2.warpAffine(self.chart, m, (lf.W, lf.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
        screen = [(p * z + m[:, 2]) for p in self.pins]
        if key.startswith("r"):
            now, part = int(key[1:]), go
        else:
            now, part = (len(PLACES) - 1, 1.0) if key.startswith("end_") else (0, 0.0)
        for i in range(1, now + 1):
            a, b = screen[i - 1], screen[i]
            share = part if i == now and key.startswith("r") else 1.0
            steps = max(2, int(np.linalg.norm(b - a) / 30))
            for k in range(int(steps * share) + 1):
                p = a + (b - a) * k / steps
                cv2.circle(f.img, (int(p[0]), int(p[1])), 11, (90, 10, 20), -1, cv2.LINE_AA)
                cv2.circle(f.img, (int(p[0]), int(p[1])), 7, (255, 120, 30), -1, cv2.LINE_AA)
        shown = now if key.startswith("r") else (now if key.startswith("end_") else -1)
        for i in range(shown + 1):
            x, y = int(screen[i][0]), int(screen[i][1])
            current = key.startswith("r") and i == now
            if current:
                pulse = (t * 1.2) % 1.0
                cv2.circle(f.img, (x, y), int(30 + 90 * pulse), (255, 240, 190), max(1, int(8 * (1 - pulse))), cv2.LINE_AA)
            r = 44 if current else 28
            cv2.circle(f.img, (x, y), r + 6, (255, 214, 90), -1, cv2.LINE_AA)
            cv2.circle(f.img, (x, y), r, (130, 12, 28), -1, cv2.LINE_AA)
            f.put(self.nums[i], x, y, 1.0 if current else 0.65)
        out = 1.0 if n == len(self.keys) - 1 else mf.clamp((end - t) / 0.18)
        if key.startswith("r"):
            f.put(self.header, 540, 342, 1.0, 1.0)
            s, o = mf.pop(t, begin + 0.25)
            f.put(self.card, lf.CX, 540, s, o * out)
            f.put(self.names[now], lf.CX, 500, s, o * out)
            f.put(self.tags[now], lf.CX, 603, s, o * out)
        elif key == "hook":
            f.put(self.card, 540, 440, 1.12, out)
            f.put(self.h1, 540, 390, 1.0, out)
            f.put(self.h2, 540, 500, 1.0, out)
        else:
            f.put(self.header, 540, 342, 1.0, 1.0)
            _, b = self.c[key]
            s, o = mf.pop(t, b)
            if key == "end_yt":
                f.put(self.button, lf.CX, 1210, s, o)
                f.put(self.press, lf.CX + 48, 1212, s, o)
            else:
                f.put(self.fplate, lf.CX, 1190, s, o)
                f.put(self.follow, lf.CX, 1190, s, o)
        if not (key.startswith("end_") and t >= self.c[key][1] - 0.1):
            self.subtitle(f, key, t, out)
        return f


ff.Film = Film


def cover(d: Path) -> None:
    film = Film({"total": 20.0, "keys": ["hook"], "starts": [0.0], "hook": [0, 1]})
    m = np.float32([[0.40, 0, 540 - film.wide[0][0] * 0.40], [0, 0.40, 1000 - film.wide[0][1] * 0.40]])
    f = mf.Frame(cv2.warpAffine(film.chart, m, (lf.W, lf.H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))
    screen = [(p * 0.40 + m[:, 2]).astype(int) for p in film.pins]
    for a, b in zip(screen, screen[1:]):
        cv2.line(f.img, tuple(a), tuple(b), (130, 12, 28), 10, cv2.LINE_AA)
    for p in screen:
        cv2.circle(f.img, tuple(p), 18, (130, 12, 28), -1, cv2.LINE_AA)
    f.put(mf.words("రాముడు నడిచిన", 140, mf.CREAM, 940), 540, 440)
    f.put(mf.words("దారి", 210, mf.GOLD, 900), 540, 630)
    f.put(film.card, 540, 1390, 1.1)
    f.put(mf.words("మీ ఊరికి ఎంత దగ్గర?", 100, lf.WHITE, 900), 540, 1390)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def stills(d: Path) -> None:
    film, _ = ff.load(d, "yt")
    shots = []
    for k in ("hook", "r0", "r3", "r4", "r5", "r7", "r8", "end_yt"):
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

    where = Path(sys.argv[sys.argv.index("--dir") + 1])
    if "timing" in sys.argv:
        ff.timing(where)
    elif "stills" in sys.argv:
        stills(where)
    else:
        ff.main()
