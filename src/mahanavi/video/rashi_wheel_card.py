"""Shadashtaka Short seen as a solar system (owner 2026-12-19 19:57 IST: "on this golden theme can we show shadashtaka from the point of view of the solar system").

The twelve rashis stand round the zodiac belt, the Sun turns in the middle and the eight other grahas of the Navagraha circle on eight orbits, the rashi belt being the ninth ring. One rashi after another is lit: a red line runs
to the rashi 6th from it (arguments) and a blue line to the rashi 8th from it (misunderstandings), and a big caption says it in words. SAMPLE for the owner's
review; nothing here posts. Mahanavi music only, gold theme, no stars, nothing near the Shorts buttons.

    python -m mahanavi.video.rashi_wheel_card --out out/wheel.mp4 --thumb out/wheel.jpg
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.content.rashi_weekly import RASHIS
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import planet_bg as pb
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_short as base
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_year_short import CH, CW

THEME = "gold"
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"
CX, CY = 540.0, 752.0                    # centre of the wheel (card units, 1080 x 1920)
R_IN, R_NODE = 292.0, 264.0              # the inner edge of every rashi name stands on R_IN, the lines end on R_NODE (between the orbits and the names)
# Owner 2026-12-19 20:04 IST: "add 9 planets, 9 rings will convey best". The Sun stands in the middle, the eight other grahas of the Navagraha circle on eight orbits round it,
# and the rashi belt is the ninth ring (nine rings, nine grahas). Rahu and Ketu always walk backwards and always face each other.
GRAHAS = (                                # (Telugu name, turns per video (negative = backwards), colour, dot radius, phase)
    ("చంద్రుడు", 8, (250, 250, 238), 7, 0.4), ("బుధుడు", 6, (58, 150, 72), 7, 2.1), ("శుక్రుడు", 5, (255, 226, 236), 9, 4.0), ("కుజుడు", 4, (206, 58, 38), 9, 1.0),
    ("గురుడు", 3, (248, 214, 90), 11, 3.2), ("శని", 2, (74, 84, 140), 10, 5.4), ("రాహువు", -1, (84, 72, 84), 9, 0.9), ("కేతువు", -1, (132, 96, 70), 9, 0.9 + math.pi),
)
RINGS = tuple(94.0 + 22.0 * k for k in range(len(GRAHAS)))        # the eight orbits, inner to outer (the ninth ring is the rashi belt at R_NODE)
T0, STEP, SECONDS = 0.5, 1.4, 18.0       # first rashi lit at T0, each rashi stays STEP seconds, the last one stays to the end
INK = (40, 18, 0)
RED, BLUE, CREAM = (172, 26, 26), (24, 74, 164), (255, 240, 196)
THUMB_T = T0 + STEP * 0.62                # the cover shows Mesha with both lines drawn


def node(i: int, r: float) -> tuple[float, float]:
    """rashi i on the belt: Mesha at the top, the signs follow each other anticlockwise (the way the planets travel when seen from above)"""
    a = math.radians(-90.0 - 30.0 * i)
    return CX + r * math.cos(a), CY + r * math.sin(a)


def label_box(i: int, w: float, h: float) -> tuple[float, float]:
    """centre of a box w x h for rashi i: its edge nearest the middle of the wheel touches the circle of radius R_IN, so the names never run into the orbits"""
    a = math.radians(-90.0 - 30.0 * i)
    ax, ay = CX + R_IN * math.cos(a), CY + R_IN * math.sin(a)
    return ax + math.cos(a) * (w / 2 + 6), ay + math.sin(a) * (h / 2 + 6)


def six_eight(i: int) -> tuple[int, int]:
    return (i + 5) % 12, (i + 7) % 12


def tho(name: str) -> str:
    """name + "తో": every rashi name ends in a vowel sign or an anusvara, so the ending joins directly"""
    return name + "తో"


def name(i: int) -> str:
    return RASHIS[i][0]


def _premul_resize(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    return img.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")


def static_layer() -> Image.Image:
    """title, legend, the twelve rashi names, the subscribe lines and the note, in card units"""
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    for k, line in enumerate(("ఏ రాశి వారు ఏ రాశి వారితో", "జాగ్రత్తగా ఉండాలి?")):
        size = 68
        while size > 40 and d.textlength(line, font=tf(size, "Black")) > CW - 70:
            size -= 1
        d.text(((CW - d.textlength(line, font=tf(size, "Black"))) / 2, 58 + k * 88), line, font=tf(size, "Black"), fill=INK)
    f = tf(38, "Black")
    items = (("6వ రాశి: వాదనలు", RED), ("8వ రాశి: అపార్థాలు", BLUE))
    widths = [d.textlength(t, font=f) + 46 for t, _ in items]
    x = (CW - sum(widths) - 40) / 2                      # the colour dots are drawn, the Telugu font has no dot glyph
    for (t, col), w in zip(items, widths):
        d.ellipse([x, 262, x + 28, 290], fill=col)
        d.text((x + 44, 250), t, font=f, fill=INK)
        x += w + 40
    for i in range(12):
        fl = tf(42, "Black")
        w = d.textlength(name(i), font=fl)
        x, y = label_box(i, w, 44)
        d.text((x - w / 2, y - 29), name(i), font=fl, fill=INK)
    key_rows = (((("సూర్యుడు", (255, 150, 40)), ("చంద్రుడు", GRAHAS[0][2]), ("బుధుడు", GRAHAS[1][2]), ("శుక్రుడు", GRAHAS[2][2]), ("కుజుడు", GRAHAS[3][2]))),
                ((("గురుడు", GRAHAS[4][2]), ("శని", GRAHAS[5][2]), ("రాహువు", GRAHAS[6][2]), ("కేతువు", GRAHAS[7][2]))))
    fk = tf(30, "Black")
    for r, row in enumerate(key_rows):                                    # which dot is which graha, inner orbit first (the dots are drawn: the Telugu font has no dot glyph)
        widths = [d.textlength(t, font=fk) + 44 for t, _ in row]
        x = (CW - sum(widths) - 22 * (len(row) - 1)) / 2
        for (t, col), w in zip(row, widths):
            y = 306 + r * 42
            d.ellipse([x - 2, y + 5, x + 26, y + 33], fill=INK + (255,))
            d.ellipse([x + 1, y + 8, x + 23, y + 30], fill=col + (255,))
            d.text((x + 36, y), t, font=fk, fill=INK)
            x += w + 22
    l1, l2 = lines_for("rashi_business")
    size = 52
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1450 + k * int(size * 1.5)), ln, font=fr, fill=INK)
    fd = tf(26, "Medium")
    d.text(((CW - d.textlength(DISCLAIMER, font=fd)) / 2, 1612), DISCLAIMER, font=fd, fill=one.THEMES[THEME]["note"])
    return img


def pill(i: int, fill: tuple, ink: tuple) -> tuple[Image.Image, tuple[int, int]]:
    """a coloured badge behind one rashi name, in card units, and where it goes"""
    fl = tf(42, "Black")
    probe = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    w = int(probe.textlength(name(i), font=fl)) + 44
    img = Image.new("RGBA", (w, 76), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, 75], radius=38, fill=fill + (255,), outline=(255, 250, 230, 255), width=3)
    d.text((22, 11), name(i), font=fl, fill=ink)
    tw = probe.textlength(name(i), font=fl)
    x, y = label_box(i, tw, 44)
    return img, (int(x - w / 2), int(y - 38))


def caption(i: int) -> Image.Image:
    """the big words under the wheel for rashi i (card units, full width)"""
    s, e = six_eight(i)
    img = Image.new("RGBA", (CW, 290), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for k, (txt, col, size) in enumerate(((f"{name(i)} రాశి వారికి", INK, 64), (f"{tho(name(s))} వాదనలు", RED, 60), (f"{tho(name(e))} అపార్థాలు", BLUE, 60))):
        fnt = base._fit(d, txt, size, "Black", CW - 140)               # noqa: SLF001
        d.text(((CW - d.textlength(txt, font=fnt)) / 2, 4 + k * 92), txt, font=fnt, fill=col)
    return img


def _ease(u: float) -> float:
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class WheelScene:
    """the wheel; same constructor as the other card scenes so the render and thumbnail helpers of the card engine can drive it"""
    sfx: list = []

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.theme = THEME
        self.th = one.THEMES[THEME]
        self.seconds = SECONDS
        sc = A.SC
        self.sc = sc
        size = (A.W, A.H)
        bg = one.background(THEME).resize(size, Image.LANCZOS).convert("RGBA")
        txt = _premul_resize(static_layer(), size)
        out = bg.copy()
        out.alpha_composite(txt)
        base_arr = np.asarray(out.convert("RGB")).copy()
        for r in RINGS:                                                 # the eight orbits, drawn once
            cv2.circle(base_arr, (round(CX * sc), round(CY * sc)), round(r * sc), (60, 36, 6), max(1, round(1.8 * sc)), cv2.LINE_AA)
        cv2.circle(base_arr, (round(CX * sc), round(CY * sc)), round(R_NODE * sc), (40, 18, 0), max(2, round(3.4 * sc)), cv2.LINE_AA)     # the ninth ring: the rashi belt
        for i in range(12):
            nx, ny = node(i, R_NODE)
            cv2.circle(base_arr, (round(nx * sc), round(ny * sc)), max(3, round(7 * sc)), (40, 18, 0), -1, cv2.LINE_AA)
        self.static = base_arr
        self.sun = pb.Planet("sun", scale=sc, frame_wh=size, duration=self.seconds, cx=CX, cy=CY, radius=58.0, brightness=0.95, opacity=1.0, moons=False)
        self.pills = {}
        for kind, fill, ink in (("src", INK, CREAM), ("six", RED, (255, 255, 255)), ("eight", BLUE, (255, 255, 255))):
            for i in range(12):
                img, (x, y) = pill(i, fill, ink)
                p = np.asarray(_premul_resize(img, (max(1, round(img.width * sc)), max(1, round(img.height * sc)))))
                self.pills[(kind, i)] = (p, round(x * sc), round(y * sc))
        self.caps = []
        for i in range(12):
            c = caption(i)
            self.caps.append(np.asarray(_premul_resize(c, (round(c.width * sc), round(c.height * sc)))))
        self.cap_y = round(1142 * sc)

    @staticmethod
    def _blit(arr: np.ndarray, patch: np.ndarray, x: int, y: int, k: float = 1.0) -> None:
        h, w = patch.shape[:2]
        x0, y0, x1, y1 = max(0, x), max(0, y), min(arr.shape[1], x + w), min(arr.shape[0], y + h)
        if x1 <= x0 or y1 <= y0 or k <= 0:
            return
        p = patch[y0 - y:y1 - y, x0 - x:x1 - x]
        a = (p[..., 3:4].astype(np.float32) / 255.0) * k
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi * (1 - a) + p[..., :3].astype(np.float32) * a, 0, 255).astype(np.uint8)

    def step_at(self, t: float) -> tuple[int, float]:
        """(index of the lit rashi, seconds since it was lit); -1 before the first"""
        if t < T0:
            return -1, 0.0
        i = min(11, int((t - T0) // STEP))
        return i, t - (T0 + i * STEP)

    def frame_arr(self, t: float) -> np.ndarray:
        sc = self.sc
        arr = self.static.copy()
        i, u = self.step_at(t)
        P = lambda x, y: (round(x * sc), round(y * sc))                 # noqa: E731
        if i >= 0:
            s, e = six_eight(i)
            g = _ease(u / 0.30)
            a = node(i, R_NODE)
            thick = max(2, round(8 * sc))
            for dst, col in ((s, RED), (e, BLUE)):
                b = node(dst, R_NODE)
                cv2.line(arr, P(*a), P(a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g), col, thick, cv2.LINE_AA)
            for kind, idx, k in (("src", i, _ease(u / 0.15)), ("six", s, _ease((u - 0.2) / 0.15)), ("eight", e, _ease((u - 0.2) / 0.15))):
                p, x, y = self.pills[(kind, idx)]
                self._blit(arr, p, x, y, k)
        layer = self.sun.render(t)                                      # the Sun, over the lines
        x0, y0, x1, y1 = self.sun.box
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi * (1.0 - layer[..., 3:4]) + layer[..., :3] * 255.0, 0, 255).astype(np.uint8)
        w = 2 * math.pi / self.seconds
        for (_gn, turns, col, rad, ph), ring in zip(GRAHAS, RINGS):       # the eight grahas, a whole number of turns in the video
            ang = turns * w * t + ph
            px, py = CX + ring * math.cos(ang), CY + ring * math.sin(ang)
            c = P(px, py)
            cv2.circle(arr, c, max(2, round((rad + 2.4) * sc)), (40, 18, 0), -1, cv2.LINE_AA)
            cv2.circle(arr, c, max(2, round(rad * sc)), col, -1, cv2.LINE_AA)
            if _gn == "శని":                                            # Saturn wears its ring
                cv2.ellipse(arr, c, (round(15 * sc), round(5 * sc)), -18, 0, 360, (40, 18, 0), max(1, round(2.4 * sc)), cv2.LINE_AA)
        if i >= 0:
            self._blit(arr, self.caps[i], 0, self.cap_y, _ease(u / 0.18))
        return arr

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))


def render(out: Path, **kw) -> Path:
    return A.render(0, out, cls=WheelScene, theme=THEME, **kw)


def thumbnail(out: Path, width: int = 1080) -> Path:
    with A._at_width(width):                                            # noqa: SLF001
        img = WheelScene().frame(THUMB_T).convert("RGB")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=93, subsampling=0, optimize=True)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.thumb:
        print(thumbnail(a.thumb))
    if a.out:
        print(render(a.out))


if __name__ == "__main__":
    main()
