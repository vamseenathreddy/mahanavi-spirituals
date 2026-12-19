"""Text-only rashi card Shorts (owner 2026-12-19 00:45 IST: "remove stars and just put text for each rasi"): a heading, three facts, twelve rows (the rashi and one
Telugu line, no stars), a short block of advice, the subscribe lines and the note, over a theme background with a slowly turning planet behind the text and
the usual twinkling sky. Nothing flies or assembles: the card is complete from the first frame, so the picture can be paused and read. Mahanavi music only,
13.75 s, 720 x 1280. The content comes from content/rashi_topics.py. SAMPLES for the owner's review; nothing here posts.

    python -m mahanavi.video.rashi_text_card --topic careful --out out/careful.mp4 --thumb out/careful.jpg
"""
from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.content import rashi_topics as RT
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import planet_bg as pb
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_short as base
from mahanavi.video.lakshmi_name_short import GOLD, WHITE
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_year_short import CH, CW

SOFT = (255, 235, 170)
SECONDS = 13.75
# the planet, in card units (1080 x 1920): top right, behind the heading and the first rows, the whole globe inside the frame
LOOK = dict(cx=860.0, cy=440.0, radius=208.0, brightness=0.55, opacity=0.92, moons=False)
LOOK_BY_KIND = {"saturn": dict(spin_deg_per_s=10.0), "sun": dict(brightness=0.72), "jupiter": dict(spin_deg_per_s=12.0)}
NAME_W = 235                                                # width of the rashi column of a row (the Telugu line starts at the topic's text_x)


RH = 58                    # row pitch (the business card uses 52): the rows are bigger, and the advice block moves down to make room
NAME_FONT, TEXT_FONT = 42, 34
BIG = dict(rh=74, name=54, text=46, y0=504, facts=36, pitch=46, head=40, name_w=290, cta=1436)     # owner 2026-12-19: "increase text size as possible without touching buttons"
SMALL = dict(rh=RH, name=NAME_FONT, text=TEXT_FONT, y0=one.Y0, facts=34, pitch=44, head=38, name_w=NAME_W, cta=1420)


def metrics(t: RT.Topic) -> dict:
    return BIG if t.big else SMALL


def colours(theme: str) -> tuple:
    """(heading, sub heading, accent, body) colours: gold and white on the dark themes, deep brown on the gold one"""
    th = one.THEMES[theme]
    return th.get("head", GOLD), th.get("sub", SOFT), th.get("head", one.AMBER), th.get("body", WHITE)


def draw_row(d, t: RT.Topic, i: int, theme: str = "") -> None:
    m = metrics(t)
    label, text = t.rows[i]
    yy = m["y0"] + i * m["rh"]
    dark_on_gold = "head" in one.THEMES.get(theme or t.theme, {})
    bc = colours(theme or t.theme)[3]
    if i % 2 == 0:
        d.rounded_rectangle([40, yy - 3, CW - 40, yy + m["rh"] - 8], radius=14, fill=(255, 250, 225, 70) if dark_on_gold else (255, 255, 255, 14))
    d.text((62, yy), label, font=base._fit(d, label, m["name"], "Black", m["name_w"]), fill=bc)         # noqa: SLF001
    if t.cols:
        parts = [x.strip() for x in text.split("|")]
        for k, (x, part) in enumerate(zip(t.cols, parts)):
            right = (t.cols[k + 1] - 18) if k + 1 < len(t.cols) else CW - 140            # the last column stops before the Shorts buttons
            hot = t.col_heads and part != "సాధారణం"                  # a special Saturn status is gold, the ordinary one white
            d.text((x, yy + 4), part, font=base._fit(d, part, m["text"], "Bold", right - x), fill=SOFT if hot and not dark_on_gold else bc)   # noqa: SLF001
        return
    d.text((t.text_x, yy + 4), text, font=base._fit(d, text, m["text"], "Bold", CW - 40 - t.text_x), fill=bc)   # noqa: SLF001


def text_layer(t: RT.Topic, theme: str) -> Image.Image:
    m = metrics(t)
    hc, sc, ac, bc = colours(theme)
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    for k, (line, col) in enumerate(zip(t.head, (hc, bc))):
        size = 68 if t.big else 62
        while size > 40 and d.textlength(line, font=tf(size, "Black")) > CW - 70:
            size -= 1
        d.text(((CW - d.textlength(line, font=tf(size, "Black"))) / 2, 58 + k * 88), line, font=tf(size, "Black"), fill=col)
    d.text((60, 226), t.facts_head, font=tf(m["head"], "Black"), fill=hc)
    fl = tf(35, "Bold")
    d.text((CW - 60 - d.textlength(t.facts_note, font=fl), 228), t.facts_note, font=fl, fill=sc)
    for k, line in enumerate(t.facts):
        d.text((84, 280 + k * m["pitch"]), "•  " + line, font=base._fit(d, "•  " + line, m["facts"], "Bold", CW - 130), fill=bc)      # noqa: SLF001
    d.text((60, m["y0"] - 56), t.rows_head, font=tf(m["head"], "Black"), fill=hc)
    if t.col_heads:
        for x, h in zip(t.cols, t.col_heads):
            d.text((x, m["y0"] - 50), h, font=base._fit(d, h, 36 if t.big else 34, "Black", 1000 - x if x > 600 else 360), fill=hc)             # noqa: SLF001
    elif t.rows_note:
        fn = tf(30, "Medium")
        d.text((CW - 60 - d.textlength(t.rows_note, font=fn), m["y0"] - 46), t.rows_note, font=fn, fill=sc)
    for i in range(12):
        draw_row(d, t, i, theme)
    y = m["y0"] + 12 * m["rh"] + 12
    if t.foot_on_card:
        d.text((60, y), t.foot_head, font=tf(40, "Black"), fill=ac)
        for line in t.foot:
            y += 46
            d.text((84, y), "•  " + line, font=base._fit(d, "•  " + line, 33, "Bold", CW - 130), fill=bc)         # noqa: SLF001
        if t.mantra:
            y += 46
            mt = f"మంత్రం: {t.mantra[0]}"
            d.text((84, y), mt, font=base._fit(d, mt, 33, "Bold", CW - 130), fill=hc)                               # noqa: SLF001
    l1, l2 = lines_for("rashi_business")
    size = 52 if t.big else 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, m["cta"] + k * int(size * 1.5)), ln, font=fr, fill=bc)
    fd = tf(26, "Medium")
    d.text(((CW - d.textlength(RT.DISCLAIMER, font=fd)) / 2, 1596), RT.DISCLAIMER, font=fd, fill=one.THEMES[theme]["note"])
    return img


class TextScene:
    """a card that does not change: the planet turns behind the text and the sky twinkles; every wobble fits a whole number of cycles in one loop"""
    TOPIC = "careful"
    sfx: list = []

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.t = RT.ALL[self.TOPIC]()
        self.theme = theme or self.t.theme
        self.th = one.THEMES[self.theme]
        self.seconds = SECONDS
        size = (A.W, A.H)
        txt = text_layer(self.t, self.theme).convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")      # premultiplied resize: no dark fringes
        bg = one.background(self.theme).resize(size, Image.LANCZOS).convert("RGBA")
        self.bg = np.asarray(bg.convert("RGB")).copy()
        self.ta = np.asarray(txt)[..., 3].astype(np.float32) / 255.0
        self.shield = np.clip(cv2.GaussianBlur(self.ta, (0, 0), 5.0 * A.SC / 0.667) * 2.2, 0.0, 1.0)
        out = bg.copy()
        out.alpha_composite(txt)
        self.static = np.asarray(out.convert("RGB")).copy()
        look = dict(LOOK)
        look.update(LOOK_BY_KIND.get(self.t.planet, {}))
        look.update(self.t.look)
        self.planet = pb.Planet(self.t.planet, scale=A.SC, frame_wh=size, duration=self.seconds, **look)
        x0, y0, _x1, _y1 = self.planet.box
        a0 = self.planet.render(0.0)[..., 3]

        def free(x: float, y: float) -> bool:                       # no twinkling star or dust in front of the planet
            xi, yi = int(x) - x0, int(y) - y0
            return not (0 <= yi < a0.shape[0] and 0 <= xi < a0.shape[1] and a0[yi, xi] > 0.10)
        rnd = random.Random(11 + sum(map(ord, self.TOPIC)))
        self.dust = [s for s in ((rnd.uniform(0, A.W), rnd.uniform(70, A.H - 70), rnd.uniform(8, 26), rnd.uniform(30, 70), rnd.uniform(0, 6.28), rnd.uniform(1.6, 3.0)) for _ in range(34)) if free(s[0], s[1])]
        self.twk = [s for s in ((rnd.uniform(0, A.W), rnd.uniform(0, A.H), rnd.randint(4, 12), rnd.uniform(0, 6.28)) for _ in range(60)) if free(s[0], s[1])]
        self.shoot = [x for x in A.SHOOT if x[0] + 0.65 < self.seconds - 0.3]

    def _backdrop(self, arr: np.ndarray, t: float) -> None:
        layer = self.planet.render(t)
        x0, y0, x1, y1 = self.planet.box
        bgr = self.bg[y0:y1, x0:x1].astype(np.float32)
        layer = layer * (1.0 - 0.70 * self.shield[y0:y1, x0:x1, None])             # keeps the Telugu crisp where it crosses the planet
        behind = bgr * (1.0 - layer[..., 3:4]) + layer[..., :3] * 255.0
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi + (behind - bgr) * (1.0 - self.ta[y0:y1, x0:x1, None]), 0, 255).astype(np.uint8)

    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.static.copy()
        self._backdrop(arr, t)
        G = np.zeros_like(arr)
        w = 2 * math.pi / self.seconds
        for x, y, ax, ay, ph, r in self.dust:
            A._stamp(G, x + ax * math.sin(2 * w * t + ph * 1.7), y + ay * math.sin(w * t + ph), r, GOLD, 0.2 + 0.15 * math.sin(3 * w * t + ph))      # noqa: SLF001
        for x, y, n, ph in self.twk:
            a = max(0.0, math.sin(n * w * t + ph)) ** 3
            if a > 0.05:
                A._stamp(G, x, y, 2.6, self.th["tw"], 0.85 * a)         # noqa: SLF001
        for ts, p, q in self.shoot:
            dt = t - ts
            if 0 <= dt < 0.55:
                u = dt / 0.55
                for j in range(14):
                    uu = max(0.0, A._ease(u) - j * 0.016)               # noqa: SLF001
                    A._stamp(G, (p[0] + (q[0] - p[0]) * uu) * A.SC, (p[1] + (q[1] - p[1]) * uu) * A.SC, 5.0 - j * 0.28, (255, 240, 220), 0.85 * (1 - j / 14) ** 1.4 * (1 - u ** 3))   # noqa: SLF001
        return cv2.add(arr, G)

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))


def scene_class(topic: str) -> type:
    return type(f"{topic.title()}Scene", (TextScene,), {"TOPIC": topic})


def render(topic: str, out: Path, **kw) -> Path:
    kw.setdefault("theme", RT.ALL[topic]().theme)          # the scene gets the topic's own colours (the engine default is emerald)
    return A.render(0, out, cls=scene_class(topic), **kw)


def thumbnail(topic: str, out: Path, width: int = 1080) -> Path:
    return A.thumbnail(0, out, RT.ALL[topic]().theme, width, cls=scene_class(topic))


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", choices=sorted(RT.ALL), required=True)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    ap.add_argument("--review", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.review:
        a.review.parent.mkdir(parents=True, exist_ok=True)
        a.review.write_text(RT.review_sheet(RT.ALL[a.topic]()) + "\n", encoding="utf-8")
        print(a.review)
    if a.thumb:
        print(thumbnail(a.topic, a.thumb))
    if a.out:
        print(render(a.topic, a.out))


if __name__ == "__main__":
    main()
