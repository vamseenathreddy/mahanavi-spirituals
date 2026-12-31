"""One long stotra video, 1920x1080: a slowly moving painting on the left, the verse and its meaning on the right.
    python -m channels.mantra_long.render SLUG OUT_DIR [--stills] [--silent]
OUT_DIR holds voice/<key>.flac; writes video.mp4, thumb.jpg, chapters.txt, stills/.
"""
from __future__ import annotations

import argparse
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from channels.mantra_long import plan

ROOT = Path(__file__).resolve().parents[2]
FONT = ROOT / "assets" / "fonts" / "NotoSerifDevanagari.ttf"
W, H, FPS, RATE = 1920, 1080, 24, 24000
PW, PH, PX, PY = 620, 960, 70, 60  # the painting's panel
TX, TW = 760, 1100  # the words' column
GOLD, CREAM, WHITE, DIM = (255, 206, 92), (255, 240, 205), (255, 255, 255), (205, 180, 150)


def font(size, weight):
    f = ImageFont.truetype(str(FONT), size, layout_engine=ImageFont.Layout.RAQM)
    f.set_variation_by_axes([weight, 100])
    return f


def wrap(text, f, width):
    lines, cur = [], ""
    for word in text.replace(" ।", "\u00a0।").replace(" ॥", "\u00a0॥").split(" "):
        trial = f"{cur} {word}".strip()
        if cur and f.getlength(trial) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def fit_rows(lines, size, weight, width, height):
    while True:
        f = font(size, weight)
        rows = [r for line in lines for r in wrap(line, f, width)]
        if len(rows) * size * 1.55 <= height or size <= 30:
            return rows, f, size
        size -= 3


def write(d, lines, size, weight, colour, top, height, x=TX, width=TW):
    """centred in the box; returns where it ended"""
    rows, f, size = fit_rows(lines, size, weight, width, height)
    lh = int(size * 1.55)
    y = top + (height - lh * len(rows)) // 2
    for row in rows:
        d.text((x + width // 2, y + lh // 2), row, font=f, fill=colour, anchor="mm", stroke_width=max(3, size // 16), stroke_fill=(28, 8, 4))
        y += lh
    return y


class Art:
    """one painting prepared: the dark blurred background and the sharp panel, a little larger for slow movement"""

    def __init__(self, path):
        pic = Image.open(ROOT / path).convert("RGB")
        bg = ImageOps.fit(pic, (W // 4, H // 4), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC)
        bg = (np.array(bg).astype(np.float32) * 0.34 + np.float32([22, 6, 4])).clip(0, 255).astype(np.uint8)
        self.bg = bg
        big = ImageOps.fit(pic, (int(PW * 1.16), int(PH * 1.16)), Image.LANCZOS, centering=(0.5, 0.25))
        self.big = np.array(big.filter(ImageFilter.UnsharpMask(2, 80, 2)))


def page(spec, art, kind, idx, done_frac):
    """everything that does not move, for one clip"""
    im = Image.fromarray(art.bg.copy())
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([TX - 30, 40, W - 40, H - 40], 34, fill=None, outline=(120, 84, 30), width=2)
    write(d, [spec["head"]], 46, 800, GOLD, 60, 100)
    d.line([(TX + 200, 172), (TX + TW - 200, 172)], fill=(150, 108, 40), width=3)
    n = len(spec["verses"])
    if kind == "hook":
        write(d, [spec["hook"][idx]], 70, 800, WHITE, 230, 640)
    elif kind in ("intro", "bridge"):
        text = spec["intro"][idx] if kind == "intro" else spec["second" if idx == 0 else "third"]
        write(d, [text], 54, 700, CREAM, 220, 700)
    elif kind in ("verse", "meaning"):
        verse = spec["verses"][idx]
        write(d, [f"श्लोक {idx + 1} / {n}"], 34, 700, DIM, 190, 70)
        if kind == "verse":
            write(d, verse["text"], 62, 800, GOLD, 280, 560)
        else:
            write(d, verse["text"], 40, 700, DIM, 270, 250)
            d.line([(TX + 350, 545), (TX + TW - 350, 545)], fill=(150, 108, 40), width=2)
            write(d, ["अर्थ"], 34, 800, GOLD, 560, 60)
            write(d, [verse["meaning"]], 50, 700, CREAM, 630, 350)
    elif kind in ("path2", "path3"):
        write(d, [f"{'सम्पूर्ण पाठ' if kind == 'path2' else 'अंतिम पाठ'} | श्लोक {idx + 1} / {n}"], 34, 700, DIM, 190, 70)
        write(d, spec["verses"][idx]["text"], 66, 800, GOLD, 280, 440)
        if idx + 1 < n:
            write(d, spec["verses"][idx + 1]["text"], 34, 600, (140, 118, 100), 770, 210)
    else:  # ask
        write(d, [spec["question"]], 54, 800, CREAM, 230, 360)
        d.rounded_rectangle([TX + 250, 660, TX + TW - 250, 800], 40, fill=(190, 20, 30))
        write(d, ["सब्सक्राइब करें"], 62, 900, WHITE, 665, 130)
        write(d, [spec.get("jai", "॥ जय श्री हरि ॥")], 52, 800, GOLD, 850, 110)
    d.rounded_rectangle([TX + 40, H - 70, TX + TW - 40, H - 62], 4, fill=(70, 48, 30))
    d.rounded_rectangle([TX + 40, H - 70, TX + 40 + max(8, int((TW - 80) * done_frac)), H - 62], 4, fill=GOLD)
    return np.array(im)


class Motion:
    def __init__(self):
        dot = np.zeros((31, 31), np.float32)
        cv2.circle(dot, (15, 15), 4, 1.0, -1, cv2.LINE_AA)
        dot = np.clip(cv2.GaussianBlur(dot, (0, 0), 3) * 3 + dot * 0.6, 0, 1)
        self.dot = (dot[:, :, None] * np.float32([255, 196, 90])).astype(np.float32)
        self.motes = np.random.default_rng(7).random((60, 4))
        yy, xx = np.mgrid[-270:270, -270:270].astype(np.float32)
        r, th = np.hypot(xx, yy), np.arctan2(yy, xx)
        rays = np.clip(np.cos(th * 16), 0, 1) ** 4 * np.clip(1 - r / 270, 0, 1)
        self.rays = cv2.GaussianBlur((rays * 90).astype(np.uint8), (0, 0), 3)
        mask = Image.new("L", (PW, PH), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, PW - 1, PH - 1], 40, fill=255)
        self.mask = (np.array(mask) > 127)[:, :, None]

    def frame(self, base, art, t, since, level):
        f = base.copy()
        # turning light behind the painting
        rot = cv2.getRotationMatrix2D((270, 270), t * 6, 1.0)
        rays = cv2.resize(cv2.warpAffine(self.rays, rot, (540, 540)), (1080, 1080), interpolation=cv2.INTER_LINEAR)
        k = 0.45 + 0.4 * level
        part = rays[:, 160:920]
        f[:, :760] = cv2.add(f[:, :760], cv2.merge([cv2.convertScaleAbs(part, alpha=k), cv2.convertScaleAbs(part, alpha=k * 0.75), cv2.convertScaleAbs(part, alpha=k * 0.3)]))
        # the painting, drifting and zooming
        zoom = 1.0 + 0.05 * math.sin(t * 0.11) + 0.05 + 0.006 * level
        cw, ch = PW * 1.16, PH * 1.16
        m = np.float32([[zoom / 1.0, 0, PW / 2 - zoom * cw / 2 + 8 * math.sin(t * 0.23)], [0, zoom, PH / 2 - zoom * ch / 2 + 12 * math.sin(t * 0.17)]])
        panel = cv2.warpAffine(art.big, m, (PW, PH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        fade = min(1.0, since / 0.5)
        roi = f[PY:PY + PH, PX:PX + PW]
        shown = cv2.addWeighted(panel, fade, roi, 1 - fade, 0) if fade < 1 else panel
        np.copyto(roi, shown, where=self.mask)
        cv2.rectangle(f, (PX - 6, PY - 6), (PX + PW + 6, PY + PH + 6), (214, 164, 64), 3, cv2.LINE_AA)
        for i, (a, b, c, d) in enumerate(self.motes):
            y = int((b * H - t * (25 + 45 * c)) % H)
            x = int(a * W + 30 * math.sin(t * (0.5 + d) + i))
            if 15 <= x < W - 16 and 15 <= y < H - 16:
                k = (0.3 + 0.7 * abs(math.sin(t * 1.7 * d + i))) * (0.4 + 0.5 * c)
                r = f[y - 15:y + 16, x - 15:x + 16]
                r[:] = cv2.add(r, (self.dot * k).astype(np.uint8))
        xs = np.arange(TX + 300, TX + TW - 299, 8)
        env = np.sin(np.linspace(0, math.pi, len(xs)))
        ys = 990 + env * (3 + 22 * level) * np.sin(xs * 0.035 + t * 6) * np.sin(xs * 0.011 - t * 2.3)
        cv2.polylines(f, [np.stack([xs, ys], 1).astype(np.int32)], False, (255, 200, 90), 3, cv2.LINE_AA)
        return f


def thumbnail(spec, out):
    pic = Image.open(ROOT / spec["pictures"][0]).convert("RGB")
    im = ImageOps.fit(pic, (1280, 720), Image.LANCZOS).filter(ImageFilter.GaussianBlur(24))
    im = Image.blend(im, Image.new("RGB", im.size, (40, 4, 10)), 0.55)
    face = ImageOps.fit(pic, (500, 720), Image.LANCZOS, centering=(0.5, 0.15))
    im.paste(face, (780, 0))
    d = ImageDraw.Draw(im)

    def line(y, words, size, colour):
        while font(size, 900).getlength(words) > 720:
            size -= 4
        d.text((390, y), words, font=font(size, 900), fill=colour, anchor="mm", stroke_width=max(6, size // 13), stroke_fill=(30, 4, 8))

    line(160, spec["thumb"][0], 150, WHITE)
    line(360, spec["thumb"][1], 150, GOLD)
    d.rounded_rectangle([30, 520, 750, 660], 34, fill=(160, 16, 30), outline=GOLD, width=5)
    line(590, spec["thumb"][2], 66, WHITE)
    im.save(out, quality=92)


def stamp(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def render(slug, out, stills=False, silent=False):
    spec, out = plan.load(slug), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    keys = plan.clips(spec)
    if silent:  # for looking at the pictures without a voice
        audio = {k: np.zeros(int(RATE * max(3, len(text) / 13)), np.float32) for k, (_, text) in keys.items()}
    else:
        audio = {k: sf.read(out / "voice" / f"{k}.flac", dtype="float32")[0] for k in keys}
    seq = plan.sequence(spec, {k: len(x) / RATE for k, x in audio.items()})
    pieces, shots, t = [], [], 0.0
    for key, kind, idx, gap in seq:
        x = audio[key].copy()
        if kind in ("verse", "path2", "path3"):  # a little temple echo on the chant
            x = np.concatenate([x, np.zeros(int(0.25 * RATE), np.float32)])
            for delay, level in ((0.11, 0.2), (0.21, 0.11)):
                n = int(delay * RATE)
                x[n:] += level * x[:-n].copy()
        x = np.concatenate([x, np.zeros(int(gap * RATE), np.float32)])
        shots.append((t, len(x) / RATE, kind, idx))
        pieces.append(x)
        t += len(x) / RATE
    voice = np.concatenate(pieces)
    total = len(voice) / RATE
    print(f"length {stamp(total)}")
    if total < 8 * 60 + 5 and not silent:
        raise SystemExit("shorter than 8 minutes")

    marks = {"hook": "शुरुआत", "intro": "स्तोत्र की कथा", "verse": "अर्थ सहित श्लोक", "path2": "सम्पूर्ण पाठ", "path3": "अंतिम पाठ"}
    chapters, seen = [], set()
    for start, _, kind, _ in shots:
        if kind in marks and kind not in seen:
            seen.add(kind)
            chapters.append(f"{stamp(start)} {marks[kind]}")
    (out / "chapters.txt").write_text("\n".join(chapters), encoding="utf-8")
    thumbnail(spec, out / "thumb.jpg")

    arts = [Art(p) for p in spec["pictures"]]

    def art_of(kind, idx):
        if kind in ("verse", "meaning"):
            return arts[idx % len(arts)]
        if kind in ("path2", "path3"):
            return arts[(idx + (1 if kind == "path2" else 3)) % len(arts)]
        return arts[0 if kind != "intro" else 1 % len(arts)]

    motion = Motion()
    if stills:
        (out / "stills").mkdir(exist_ok=True)
        wanted = {}
        for start, secs, kind, idx in shots:
            wanted.setdefault(kind, (start, secs, idx))
        for kind, (start, secs, idx) in wanted.items():
            art = art_of(kind, idx)
            f = motion.frame(page(spec, art, kind, idx, start / total), art, start + secs / 2, 2.0, 0.4)
            Image.fromarray(f).resize((960, 540)).save(out / "stills" / f"{kind}.jpg", quality=82)

    if silent:
        return
    wav = out / "voice.wav"
    sf.write(wav, np.clip(voice, -1, 1), RATE)
    music = sorted((ROOT / "assets" / "songs").rglob("*.mp3"))
    try:
        from mahanavi.scripts.post_beej_mantra import music_for
        import datetime as dt

        music = [music_for("mantra_sangam", dt.date.fromisoformat(spec["date"]), None)]
    except Exception as exc:  # noqa: BLE001
        print(f"music: {type(exc).__name__}")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav)]
    if music and music[0]:
        cmd += ["-stream_loop", "-1", "-i", str(music[0]), "-filter_complex",
                "[2:a]volume=0.10[b];[1:a][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]"]
    else:
        cmd += ["-filter_complex", "[1:a]loudnorm=I=-15:TP=-1.5[a]"]
    cmd += ["-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.2f}", "-movflags", "+faststart", str(out / "video.mp4")]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    hop = RATE // FPS
    n_frames = int(total * FPS)
    levels = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2)) for i in range(n_frames)])
    levels = np.clip(np.convolve(levels, np.ones(5) / 5, "same") / 0.18, 0, 1)
    shot, base, art = -1, None, None
    for n in range(n_frames):
        t = n / FPS
        while shot + 1 < len(shots) and t >= shots[shot + 1][0]:
            shot += 1
            start, secs, kind, idx = shots[shot]
            art = art_of(kind, idx)
            base = page(spec, art, kind, idx, start / total)
        ff.stdin.write(motion.frame(base, art, t, t - shots[shot][0], float(levels[n])).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    wav.unlink()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slug")
    ap.add_argument("out")
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--silent", action="store_true")
    a = ap.parse_args()
    render(a.slug, a.out, a.stills, a.silent)
