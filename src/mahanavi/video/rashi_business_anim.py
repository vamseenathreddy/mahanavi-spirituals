"""Animated 2027 business Short for ONE rashi (owner 2026-12-18).

Story: dim, jumbled stars twinkle in the shape of the rashi symbol (Mesha: the ram's horns, written ♈). No stars are shown beside the
months yet. Then the stars separate and fly, row by row, to their month and settle as that month's star rating (out of 5), brighten,
and slowly rotate until the end. Month names and lines appear with their stars.

    python -m mahanavi.video.rashi_business_anim --rashi 0 --out out/b.mp4 [--frame 5.0 --still out/f.png]"""
from __future__ import annotations

import argparse
import math
import random
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_business as rb
from mahanavi.video import rashi_business_one as one
from mahanavi.video.lakshmi_name_short import FPS, H, W
from mahanavi.video.rashi_month_short import STAR_GOLD
from mahanavi.video.rashi_year_short import CH, CW

SECONDS = 17.0
SC = W / CW                      # 1080 canvas -> video scale
T0, GAP, FLY = 3.6, 0.40, 1.1    # first row launches at T0, then one row every GAP s, each flight lasts FLY s
SPR = 128                        # star sprite size


def _poly(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def _sprites():
    def make(kind):
        big = Image.new("RGBA", (SPR * 4, SPR * 4), (0, 0, 0, 0))
        d = ImageDraw.Draw(big)
        pts = _poly(SPR * 2, SPR * 2, SPR * 1.7)
        if kind == "fill":
            d.polygon(pts, fill=STAR_GOLD + (255,))
        else:
            d.polygon(pts, outline=(92, 88, 130, 255), fill=(255, 255, 255, 30), width=10)
        return big.resize((SPR, SPR), Image.LANCZOS)
    return make("fill"), make("empty")


def _glyph_points(n: int, rnd: random.Random, cx: float, cy: float, size: float, sy: float | None = None) -> list[tuple[float, float]]:
    """n points along the Aries glyph (two curled horns and a stem), 1080x1920 canvas."""
    strokes = []
    for sgn in (-1, 1):
        r = 0.42
        arc = [(sgn * r * (1 - math.cos(math.radians(t))), -r * math.sin(math.radians(t)) ) for t in range(0, 205, 5)]
        strokes.append([(x, y) for x, y in arc])
    stem = [(0.0, y / 20) for y in range(0, 21)]
    stem = [(0.0, 0.0 + 0.95 * k / 20) for k in range(21)]
    strokes.append(stem)
    pts, lens = [], []
    for st in strokes:
        for a, b in zip(st, st[1:]):
            pts.append((a, b)); lens.append(math.dist(a, b))
    tot = sum(lens)
    out = []
    for k in range(n):
        u = (k + rnd.random() * 0.8) / n * tot
        acc = 0.0
        for (a, b), ln in zip(pts, lens):
            if acc + ln >= u:
                f = (u - acc) / ln
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                break
            acc += ln
        out.append((cx + x * size + rnd.uniform(-4, 4), cy + y * (sy or size) + rnd.uniform(-4, 4)))
    return out


def _ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


class Scene:
    def __init__(self, rashi: int):
        self.c = rb.one(rashi)
        base = one.card(rashi, rows=False)
        self.base = base.convert("RGBA")
        # row layers (month name, line, band) drawn on a transparent 1080x1920 sheet, one per row, cropped and scaled
        self.rows = []
        for i in range(12):
            sheet = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
            one.draw_row(ImageDraw.Draw(sheet, "RGBA"), self.c, i, stars=False)
            y0 = one.Y0 + i * one.ROWH - 6
            box = (0, y0, CW, y0 + one.ROWH)
            crop = sheet.crop(box).resize((W, round(one.ROWH * SC)), Image.LANCZOS)
            self.rows.append((round(y0 * SC), crop))
        self.fill, self.empty = _sprites()
        rnd = random.Random(7 + rashi)
        total = sum(m["stars"] for m in self.c["months"])
        glyph = _glyph_points(total, rnd, 362, one.Y0 + 6 * one.ROWH - 0.265 * 333, 196, 333)   # inside the empty star column, between month names and lines
        rnd.shuffle(glyph)
        self.stars = []          # (row, slot, start xy, launch time, phase)
        k = 0
        for i, m in enumerate(self.c["months"]):
            for s in range(m["stars"]):
                gx, gy = glyph[k]; k += 1
                self.stars.append({"row": i, "slot": s, "p0": (gx, gy), "p1": one.slot_xy(i, s),
                                   "t0": T0 + i * GAP + s * 0.06, "ph": rnd.uniform(0, 6.28),
                                   "bend": rnd.uniform(-160, 160)})

    def _paste(self, img, spr, x, y, size, alpha=1.0, rot=0.0):
        px = max(2, round(size * SC * 2))
        im = spr.resize((px, px), Image.BICUBIC)
        if rot:
            im = im.rotate(math.degrees(rot), resample=Image.BICUBIC)
        if alpha < 1.0:
            a = im.getchannel("A").point(lambda v: int(v * alpha))
            im.putalpha(a)
        img.alpha_composite(im, (round(x * SC - px / 2), round(y * SC - px / 2)))

    def frame(self, t: float) -> Image.Image:
        img = self.base.copy()
        flying = []
        # jumbled, bright, twinkling stars sit UNDER the static text so the Aries symbol stays readable
        for st in self.stars:
            p = (t - st["t0"]) / FLY
            if p > 0:
                flying.append((st, p))
                continue
            x, y = st["p0"]
            x += 2 * math.sin(t * 1.3 + st["ph"]); y += 2 * math.cos(t * 1.1 + st["ph"])
            a = 0.88 + 0.12 * math.sin(t * 2.1 + st["ph"] * 2)
            self._paste(img, self.fill, x, y, 13 + 2 * math.sin(t * 1.7 + st["ph"]), a, rot=t * 0.3 + st["ph"])
        # all text and month rows are static from the first frame; only the stars animate
        for y, crop in self.rows:
            img.alpha_composite(crop, (0, y))
        # empty slots appear once a row's stars have arrived
        for i, m in enumerate(self.c["months"]):
            a = _ease((t - (T0 + i * GAP + FLY)) / 0.5)
            if a > 0:
                for s in range(m["stars"], 5):
                    x, y = one.slot_xy(i, s)
                    self._paste(img, self.empty, x, y, 21, a)
        for st, p in flying:
            e = _ease(p)
            (x0, y0), (x1, y1) = st["p0"], st["p1"]
            mx, my = (x0 + x1) / 2 + st["bend"], (y0 + y1) / 2 - abs(st["bend"]) * 0.4
            x = (1 - e) ** 2 * x0 + 2 * (1 - e) * e * mx + e * e * x1
            y = (1 - e) ** 2 * y0 + 2 * (1 - e) * e * my + e * e * y1
            size = 13 + (21 - 13) * e
            a = 1.0
            rot = t * 0.3 + st["ph"] if p < 1 else (t - st["t0"] - FLY) * 0.55 + st["ph"]   # slow rotation after arriving
            self._paste(img, self.fill, x, y, size, a, rot=rot)
        return img.convert("RGB")


def render(rashi: int, out: Path, music: Path | None = None, still_t: float | None = None, still: Path | None = None) -> Path:
    sc = Scene(rashi)
    if still is not None:
        sc.frame(still_t or 0.0).save(still)
        return still
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", str(music), "-filter_complex", "[1:a]afade=t=in:st=0:d=1,afade=t=out:st=%.1f:d=1[a]" % (SECONDS - 1),
           "-map", "0:v", "-map", "[a]", "-t", str(SECONDS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(SECONDS * FPS)):
        p.stdin.write(np.asarray(sc.frame(n / FPS), dtype=np.uint8).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit("ffmpeg failed")
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    ap.add_argument("--out", type=Path, default=Path("out/rashi_business_anim.mp4"))
    ap.add_argument("--frame", type=float, default=None, help="render one still at this time (s) instead of the video")
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.rashi, a.out, still_t=a.frame, still=a.still))


if __name__ == "__main__":
    main()
