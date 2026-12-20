"""Mukkoti Ekadashi Short, story version (owner 2026-12-20 06:04). SAMPLE for the owner's review; nothing here posts.

The owner's own picture (devotees climbing the steps to the open Uttara Dwara, Vishnu glowing inside) is the background. The picture is moved down so that
the sky above the temple is tall enough for the text; the sky above it is extended. Slow comets with tails cross that sky (slow motion), stars twinkle.
All the text is on ONE card from the first frame (owner 2026-12-20 06:07), so the first frame is also the cover. Sound: the Mahanavi music bed only.

    python -m mahanavi.video.vaikuntha_story_short --out out/vk/story.mp4 --thumb out/vk/story.jpg
"""
from __future__ import annotations

import argparse
import math
import random
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.video import rashi_business_anim as A
from mahanavi.video.rashi_percent_card import add_dot, comet_sprite
from mahanavi.video.rashi_month_short import tf

W, H, FPS = 720, 1280, 30
SC = W / 1080
SECONDS = 10.0
ROOT = Path(__file__).resolve().parents[3]
BG = ROOT / "assets" / "images" / "vaikuntha" / "queue_bg_venkateswara.png"

# the whole text on ONE card, ONE colour (owner 2026-12-20 06:22: option 2, Brahma muhurtam, bigger, single colour): (size, line) in card units, None = a gap
INK = (255, 222, 110)
LINES = (
    (100, "ఉత్తర ద్వార దర్శనం"), (100, "ఎందుకు చేసుకోవాలి?"), None,
    (72, "ధనుర్మాసం దేవతలకు"), (72, "బ్రాహ్మీ ముహూర్తం"),
    (72, "ఆ రోజు ముక్కోటి దేవతలూ"), (72, "విష్ణువును దర్శిస్తారు"), None,
    (72, "అందుకే ఈ ఒక్క దర్శనం"), (72, "ముక్కోటి దేవతల పుణ్యంతో సమానం"), None,
    (68, "మధు కైటభుల వరం వల్ల"), (68, "ఆ రోజు ఉత్తర ద్వారం తెరుచుకుంటుంది"), None,
    (74, "ఒక్కసారి ఆ ద్వారం దాటితే"), (74, "చీకటి నుంచి వెలుగులోకి"), (74, "ప్రవేశించినట్టే!"),
)
TEXT_TOP, TEXT_BOTTOM, GAP, LEADING = 36, 1110, 26, 1.22
TEXT_W = 800                                    # a centred line ends at x 940 at the most, clear of the Shorts buttons (right side, below y 1000)
SCALE, CROP = 0.75, 130                         # the picture is scaled down and its lowest 130 px cut, which makes room in the sky for big text
# comets: head (x, y) in pixels, direction, speed in pixels per second (slow motion), tail length, head radius
COMETS = (((650, 70), (-0.82, 0.57), 30, 330, 5.2), ((70, 210), (0.88, 0.47), 26, 280, 4.4), ((560, 380), (-0.9, 0.44), 22, 230, 3.6), ((300, 40), (0.55, 0.83), 24, 250, 4.0))


def text_item(lines, sizes, ys, colors, weight="Black", maxw=800, stroke=4):
    """pre-render centred lines on a transparent patch: returns (x0, y0, rgb float32 (h,w,3), alpha float32 (h,w))"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for line, size, y, col in zip(lines, sizes, ys, colors):
        px = size * SC
        while px > 14 and d.textlength(line, font=tf(int(px), weight)) > maxw * SC:
            px -= 1
        f = tf(int(px), weight)
        x = (W - d.textlength(line, font=f)) / 2
        d.text((x, y * SC), line, font=f, fill=tuple(col) + (255,), stroke_width=max(2, int(stroke * SC)), stroke_fill=(10, 8, 24, 235))
    arr = np.asarray(im, np.float32)
    bb = im.getbbox()
    if not bb:
        raise ValueError("empty text")
    x0, y0, x1, y1 = bb
    return x0, y0, arr[y0:y1, x0:x1, :3], arr[y0:y1, x0:x1, 3] / 255.0


def blit(arr: np.ndarray, item, k: float) -> None:
    if k <= 0.003:
        return
    x0, y0, rgb, a = item
    h, w = a.shape
    roi = arr[y0:y0 + h, x0:x0 + w].astype(np.float32)
    al = (a * k)[..., None]
    arr[y0:y0 + h, x0:x0 + w] = (roi * (1 - al) + rgb * al).astype(np.uint8)


def background() -> np.ndarray:
    im = Image.open(BG).convert("RGB")
    ws = round(W * SCALE)
    hs = round(im.height * ws / im.width)
    sm = np.asarray(im.resize((ws, hs), Image.LANCZOS), np.uint8)
    y0 = H + CROP - hs                                                   # top edge of the picture (its bottom CROP px fall below the frame)
    x0 = (W - ws) // 2
    out = np.zeros((H, W, 3), np.uint8)
    # the sides: the picture's edge columns mirrored and blurred, then the picture over them
    side = cv2.copyMakeBorder(sm, 0, 0, x0, W - ws - x0, cv2.BORDER_REFLECT)
    side = (cv2.GaussianBlur(side, (0, 0), 38).astype(np.float32) * 0.55).astype(np.uint8)
    body = side.copy()
    body[:, x0:x0 + ws] = sm
    fade = np.ones(W, np.float32)
    f = 80
    fade[:] = 0
    fade[x0:x0 + ws] = 1
    fade[x0:x0 + f] = np.linspace(0.0, 1, f) ** 1.5
    fade[x0 + ws - f:x0 + ws] = np.linspace(1, 0.0, f) ** 1.5
    mixed = side.astype(np.float32) * (1 - fade[None, :, None]) + body.astype(np.float32) * fade[None, :, None]
    visible = mixed[: H - max(0, y0)] if y0 >= 0 else mixed
    out[max(0, y0):] = np.clip(visible, 0, 255).astype(np.uint8)[: H - max(0, y0)]
    # the sky above the picture: its top-edge colour, a little darker higher up, with a few new stars
    top = cv2.GaussianBlur(mixed[:10].mean(axis=0, keepdims=True), (0, 0), sigmaX=40, sigmaY=0.1)
    k = np.linspace(0.55, 1.0, y0, dtype=np.float32)[:, None, None]
    ext = np.repeat(top, y0, axis=0) * k
    rng = np.random.default_rng(11)
    st = np.zeros((y0, W), np.float32)
    n = int(y0 * W / 4500)
    st[rng.integers(0, y0, n), rng.integers(0, W, n)] = rng.random(n) ** 3
    ext += cv2.GaussianBlur(st, (0, 0), 0.9)[..., None] * 420.0
    out[:y0] = np.clip(ext, 0, 255).astype(np.uint8)
    return out


class Scene:
    def __init__(self) -> None:
        self.seconds = SECONDS
        self.bg = background()
        self.comets = []
        for (x, y), (dx, dy), spd, L, r in COMETS:
            n = math.hypot(dx, dy)
            spr, ax, ay = comet_sprite(L, r, dx / n, dy / n)
            self.comets.append((x, y, dx / n * spd, dy / n * spd, spr, ax, ay))
        rng = random.Random(3)
        self.twinkle = [(rng.random() * W, rng.random() * 600, rng.uniform(1.0, 2.0), rng.uniform(0.4, 0.9), rng.random() * 6.3, rng.uniform(0.7, 1.8)) for _ in range(40)]
        total = sum(GAP if ln is None else ln[0] * LEADING for ln in LINES)
        k = min(1.0, (TEXT_BOTTOM - TEXT_TOP) / total)
        y = TEXT_TOP
        self.items = []
        for ln in LINES:
            if ln is None:
                y += GAP * k
                continue
            size, text = ln
            self.items.append(text_item([text], [size * k], [y], [INK], maxw=TEXT_W, stroke=6))
            y += size * k * LEADING
        self.text_bottom = y

    def frame_arr(self, t: float) -> np.ndarray:
        arr = self.bg.copy()
        for x, y, vx, vy, spr, ax, ay in self.comets:                # slow comets with tails in the sky
            px, py = int(x + vx * t) - ax, int(y + vy * t) - ay
            x0, y0, x1, y1 = max(0, px), max(0, py), min(W, px + spr.shape[1]), min(H, py + spr.shape[0])
            if x1 > x0 and y1 > y0:
                roi = arr[y0:y1, x0:x1].astype(np.float32) + spr[y0 - py:y1 - py, x0 - px:x1 - px] * 215.0
                arr[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
        for fx, fy, rr, al, ph, sp in self.twinkle:
            add_dot(arr, fx, fy, rr, (215, 228, 255), al * (0.2 + 0.8 * (0.5 + 0.5 * math.sin(sp * t + ph))))
        for it in self.items:
            blit(arr, it, 1.0)
        return arr

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t), "RGB")


def render(out: Path, music: Path | None = None) -> Path:
    sc = Scene()
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix([], music, sc.seconds, False))                                      # noqa: SLF001  music bed only
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav), "-map", "0:v", "-map", "1:a", "-t", f"{sc.seconds:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(round(sc.seconds * FPS))):
        p.stdin.write(sc.frame_arr(n / FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def thumbnail(out: Path, at: float = 0.0) -> Path:
    """the cover: the first frame, which already carries all the text"""
    out.parent.mkdir(parents=True, exist_ok=True)
    Scene().frame(at).save(out, quality=93, subsampling=0)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    ap.add_argument("--at", type=float, default=0.0)
    ap.add_argument("--sheet", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.thumb:
        a.thumb.parent.mkdir(parents=True, exist_ok=True)
        Scene().frame(a.at).save(a.thumb, quality=93, subsampling=0)
        print(a.thumb)
    if a.sheet:
        s = Scene()
        sh = Image.new("RGB", (360 * 4, 640))
        for i, t in enumerate((0.0, 3.0, 6.0, 9.0)):
            sh.paste(s.frame(t).resize((360, 640), Image.LANCZOS), (i * 360, 0))
        sh.save(a.sheet, quality=90)
        print(a.sheet)
    if a.out:
        print(render(a.out))


if __name__ == "__main__":
    main()
