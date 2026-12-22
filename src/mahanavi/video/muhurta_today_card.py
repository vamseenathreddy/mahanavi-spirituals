"""One daily "నేటి ముహూర్తాలు" Short (owner 2026-12-22, from 23 Dec 2026): Rahu Kalam, Yamagandam, Gulika, Durmuhurtham, Varjyam and the good times on ONE card,
replacing the three separate 5-second Shorts. Design "maroon gold" chosen by the owner: six panels over a slowly spinning 3D Sri Meru, a white light travelling
round every panel border, headings that stay clear of the light. Text is static from frame 0; only the background and the light move.

Facts and wording live in content/muhurta_today.py. Everything stays inside x 40..1016 and above y 1665 (YouTube Shorts safe area), tested for the whole year.

    python -m mahanavi.video.muhurta_today_card --date 2026-12-26 --out out/muhurta/m.mp4 --thumb out/muhurta/m.jpg
"""
from __future__ import annotations

import argparse
import datetime as dt
import functools
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import muhurta_today as C
from mahanavi.content import rashi_daily as D
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_daily_card as R
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_percent_card import space_background

W, H = 1080, 1920
GOLD = (255, 214, 120)
X0, X1 = 40, 1016                      # panel edges
Y0, YMAX = 306, 1665                   # panels run from just under the header to the bottom edge of the Shorts safe area


def gradient(top, mid, bot, glow=(255, 190, 70), gstr=0.6, stars=0.22) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(yy / H, 0, 1)[..., None]
    t, m, b = (np.array(c, np.float32) for c in (top, mid, bot))
    g = np.where(v < 0.22, t + (m - t) * (v / 0.22), m + (b - m) * np.clip((v - 0.22) / 0.5, 0, 1))
    g += np.exp(-(((xx - 540) / 560) ** 2 + ((yy - 120) / 330) ** 2))[..., None] * np.array(glow, np.float32) * gstr
    st = np.asarray(space_background(W, H).convert("RGB"), np.float32)
    return Image.fromarray(np.clip(g * 0.92 + st * stars, 0, 255).astype(np.uint8)).convert("RGBA")


def header(img: Image.Image, day: dt.date, f: dict, pill=(150, 22, 34), pill2=(190, 40, 30), title_col=GOLD, dy: int = 0) -> None:
    d = ImageDraw.Draw(img)

    def ct(txt, fnt, y, fill, sw=4):
        d.text((540 - d.textlength(txt, font=fnt) / 2, y), txt, font=fnt, fill=fill, stroke_width=sw, stroke_fill=(30, 6, 8))

    R._pill(d, (215, 38 + dy, 865, 150 + dy), pill)
    ct(C.TITLE, tf(84), 44 + dy, title_col)
    dl = f"{D.date_line(day)}  •  {D.weekday(day)}"
    pw = int(d.textlength(dl, font=tf(50))) + 80
    R._pill(d, (540 - pw // 2, 164 + dy, 540 + pw // 2, 238 + dy), pill2)
    ct(dl, tf(50), 166 + dy, (255, 255, 255), 3)
    ct(f["sun"], tf(32), 252 + dy, (255, 232, 190), 2)
    my = max(dy, -14)
    img.alpha_composite(R._medallion(172), (24, 22 + my))
    img.alpha_composite(R._medallion(172, src=R.PROJECT_ROOT / "assets" / "images" / "deities" / "graha_rahu.jpg"), (884, 22 + my))


def fit_size(probe, lines, width, start=62, floor=30):
    size = start
    while size > floor and any(probe.textlength(t, font=tf(size)) > width for t in lines):
        size -= 2
    return size


@functools.lru_cache(maxsize=2)
def layers(day: dt.date) -> dict:
    """Animation layers: each panel on its own layer so the white light can travel round its border."""
    f = C.facts(day)
    panels = C.panels(f)
    bgi = gradient((70, 6, 14), (140, 36, 20), (50, 8, 22), glow=(255, 170, 60), gstr=0.55, stars=0.25)
    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    header(head, day, f, pill=(96, 14, 28), pill2=(150, 34, 30), dy=-32)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    LAB, GAP, TOP, BOT, NOTE_H, LH = 34, 40, 42, 12, 34, 1.2
    lines_of = lambda rows: [(lab, ln) for lab, t in rows for ln in t.split("\n")]  # noqa: E731
    size = fit_size(probe, [ln for _, rows in panels for _, ln in lines_of(rows)], X1 - X0 - 60)

    def hgt(s):
        return sum(TOP + BOT + NOTE_H + int(s * LH) * len(lines_of(r)) + LAB * len({a for a, _ in lines_of(r) if a}) for _, r in panels) + GAP * (len(panels) - 1)

    while size > 30 and hgt(size) > YMAX - Y0:
        size -= 2
    ns = 36                                                 # one size for every note line, as big as the longest note allows
    while ns > 24 and any(probe.textlength(C.NOTES[k], font=tf(ns, "Regular")) > X1 - X0 - 44 for k in C.NAMES):
        ns -= 1
    boxes, y = [], Y0
    for key, rows in panels:
        name = C.NAMES[key]
        ls = lines_of(rows)
        h = TOP + BOT + NOTE_H + int(size * LH) * len(ls) + LAB * len({a for a, _ in ls if a})
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        d.rounded_rectangle((X0, y, X1, y + h), 30, fill=(96, 16, 28, 135), outline=GOLD + (255,), width=5)
        nf = tf(42)
        tw = int(d.textlength(name, font=nf)) + 80
        tx = (X0 + X1) // 2 - tw // 2
        d.rounded_rectangle((tx, y - 30, tx + tw, y + 30), 35, fill=(90, 12, 22, 255), outline=GOLD + (255,), width=4)
        d.text((tx + 40, y - 28), name, font=nf, fill=GOLD, stroke_width=2, stroke_fill=(30, 8, 8))
        ty, last = y + TOP - 8, None
        for lab, ln in ls:
            if lab and lab != last:
                d.text(((X0 + X1) / 2 - d.textlength(lab, font=tf(32)) / 2, ty), lab, font=tf(32), fill=(255, 205, 120))
                ty += LAB
            last = lab
            d.text(((X0 + X1) / 2 - d.textlength(ln, font=tf(size)) / 2, ty), ln, font=tf(size), fill=(255, 240, 205))
            ty += int(size * LH)
        nt = C.NOTES[key]
        d.text(((X0 + X1) / 2 - d.textlength(nt, font=tf(ns, "Regular")) / 2, ty + 2), nt, font=tf(ns, "Regular"), fill=(255, 215, 150))
        B = Image.new("L", (W, H), 0)
        bd = ImageDraw.Draw(B)
        bd.rounded_rectangle((X0, y, X1, y + h), 30, outline=255, width=7)
        bd.rounded_rectangle((tx - 14, y - 40, tx + tw + 14, y + 40), 40, fill=0)
        bm = np.asarray(B, np.uint8)
        ya, yb = max(0, y - 40), min(H, y + h + 14)
        yy, xx = np.mgrid[ya:yb, 0:W].astype(np.float32)
        theta = np.arctan2((yy - (y + h / 2)) / (h / 2 + 1), (xx - (X0 + X1) / 2) / ((X1 - X0) / 2))
        boxes.append({"img": np.asarray(L, np.uint8), "top": y - 32, "bot": y + h + 6, "border": np.zeros((H, W), np.uint8),
                      "ya": ya, "yb": yb, "bm": bm[ya:yb].astype(np.float32) / 255.0, "theta": theta})
        y += h + GAP
    return {"bg": np.asarray(bgi.convert("RGB"), np.uint8), "rays": _rays(), "head": np.asarray(head, np.uint8), "boxes": boxes,
            "foot": np.zeros((H, W, 4), np.uint8), "wheel": np.zeros((2, 2, 4), np.uint8), "size": size, "note_size": ns}


def _rays() -> np.ndarray:
    """soft sun rays (1000 x 1000) that turn slowly behind the header"""
    c = np.arange(1000, dtype=np.float32) - 500
    ang = np.arctan2(c[:, None], c[None, :])
    rad = np.hypot(c[:, None], c[None, :])
    ray = (0.5 + 0.5 * np.cos(ang * 14)) ** 7 * np.clip(1 - rad / 500, 0, 1) ** 1.4
    return np.repeat(ray[..., None], 3, axis=2) * np.array((255, 205, 110), np.float32) * 0.42


class Meru:
    """Sri Meru, the Sri Chakra as a golden temple tower, modelled on the brass Meru: three square bhupura steps with gates,
    round rings, ten star-shaped tiers that taper into a cone, and a small crown. Flat-shaded faces for a painter's-algorithm renderer."""

    def __init__(self) -> None:
        self._polys: list[np.ndarray] = []
        self._nrm: list[np.ndarray] = []
        self._grp: list[float] = []
        self._tone: list[float] = []
        self._kind: list[int] = []
        self._g = 0
        self._build()
        self.off = np.cumsum([0] + [len(p) for p in self._polys])
        self.V = np.concatenate(self._polys).astype(np.float32)
        self.C = np.array([p.mean(0) for p in self._polys], np.float32)
        self.N = np.array(self._nrm, np.float32)
        self.grp = np.array(self._grp, np.float32)
        self.tone = np.array(self._tone, np.float32)
        self.kind = np.array(self._kind, np.int8)
        self.yc = float(self.V[:, 1].max()) / 2

    @staticmethod
    def _poly(n: int, r: float, y: float, phase: float = 0.0) -> np.ndarray:
        a = phase + 2 * np.pi * np.arange(n) / n
        return np.stack([r * np.cos(a), np.full(n, y), r * np.sin(a)], 1)

    @staticmethod
    def _star(p: int, r: float, y: float, valley: float) -> np.ndarray:
        a = np.pi * np.arange(2 * p) / p
        rr = np.where(np.arange(2 * p) % 2 == 0, r, r * valley)
        return np.stack([rr * np.cos(a), np.full(2 * p, y), rr * np.sin(a)], 1)

    @staticmethod
    def _gate(h: float, p: float, g: float, c: float, y: float) -> np.ndarray:
        """Square of half width h with a gate (depth p, half width g) in the middle of each side and a notch c at each corner."""
        side = [(h, -h + c), (h, -g), (h + p, -g), (h + p, g), (h, g), (h, h - c), (h - c, h - c)]
        pts = []
        for k in range(4):
            ca, sa = np.cos(k * np.pi / 2), np.sin(k * np.pi / 2)
            pts += [(x * ca - z * sa, y, x * sa + z * ca) for x, z in side]
        return np.array(pts)

    @staticmethod
    def _normal(q: np.ndarray) -> np.ndarray:
        c = q.mean(0)
        n = np.cross(q[1] - q[0], q[-1] - q[0])
        if np.linalg.norm(n) < 1e-9:
            n = np.cross(q[2] - q[1], q[0] - q[1])
        n = n / np.linalg.norm(n)
        return -n if n[0] * c[0] + n[2] * c[2] < 0 else n

    def _add(self, q, grp: float, tone: float, kind: int, nrm=None) -> None:
        q = np.asarray(q, np.float64)
        self._polys.append(q)
        self._nrm.append(np.asarray(nrm, np.float64) if nrm is not None else self._normal(q))
        self._grp.append(grp)
        self._tone.append(tone)
        self._kind.append(kind)

    def _tier(self, bot: np.ndarray, top: np.ndarray, cap: bool = True, tone: float = 1.0) -> None:
        self._g += 1
        k = len(bot)
        for i in range(k):
            self._add([bot[i], bot[(i + 1) % k], top[(i + 1) % k], top[i]], self._g, tone, 0)
        if cap:
            self._add(top, self._g, tone, 1, nrm=(0, 1, 0))

    def _build(self) -> None:
        y = 0.0
        for hw, h, tone in ((1.00, 0.09, 0.92), (0.88, 0.09, 1.0), (0.76, 0.09, 1.08)):          # bhupura steps with gates
            self._tier(self._gate(hw, 0.09, 0.20, 0.07, y), self._gate(hw - 0.015, 0.08, 0.19, 0.07, y + h), tone=tone)
            y += h
        for r, h in ((0.64, 0.05), (0.60, 0.05), (0.56, 0.07)):                                  # round rings
            self._tier(self._poly(64, r, y), self._poly(64, r * 0.97, y + h), tone=1.05)
            y += h
        for k in range(10):                                                                      # star tiers, tips line up as ridges
            rb, h = 0.55 - 0.046 * k, 0.072
            self._tier(self._star(12, rb, y, 0.72), self._star(12, rb * 0.95, y + h, 0.72), tone=1.0 if k % 2 == 0 else 0.94)
            y += h
        crown = ((0.10, 0.0), (0.10, 0.04), (0.08, 0.045), (0.08, 0.085), (0.06, 0.09), (0.06, 0.13), (0.045, 0.135),
                 (0.055, 0.16), (0.06, 0.185), (0.045, 0.215), (0.02, 0.235), (0.0, 0.245))      # stacked discs and the ball on top
        for (r0, y0), (r1, y1) in zip(crown, crown[1:]):
            self._tier(self._poly(24, r0, y + y0), self._poly(24, r1, y + y1), cap=False, tone=1.12)


_MERU: Meru | None = None
_LIGHT1 = np.array([-0.45, 0.55, -0.70], np.float32) / np.linalg.norm([-0.45, 0.55, -0.70])
_LIGHT2 = np.array([0.65, 0.25, -0.30], np.float32) / np.linalg.norm([0.65, 0.25, -0.30])
_GOLD = np.array([238, 178, 58], np.float32)
_SPEC = np.array([255, 244, 205], np.float32)


def meru_draw(canvas: np.ndarray, theta: float, cx: float, cy: float, ppu: float, elev: float = 0.50, dist: float = 7.0) -> None:
    """Draw the spinning Sri Meru into an RGBA canvas (premultiplied over, anti-aliased), with polished-gold reflections."""
    global _MERU  # noqa: PLW0603
    if _MERU is None:
        _MERU = Meru()
    m = _MERU
    ct, st, ce, se = np.cos(theta), np.sin(theta), np.cos(elev), np.sin(elev)

    def tf(P: np.ndarray) -> np.ndarray:
        x = P[:, 0] * ct + P[:, 2] * st
        z = -P[:, 0] * st + P[:, 2] * ct
        y = P[:, 1]
        return np.stack([x, y * ce + z * se, z * ce - y * se], 1)

    pivot = np.array([0, m.yc, 0], np.float32)
    V = tf(m.V - pivot)
    n = tf(m.N)
    c = tf(m.C - pivot) + np.array([0, 0, dist], np.float32)
    vis = np.nonzero((n * c).sum(1) < 0)[0]
    zc = V[:, 2] + dist
    f = ppu * dist
    sx = cx + f * V[:, 0] / zc
    sy = cy - f * V[:, 1] / zc
    r = 2 * (-n[:, 2])[:, None] * n - np.array([0, 0, -1.0], np.float32)            # mirror direction towards the studio lights
    up = np.clip(r[:, 1] * 0.5 + 0.5, 0, 1)
    box1 = np.exp(-(1 - np.clip(r @ _LIGHT1, -1, 1)) / 0.09)
    box2 = np.exp(-(1 - np.clip(r @ _LIGHT2, -1, 1)) / 0.14)
    env = 0.40 + 0.58 * up ** 1.1 + 0.90 * box1 + 0.45 * box2
    diff = 0.30 + 0.62 * np.clip(n @ _LIGHT1, 0, 1) + 0.24 * np.clip(n @ _LIGHT2, 0, 1)
    low = 0.90 + 0.10 * np.clip((m.C[:, 1]) / 1.4, 0, 1)                            # a little darker towards the foot
    k = (1.18 * (0.25 * diff + 0.85 * env) * m.tone * low)[:, None]
    base = _GOLD[None] * np.minimum(k, 1.15) + (_SPEC - _GOLD)[None] * np.clip((k - 0.95) * 0.9, 0, 1)   # bright faces roll off to white-gold
    order = vis[np.lexsort((-c[vis, 2], m.grp[vis]))]
    for i in order:
        a, b = m.off[i], m.off[i + 1]
        pts = np.round(np.stack([sx[a:b], sy[a:b]], 1) * 16).astype(np.int32).reshape(-1, 1, 2)
        col = tuple(int(v) for v in np.clip(base[i], 0, 255)) + (255,)
        cv2.fillPoly(canvas, [pts], col, lineType=cv2.LINE_AA, shift=4)
        edge = np.clip(base[i] * (1.12 if m.kind[i] == 1 else 0.70), 0, 255)
        cv2.polylines(canvas, [pts], True, tuple(int(v) for v in edge) + (255,), 1, cv2.LINE_AA, 4)


def frame(L: dict, t: float) -> np.ndarray:
    L2 = dict(L)
    bg = L["bg"].astype(np.float32)
    r0, r1 = 260, 1760
    cvs = np.zeros((r1 - r0, W, 4), np.uint8)
    meru_draw(cvs, np.pi * t / R.SECONDS, W / 2, 1230 - r0, 365)         # half a turn per clip; the tower repeats every quarter turn, so it loops cleanly
    a = cvs[..., 3:4].astype(np.float32) / 255.0 * 0.90
    bg[r0:r1] = bg[r0:r1] * (1 - a) + cvs[..., :3].astype(np.float32) * 0.90
    L2["bg"] = np.clip(bg, 0, 255).astype(np.uint8)
    out = R.frame(L2, t).astype(np.float32)
    for i, b in enumerate(L["boxes"]):
        head = -np.pi + (((t / 3.6) + i * 0.11) % 1.0) * 2 * np.pi
        g = 0
        for off in (0.0, np.pi):
            dd = np.abs((b["theta"] - head - off + np.pi) % (2 * np.pi) - np.pi)
            g = g + np.exp(-(dd / 0.28) ** 2)
        out[b["ya"]:b["yb"]] += (np.clip(g, 0, 1) * b["bm"])[..., None] * 255.0
    return np.clip(out, 0, 255).astype(np.uint8)


def render(day: dt.date, out: Path) -> Path:
    L = layers(day)
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix([], get_settings().alert_short_music_path, R.SECONDS, False))  # noqa: SLF001
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(R.FPS), "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a",
           "-t", f"{R.SECONDS:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(R.SECONDS * R.FPS))):
        p.stdin.write(frame(L, i / R.FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def card(day: dt.date, t: float = 1.2) -> Image.Image:
    return Image.fromarray(frame(layers(day), t))


def thumbnail(day: dt.date, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    card(day, 1.2).save(out, quality=93, subsampling=0)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="2026-12-23")
    ap.add_argument("--out", type=Path, default=Path("out/muhurta/muhurta_today.mp4"))
    ap.add_argument("--thumb", type=Path, default=None)
    a = ap.parse_args()
    day = dt.date.fromisoformat(a.date)
    if a.thumb:
        thumbnail(day, a.thumb)
    print(render(day, a.out))
