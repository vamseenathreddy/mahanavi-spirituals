"""One animated mantra Short (1080x1920) from a queue folder: spec.json + voice.flac (one take: hook, mantra, meaning, invite, ask).
The mantra is heard twice (the same chant again after the invite).

    python3 -m channels.mantra_anim.render QUEUE_DIR --out x.mp4 [--stills DIR --at 1,9]
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[2]
FONT = ROOT / "assets" / "fonts" / "NotoSerifDevanagari.ttf"
W, H, FPS = 1080, 1920, 30
GAP, LEAD, TAIL = 0.12, 0.1, 0.5
PAUSE = 0.35  # no silence inside a part is longer than this (owner, 28 Dec 2026: no lag)
GOLD, CREAM, WHITE = (255, 206, 92), (255, 240, 205), (255, 255, 255)


def font(size: int, weight: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONT), size, layout_engine=ImageFont.Layout.RAQM)
    f.set_variation_by_axes([weight, 100])
    return f


def wrap(text: str, f, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.replace(" ।", "\u00a0।").replace(" ॥", "\u00a0॥").split(" "):
        trial = f"{cur} {word}".strip()
        if cur and f.getlength(trial) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def block(lines: list[str], size: int, weight: int, colour, width: int = 960) -> np.ndarray:
    """centred text with a dark edge, as RGBA; long lines are wrapped"""
    f = font(size, weight)
    rows = [r for line in lines for r in wrap(line, f, width)]
    lh = int(size * 1.5)
    im = Image.new("RGBA", (W, lh * len(rows) + 30))
    d = ImageDraw.Draw(im)
    for i, row in enumerate(rows):
        d.text((W // 2, 15 + lh * i + lh // 2), row, font=f, fill=(*colour, 255), anchor="mm", stroke_width=max(3, size // 14), stroke_fill=(30, 10, 0, 235))
    return np.array(im)


def paste(frame: np.ndarray, rgba: np.ndarray, y: int, alpha: float = 1.0) -> None:
    h = min(rgba.shape[0], H - y)
    a = (rgba[:h, :, 3:4].astype(np.uint16) * int(alpha * 256)) >> 8
    part = frame[y:y + h]
    part[:] = ((rgba[:h, :, :3].astype(np.uint16) * a + part.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)


def cover(spec: dict) -> np.ndarray:
    """The thumbnail: two big lines and a band, all inside the middle square (y 420 to 1500), which every grid, shelf and
    feed shows (owner, 27 Dec 2026). A tall picture is moved down so the face sits below the words."""
    full = ImageOps.fit(Image.open(ROOT / spec["picture"]).convert("RGB"), (W, H), Image.LANCZOS, centering=tuple(spec["focus"]))
    im = full.filter(ImageFilter.GaussianBlur(30))
    mask = Image.new("L", full.size, 255)
    md = ImageDraw.Draw(mask)
    for y in range(160):
        md.line([(0, y), (W, y)], fill=round(255 * y / 160))
    im.paste(full, (0, 380), mask)
    im = im.convert("RGBA")
    shade = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(shade)
    for y in range(820):
        d.line([(0, y), (W, y)], fill=(20, 4, 8, int(200 * min(1.0, (820 - y) / 140))))
    for y in range(1230, H):
        d.line([(0, y), (W, y)], fill=(20, 4, 8, int(225 * min(1.0, (y - 1230) / 220))))
    im.alpha_composite(shade)
    d = ImageDraw.Draw(im)

    def line(y, words, size, colour, width=990):
        while font(size, 900).getlength(words) > width:
            size -= 4
        d.text((W // 2, y), words, font=font(size, 900), fill=colour, anchor="mm", stroke_width=max(6, size // 14), stroke_fill=(35, 8, 12))

    line(555, spec["cover"][0], 150, WHITE)
    line(730, spec["cover"][1], 150, GOLD)
    d.rounded_rectangle([50, 1290, 1030, 1440], 36, fill=(132, 16, 30), outline=GOLD, width=6)
    line(1363, "अर्थ सहित मंत्र", 84, WHITE, 920)
    return np.array(im.convert("RGB"))


def tighten(x: np.ndarray, rate: int, mark: float | None = None) -> tuple[np.ndarray, float | None]:
    """long silences cut to PAUSE seconds, breaths kept; `mark` (seconds into x) is moved along with the sound"""
    hop = int(0.02 * rate)
    quiet = [np.sqrt(np.mean(x[i:i + hop] ** 2)) < 0.01 for i in range(0, len(x), hop)]
    keep, run = np.ones(len(x), bool), 0
    for i, q in enumerate(quiet):
        run = run + 1 if q else 0
        if run * 0.02 > PAUSE:
            keep[i * hop:(i + 1) * hop] = False
    if mark is not None:
        mark = float(keep[:max(0, int(mark * rate))].sum()) / rate
    return x[keep], mark


def timeline(spec: dict, voice: np.ndarray, rate: int):
    """the audio in the order heard and, for each part, (kind, start, seconds)"""
    cut = [0.0, *spec["cuts"], len(voice) / rate]
    parts = {k: voice[int(a * rate):int(b * rate)] for k, a, b in zip(("hook", "mantra", "meaning", "invite", "ask"), cut, cut[1:])}
    order = ("hook", "mantra", "meaning", "invite", "again", "ask")
    audio, marks, t = [np.zeros(int(LEAD * rate), np.float32)], [], LEAD
    for key in order:
        x = parts["mantra" if key == "again" else key]
        loud = np.flatnonzero(np.abs(x) > 0.012)
        lo, hi = max(0, loud[0] - int(0.1 * rate)), min(len(x), loud[-1] + int(0.25 * rate))
        second = spec["line2"] - spec["cuts"][0] - lo / rate if key in ("mantra", "again") else None
        x, second = tighten(x[lo:hi].copy(), rate, second)
        if key in ("mantra", "again"):  # a little temple echo on the chant only
            x = np.concatenate([x, np.zeros(int(0.2 * rate), np.float32)])
            for delay, level in ((0.11, 0.22), (0.19, 0.12)):
                n = int(delay * rate)
                x[n:] += level * x[:-n].copy()
        marks.append((key, t, len(x) / rate, second))
        audio += [x, np.zeros(int(GAP * rate), np.float32)]
        t += len(x) / rate + GAP
    audio.append(np.zeros(int(TAIL * rate), np.float32))
    return np.concatenate(audio), marks


class Scene:
    def __init__(self, spec: dict):
        pic = Image.open(ROOT / spec["picture"]).convert("RGB")
        big = ImageOps.fit(pic, (int(W * 1.18), int(H * 1.18)), Image.LANCZOS, centering=tuple(spec["focus"]))
        self.big = np.array(big)
        y = np.arange(H, dtype=np.float32)[:, None]
        shade = 1 - 0.78 * np.clip((y - 880) / 300, 0, 1) - 0.45 * np.clip((330 - y) / 260, 0, 1)
        self.shade = cv2.merge([np.repeat((shade * 255).astype(np.uint8), W, 1)] * 3)
        self.tint = np.full((H, W, 3), (34, 12, 4), np.uint8)
        # sun rays, drawn once at quarter size and turned
        rays = np.zeros((480, 480), np.float32)
        yy, xx = np.mgrid[-240:240, -240:240].astype(np.float32)
        r, th = np.hypot(xx, yy), np.arctan2(yy, xx)
        rays = np.clip(np.cos(th * 18), 0, 1) ** 4 * np.clip(1 - r / 240, 0, 1) * np.clip(r / 60, 0, 1)
        self.rays = cv2.GaussianBlur((rays * 80).astype(np.uint8), (0, 0), 3)
        dot = np.zeros((41, 41), np.float32)
        cv2.circle(dot, (20, 20), 6, 1.0, -1, cv2.LINE_AA)
        self.dot = np.clip(cv2.GaussianBlur(dot, (0, 0), 4) * 3 + dot * 0.6, 0, 1)
        rng = np.random.default_rng(7)
        self.motes = rng.random((55, 4))
        self.texts = {
            "head": block([spec["head"]], 74, 900, GOLD),
            "hook": block([spec["hook"]], 66, 700, WHITE),
            "meaning": block([spec["meaning"]], 58, 700, CREAM),
            "invite": block([spec["invite"]], 66, 700, WHITE),
            "ask": block([spec["ask"]], 60, 700, WHITE),
            "sub": block(["🔔 सब्सक्राइब करें".replace("🔔 ", "")], 76, 900, GOLD),
        }
        for i, line in enumerate(spec["mantra"]):
            self.texts[f"m{i}"] = block([line], 64, 800, GOLD, 940)
            self.texts[f"d{i}"] = block([line], 64, 800, (205, 190, 165), 940)

    def frame(self, t: float, total: float, marks: list, level: float) -> np.ndarray:
        p = t / total
        zoom = 1.0 + 0.10 * p + 0.004 * level
        cw, ch = W * 1.18, H * 1.18
        m = np.float32([[zoom / 1.0, 0, W / 2 - zoom * cw / 2 + 14 * math.sin(t * 0.21)], [0, zoom, H / 2 - zoom * ch / 2 + 20 - 40 * p]])
        f = cv2.warpAffine(self.big, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        rot = cv2.getRotationMatrix2D((240, 240), t * 5, 1.0)
        rays = cv2.resize(cv2.warpAffine(self.rays, rot, (480, 480)), (1920, 1920), interpolation=cv2.INTER_LINEAR)
        cx, cy = W // 2, 520
        part = rays[960 - cy:960 - cy + H, 960 - cx:960 - cx + W]
        hh = part.shape[0]
        strength = 0.55 + 0.45 * level
        glow = cv2.merge([cv2.convertScaleAbs(part, alpha=strength), cv2.convertScaleAbs(part, alpha=strength * 0.78), cv2.convertScaleAbs(part, alpha=strength * 0.35)])
        f[:hh] = cv2.add(f[:hh], glow)
        f = cv2.add(cv2.multiply(f, self.shade, scale=1 / 255), cv2.multiply(cv2.bitwise_not(self.shade), self.tint, scale=1 / 255))
        for i, (a, b, c, d) in enumerate(self.motes):
            y = int((b * H - t * (35 + 60 * c)) % H)
            x = int(a * W + 30 * math.sin(t * (0.5 + d) + i))
            if 20 <= x < W - 21 and 20 <= y < H - 21:
                k = (0.35 + 0.65 * abs(math.sin(t * 1.7 * d + i))) * (0.5 + 0.5 * c)
                roi = f[y - 20:y + 21, x - 20:x + 21]
                add = (self.dot[:, :, None] * (np.float32([255, 196, 90]) * k)).astype(np.uint8)
                roi[:] = cv2.add(roi, add)
        fade = lambda start: max(0.0, min(1.0, (t - start) / 0.35))
        paste(f, self.texts["head"], 150)
        current = marks[0]
        for mark in marks:
            if t >= mark[1] - 0.15:
                current = mark
        key, start, secs, second = current
        a = fade(start - 0.15)
        lift = int((1 - a) * 30)
        if key in ("mantra", "again"):
            now = 1 if t - start >= second else 0
            y = 1070
            for i in range(2):
                rgba = self.texts[f"{'m' if i == now else 'd'}{i}"]
                paste(f, rgba, y + lift, a)
                y += rgba.shape[0] + 6
        elif key == "ask":
            paste(f, self.texts["ask"], 1100 + lift, a)
            beat = 1.05 + 0.04 * math.sin(t * 7)
            sub = cv2.resize(self.texts["sub"], None, fx=beat, fy=beat)
            off = (sub.shape[1] - W) // 2
            paste(f, sub[:, off:off + W], 1100 + self.texts["ask"].shape[0] + 20 + lift, a)
        else:
            paste(f, self.texts[key], 1130 + lift, a)
        # a line of light that breathes with the voice
        xs = np.arange(200, 881, 8)
        env = np.sin(np.linspace(0, math.pi, len(xs)))
        ys = 1625 + env * (6 + 60 * level) * np.sin(xs * 0.035 + t * 6) * np.sin(xs * 0.011 - t * 2.3)
        cv2.polylines(f, [np.stack([xs, ys], 1).astype(np.int32)], False, (255, 200, 90), 4, cv2.LINE_AA)
        return f


def render(folder: Path, out: Path | None, music: Path | None = None, stills: Path | None = None, at: list[float] = ()) -> None:
    spec = json.loads((folder / "spec.json").read_text(encoding="utf-8"))
    voice, rate = sf.read(folder / "voice.flac", dtype="float32")
    audio, marks = timeline(spec, voice, rate)
    total = len(audio) / rate
    scene = Scene(spec)
    first = cover(spec)  # the video opens on its thumbnail, for feeds that show a frame
    hop = rate // FPS
    levels = np.array([np.sqrt(np.mean(audio[i * hop:(i + 1) * hop] ** 2)) for i in range(int(total * FPS))])
    levels = np.clip(np.convolve(levels, np.ones(5) / 5, "same") / 0.18, 0, 1)
    if stills:
        stills.mkdir(parents=True, exist_ok=True)
        for t in at:
            Image.fromarray(scene.frame(t, total, marks, float(levels[min(len(levels) - 1, int(t * FPS))]))).save(stills / f"{t:05.1f}.jpg")
        print(f"{total:.1f} s", [(k, round(a, 1)) for k, a, _, _ in marks])
        return
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "voice.wav"
        sf.write(wav, np.clip(audio, -1, 1), rate)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav)]
        if music:
            cmd += ["-stream_loop", "-1", "-i", str(music), "-filter_complex",
                    "[2:a]volume=0.13[b];[1:a][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]"]
        else:
            cmd += ["-filter_complex", "[1:a]loudnorm=I=-15:TP=-1.5[a]"]
        cmd += ["-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(out)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for n in range(len(levels)):
            ff.stdin.write((first if n < FPS // 2 else scene.frame(n / FPS, total, marks, float(levels[n]))).tobytes())
        ff.stdin.close()
        if ff.wait():
            raise SystemExit("ffmpeg failed")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--music", type=Path)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="1,9")
    a = ap.parse_args()
    render(a.folder, a.out, a.music, a.stills, [float(x) for x in a.at.split(",")])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
