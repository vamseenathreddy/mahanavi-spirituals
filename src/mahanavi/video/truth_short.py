"""One 12 s looping life-truth Short: big bold lines (all on screen at once) over drifting lights, a glowing star with a tail running
round the border, and an original soft music loop (numpy synth, no audio assets). Loops without a jump (everything repeats every 6 or 12 s).

    python -m mahanavi.video.truth_short --lang te --idx 0 --out out/truth_te_1.mp4

Colour emoji need the Noto Color Emoji font (apt: fonts-noto-color-emoji); without it the emoji are dropped.
"""
from __future__ import annotations

import argparse
import math
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from mahanavi.config import PROJECT_ROOT
from mahanavi.content import life_truths as lt
from mahanavi.images.fonts import FontManager

W, H, FPS, D = 1080, 1920, 30, 12.0
ORG, WHT, YEL = (255, 150, 20), (255, 255, 255), (255, 225, 90)
EMOJI_FONT = Path("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf")
TELUGU = PROJECT_ROOT / "assets" / "fonts" / "NotoSansTelugu-Variable.ttf"
HIND = PROJECT_ROOT / "channels" / "engine" / "assets" / "fonts" / "Hind-Bold.ttf"
EMO_RE = re.compile(r"^(.*?)\s*([\U0001F300-\U0001FAFF☀-➿️]+)$")
_fm: FontManager | None = None


def _font(lang: str, size: int):
    global _fm
    if lang == "hi":
        return ImageFont.truetype(str(HIND), size, layout_engine=ImageFont.Layout.RAQM)
    _fm = _fm or FontManager(TELUGU)
    return _fm.get_font(size=size, weight="Black")


def _tw(f, s):
    b = f.getbbox(s)
    return b[2] - b[0]


def _emoji(ch: str, h: int):
    if not EMOJI_FONT.exists():
        return None
    f = ImageFont.truetype(str(EMOJI_FONT), 109)
    im = Image.new("RGBA", (200, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    bb = im.getbbox()
    if not bb:
        return None
    im = im.crop(bb)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def _fit(lang, text, size, maxw):
    m = EMO_RE.match(text)
    t, e = (m.group(1), m.group(2)) if m else (text, "")
    while size >= 40:
        sw = max(7, size // 9)
        if _tw(_font(lang, size), t) + sw * 2 + (int(size * 1.05) + 16 if e else 0) <= maxw:
            break
        size -= 2
    return size


def _line(lang, text, size, fill, maxw):
    m = EMO_RE.match(text)
    t, e = (m.group(1), m.group(2)) if m else (text, "")
    ei = _emoji(e, int(size * 1.05)) if e else None
    while True:
        f = _font(lang, size)
        sw = max(7, size // 9)
        w = _tw(f, t) + sw * 2 + ((ei.width + 16) if ei else 0)
        if w <= maxw or size < 40:
            break
        size -= 2
        ei = _emoji(e, int(size * 1.05)) if e else None
    h = f.getbbox(t)[3] + sw * 2 + int(size * 0.06)
    im = Image.new("RGBA", (w + 40, h + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 20 + sw
    d.text((x + 4, 10 + sw + 6), t, font=f, fill=(40, 10, 0, 255), stroke_width=sw, stroke_fill=(40, 10, 0, 255))
    d.text((x, 10 + sw), t, font=f, fill=fill + (255,), stroke_width=sw, stroke_fill=(70, 20, 0, 255) if fill == ORG else (15, 15, 15, 255))
    if ei:
        im.alpha_composite(ei, (x + _tw(f, t) + 16, 10 + sw + int(size * 0.12)))
    return im


def _block(lang, lines, size, fill, maxw):
    size = min(_fit(lang, l, size, maxw) for l in lines)   # one size per block
    ls = [_line(lang, l, size, fill, maxw) for l in lines]
    tot = sum(i.height for i in ls) - 4 * (len(ls) - 1)
    w = max(i.width for i in ls)
    b = Image.new("RGBA", (w, tot), (0, 0, 0, 0))
    y = 0
    for i in ls:
        b.alpha_composite(i, ((w - i.width) // 2, y))
        y += i.height - 4
    return b


def layout(lang: str, it: dict):
    spec = [(it["hook"], 104, ORG, 980), (it["mid"], 104, ORG, 980), (it["punch"], 96, WHT, 840), (it["ask"], 64, YEL, 840)]
    for sc in (1.0, 0.9, 0.8, 0.7, 0.6):
        bs = [_block(lang, l, int(sz * sc), c, mw) for l, sz, c, mw in spec]
        tot = sum(b.height for b in bs) + 36 * 3
        if tot <= 1380:
            break
    y0 = 190 + (1300 - tot) // 2
    out = []
    for st, b in zip((0.0, 0.12, 0.24, 0.36), bs):
        out.append((st, y0, b))
        y0 += b.height + 36
    return out


def _ease_back(t):
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


# ---------- background lights and border ----------
def _lights(seed=3):
    r = np.random.default_rng(seed)
    return [(r.uniform(0, W), r.uniform(0, H), r.uniform(80, 260), r.uniform(0.2, 0.6), r.uniform(0, 6.28), int(r.integers(0, 3))) for _ in range(16)]


LIGHTS = _lights()
COLS = [(255, 140, 40), (240, 60, 110), (120, 90, 255)]
_YY = (np.arange(H, dtype=np.float32) / H)[:, None, None]


def _bg(t):
    base = np.array([40, 12, 60], np.float32) * (1 - _YY) + np.array([10, 6, 30], np.float32) * _YY
    im = Image.fromarray(np.broadcast_to(base, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x, y, r, a, ph, c in LIGHTS:
        cx = x + 60 * math.sin(2 * math.pi * t / D + ph)
        cy = y + 90 * math.sin(2 * math.pi * 2 * t / D + ph * 1.7)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=COLS[c] + (int(70 * a),))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(40)))
    return im


INS, RAD = 28, 70


def _path():
    L, T, R, B = INS, INS, W - INS, H - INS
    pts = []

    def arc(cx, cy, a0):
        for k in range(24):
            a = math.radians(a0 + 90 * k / 23)
            pts.append((cx + RAD * math.cos(a), cy + RAD * math.sin(a)))

    def line(x0, y0, x1, y1, n=60):
        for k in range(n):
            pts.append((x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n))
    line(L + RAD, T, R - RAD, T); arc(R - RAD, T + RAD, 270); line(R, T + RAD, R, B - RAD); arc(R - RAD, B - RAD, 0)
    line(R - RAD, B, L + RAD, B); arc(L + RAD, B - RAD, 90); line(L, B - RAD, L, T + RAD); arc(L + RAD, T + RAD, 180)
    P = np.array(pts)
    return P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]


PATH, CUM = _path()


def _at(fr):
    x = (fr % 1.0) * CUM[-1]
    return float(np.interp(x, CUM, PATH[:, 0])), float(np.interp(x, CUM, PATH[:, 1]))


def _star(d, cx, cy, r, ang, col):
    d.polygon([(cx + (r if k % 2 == 0 else r * 0.28) * math.cos(ang + k * math.pi / 4), cy + (r if k % 2 == 0 else r * 0.28) * math.sin(ang + k * math.pi / 4)) for k in range(8)], fill=col)


def _border(c, t):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line([tuple(p) for p in PATH] + [tuple(PATH[0])], fill=(255, 190, 60, 70), width=3)
    for off in (0.0, 0.5):
        h = t / 6.0 + off
        for k in range(46, 0, -1):
            x, y = _at(h - k * 0.0032)
            a = int(210 * (1 - k / 46) ** 1.6)
            r = 3 + 10 * (1 - k / 46)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 170 + int(60 * (1 - k / 46)), 60, a))
    c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(9)))
    c.alpha_composite(lay)
    l2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(l2)
    for off in (0.0, 0.5):
        x, y = _at(t / 6.0 + off)
        _star(d2, x, y, 30, t * 3.0, (255, 250, 210, 255))
    c.alpha_composite(l2.filter(ImageFilter.GaussianBlur(10)))
    c.alpha_composite(l2)


def frame(i: int, blocks) -> Image.Image:
    t = i / FPS
    c = _bg(t)
    for st, y, b in blocks:
        if t < st:
            continue
        a = (t - st) / 0.3
        s = _ease_back(min(a, 1)) if a < 1 else 1 + 0.012 * math.sin(2 * math.pi * t / 6)
        s = max(s, 0.01)
        im = b.resize((max(int(b.width * s), 2), max(int(b.height * s), 2)), Image.LANCZOS)
        c.alpha_composite(im, (int(W / 2 - im.width / 2), int(y + b.height / 2 - im.height / 2)))
    _border(c, t)
    return c.convert("RGB")


# ---------- music: 80 bpm, 4 bars (12 s), Am F C G; numpy only, tail wrapped so it loops ----------
SR = 44100


def _lp(x, fc):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))


def music_wav(path: Path) -> None:
    B = 60 / 80
    n = int(D * SR)
    L = np.zeros(n + 3 * SR)
    mid = lambda m: 440 * 2 ** ((m - 69) / 12)

    def put(x, tb):
        i = int(tb * B * SR)
        L[i:i + len(x)] += x[:len(L) - i]

    def pluck(f, dur=1.4, v=1.0):
        t = np.arange(int(dur * SR)) / SR
        x = sum(a * np.sin(2 * np.pi * f * h * t) for h, a in ((1, 1), (2, .35), (3, .12)))
        return v * x * np.exp(-t / 0.45) * np.minimum(t / 0.004, 1) * 0.22

    def pad(fs, dur, v=1.0):
        t = np.arange(int(dur * SR)) / SR
        x = np.zeros_like(t)
        for f in fs:
            for dd in (-.004, .004):
                x += np.sin(2 * np.pi * f * (1 + dd) * t) + 0.3 * np.sin(4 * np.pi * f * (1 + dd) * t)
        return v * _lp(x, 1800) * np.minimum(t / 0.8, 1) * np.minimum((dur - t) / 1.0, 1) / (len(fs) * 2) * 0.9

    def kick(v=1.0):
        t = np.arange(int(.4 * SR)) / SR
        return v * np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t / 0.14) * 0.8

    rng = np.random.default_rng(1)

    def hat(v=1.0):
        t = np.arange(int(.04 * SR)) / SR
        x = rng.standard_normal(len(t))
        return v * (x - _lp(x, 7000)) * np.exp(-t / 0.01) * 0.12

    for bar, (r, iv) in enumerate([(57, [0, 3, 7]), (53, [0, 4, 7]), (48, [0, 4, 7]), (55, [0, 4, 7])]):
        b0 = bar * 4
        put(pad([mid(r + 12 + i) for i in iv], 4 * B + 0.5, 0.9), b0)
        put(pluck(mid(r - 12), 2.0, 1.6), b0)
        for k, s in enumerate([iv[0], iv[1], iv[2], iv[1]] * 2):
            put(pluck(mid(r + 24 + s), 1.0, 0.9), b0 + k * 0.5)
        put(kick(1.0), b0); put(kick(0.8), b0 + 2.5)
        for k in range(8):
            put(hat(1.0 if k % 2 else .6), b0 + k * 0.5)
    x = L[:n].copy()
    x[:3 * SR] += L[n:n + 3 * SR]
    x = np.tanh(x * 1.2)
    x = x / np.abs(x).max() * 0.85
    pcm = (np.stack([x, x], 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def render(lang: str, idx: int, out: Path, stills: tuple[int, ...] = ()) -> Path:
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    blocks = layout(lang, lt.item(lang, idx))
    for k in stills:
        frame(k, blocks).save(out.with_suffix(f".{k}.png"))
    if stills:
        return out
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "m.wav"
        music_wav(wav)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-i", str(wav), "-t", str(D), "-af", "volume=0.9", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(out)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(int(D * FPS)):
            p.stdin.write(frame(i, blocks).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise RuntimeError("ffmpeg failed")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["te", "hi"], required=True)
    ap.add_argument("--idx", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stills", type=int, nargs="*", default=[])
    a = ap.parse_args()
    print(render(a.lang, a.idx, Path(a.out), tuple(a.stills)))
    sys.exit(0)
