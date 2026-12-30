"""2027లో మీ రాశి గెలుపు మంత్రం: one colourful new year video for all 12 rasis (owner, 30 Dec 2026).

Every line on screen lights word by word at the moment it is spoken (words.json from scripts/ci/align_words.py).

  python3 -m channels.stories.gelupu_film --dir out/gelupu --end yt --out out/gelupu/youtube.mp4
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.toon import after_film as af
from channels.stories.toon import trance
from mahanavi.video import rashi_symbols

ROOT = Path(__file__).resolve().parents[2]
STORY = json.loads((Path(__file__).parent / "gelupu_2027.json").read_text(encoding="utf-8"))
FONT = ROOT / "assets/fonts/NotoSansTelugu-Variable.ttf"
W, H, FPS = 1080, 1920, 30
WHITE, GOLD, YELLOW, INK = (255, 255, 255), (255, 208, 70), (255, 238, 90), (30, 6, 30)
COLOURS = [((214, 34, 60), (70, 6, 40)), ((0, 150, 110), (2, 40, 50)), ((236, 120, 0), (90, 20, 10)),
           ((0, 122, 204), (8, 20, 80)), ((232, 90, 10), (110, 10, 30)), ((40, 150, 60), (4, 40, 30)),
           ((200, 40, 140), (50, 8, 60)), ((150, 20, 50), (30, 4, 34)), ((110, 60, 200), (24, 8, 70)),
           ((0, 130, 140), (6, 26, 50)), ((60, 80, 210), (14, 10, 60)), ((10, 140, 180), (20, 14, 80))]
FESTIVE = ((150, 30, 160), (20, 8, 70))


@lru_cache(maxsize=256)
def font(size: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_name("Black")
    return f


def fit(text: str, size: int, width: int) -> ImageFont.FreeTypeFont:
    while font(size).getlength(text) > width:
        size -= 4
    return font(size)


def words_of() -> list[tuple[str, list[list]]]:
    """[(scene key, [[word, start, end], ...])] in the order spoken"""
    out, used = [], 0
    return [(sc["key"], sc["say"].split()) for sc in STORY["scenes"]]


class Film:
    def __init__(self, folder: Path, end: str):
        voice, self.rate = narration.read(str(folder / "aoede_1.wav"))
        words = json.loads((folder / "words.json").read_text(encoding="utf-8"))["1"]
        scenes, used = {}, 0
        for key, said in words_of():
            scenes[key] = words[used: used + len(said)]
            assert [w for w, _, _ in scenes[key]] == said, key
            used += len(said)
        order = [k for k, _ in words_of() if not k.startswith("end_")] + [f"end_{end}"]
        # each scene is its own slice of the reading, cut in the middle of the pauses around it
        keys = [k for k, _ in words_of()]
        pieces, at, self.scenes = [np.zeros(int(0.15 * self.rate), np.float32)], 0.15, []
        for n, key in enumerate(order):
            i = keys.index(key)
            first, last = scenes[key][0][1], scenes[key][-1][2]
            lo = (scenes[keys[i - 1]][-1][2] + first) / 2 if i else 0.0
            hi = (last + scenes[keys[i + 1]][0][1]) / 2 if i + 1 < len(keys) else len(voice) / self.rate
            lo, hi = max(lo, first - 0.45), min(hi, last + 0.55)
            piece = voice[int(lo * self.rate): int(hi * self.rate)].copy()
            fade = int(0.012 * self.rate)
            piece[:fade] *= np.linspace(0, 1, fade)
            piece[-fade:] *= np.linspace(1, 0, fade)
            tail = 1.4 if n == len(order) - 1 else 0.0
            pieces += [piece, np.zeros(int(tail * self.rate), np.float32)]
            times = [(w, at + s - lo, at + e - lo) for w, s, e in scenes[key]]
            self.scenes.append((key, at, at + len(piece) / self.rate + tail, times))
            at += len(piece) / self.rate + tail
        self.voice = np.concatenate(pieces)
        self.length = len(self.voice) / self.rate
        self.end = end
        rng = np.random.default_rng(27)
        self.confetti = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(90, 260), rng.uniform(0, 6.3),
                          tuple(int(v) for v in rng.choice((255, 60, 140, 220), 3))) for _ in range(90)]
        self.bursts = [(rng.uniform(120, W - 120), rng.uniform(160, 700), rng.uniform(0, 2.6),
                        (255, int(rng.integers(120, 240)), int(rng.integers(60, 220)))) for _ in range(9)]

    # ------------------------------------------------ pieces
    @lru_cache(maxsize=24)
    def sky(self, top: tuple, low: tuple) -> Image.Image:
        k = np.linspace(0, 1, H)[:, None, None]
        base = np.array(top, np.float32) * (1 - k) + np.array(low, np.float32) * k
        y, x = np.mgrid[0:H, 0:W]
        glow = np.clip(1 - np.hypot(x - W / 2, y - 560) / 720, 0, 1)[..., None] ** 2
        return Image.fromarray(np.clip(base + glow * 90, 0, 255).astype(np.uint8))

    @lru_cache(maxsize=16)
    def medal(self, r: int) -> Image.Image:
        im = Image.new("RGBA", (440, 440))
        d = ImageDraw.Draw(im)
        d.ellipse([0, 0, 439, 439], fill=GOLD)
        d.ellipse([16, 16, 423, 423], fill=(*COLOURS[r][1], 255))
        d.ellipse([30, 30, 409, 409], outline=GOLD, width=4)
        a = Image.fromarray((rashi_symbols.mask(r, 330) * 255).astype(np.uint8))
        im.paste(Image.new("RGBA", (330, 330), GOLD), (55, 55), a)
        return im

    def party(self, d: ImageDraw.ImageDraw, t: float, many: bool) -> None:
        for x, y, born, colour in self.bursts[: 9 if many else 3]:
            age = ((t + born) % 2.6) / 1.5
            if age >= 1:
                continue
            reach, size = 40 + 210 * (1 - (1 - age) ** 2), max(1.0, 9 * (1 - age))
            for i in range(22):
                a = i * math.tau / 22
                px, py = x + math.cos(a) * reach, y + math.sin(a) * reach + 120 * age * age
                d.ellipse([px - size, py - size, px + size, py + size], fill=colour)
        for x, y, speed, phase, colour in self.confetti[: 90 if many else 45]:
            px, py = x + 30 * math.sin(t * 1.7 + phase), (y + speed * t) % (H + 40) - 20
            wide = 13 * abs(math.cos(t * 4 + phase)) + 3
            d.rectangle([px - wide / 2, py - 7, px + wide / 2, py + 7], fill=colour)

    def line(self, d, text: str, y: float, size: int, fill=WHITE, width: int = 900) -> None:
        f = fit(text, size, width)
        d.text((W / 2, y), text, font=f, fill=fill, anchor="mm", stroke_width=max(5, f.size // 11), stroke_fill=INK)

    def spoken(self, d, times: list, t: float, box: tuple, size: int) -> None:
        """the line as it is read: said words white, the word being said yellow on a chip, the rest faint"""
        x0, y0, x1, y1 = box
        while True:
            f = font(size)
            rows, row, long = [], [], 0.0
            for w, s, e in times:
                wide = f.getlength(w)
                if row and long + f.getlength(" ") + wide > x1 - x0 - 60:
                    rows.append((row, long))
                    row, long = [], 0.0
                long += (f.getlength(" ") if row else 0) + wide
                row.append((w, s, e, wide))
            rows.append((row, long))
            step = size * 1.55
            if step * len(rows) <= y1 - y0 - 30 or size <= 40:
                break
            size -= 4
        d.rounded_rectangle(box, radius=46, fill=(16, 4, 30, 205), outline=GOLD, width=6)
        y = (y0 + y1) / 2 - step * (len(rows) - 1) / 2
        current = max((s for _, s, _ in times if s <= t + 0.04), default=None)
        for row, long in rows:
            x = (x0 + x1) / 2 - long / 2
            for w, s, _e, wide in row:
                if s == current:
                    d.rounded_rectangle([x - 10, y - size * 0.72, x + wide + 10, y + size * 0.72], radius=18, fill=YELLOW)
                    d.text((x, y), w, font=f, fill=INK, anchor="lm")
                else:
                    d.text((x, y), w, font=f, fill=WHITE if current is not None and s < current else (175, 160, 190),
                           anchor="lm")
                x += wide + f.getlength(" ")
            y += step

    # ------------------------------------------------ frame
    def frame(self, t: float) -> Image.Image:
        key, start, stop, times = next((s for s in self.scenes if s[1] <= t < s[2]), self.scenes[-1])
        u = t - start
        rasi = int(key[1:]) if key[0] == "r" else None
        image = self.sky(*(COLOURS[rasi] if rasi is not None else FESTIVE)).copy()
        d = ImageDraw.Draw(image, "RGBA")
        self.party(d, t, rasi is None)
        pop = 1.0 - (1.0 - min(1.0, u / 0.35)) ** 3
        d.rounded_rectangle([200, 232, 880, 342], radius=55, fill=(255, 208, 70, 255))
        d.text((540, 285), "నూతన సంవత్సరం 2027", font=fit("నూతన సంవత్సరం 2027", 58, 620), fill=(90, 8, 30), anchor="mm")
        if rasi is not None:
            name, word, _ = STORY["rasis"][rasi]
            medal = self.medal(rasi)
            size = max(10, int(400 * (0.6 + 0.4 * pop)))
            small = medal.resize((size, size), Image.BILINEAR)
            image.paste(small, (540 - size // 2, 575 - size // 2), small)
            self.line(d, f"{name} రాశి", 840, 84)
            said = next((s for w, s, _ in times[1:2]), start)
            if t >= said - 0.05:
                k = min(1.0, (t - said + 0.05) / 0.25)
                self.line(d, word, 990, int(150 + 60 * (1 - k)), YELLOW, 920)
            self.spoken(d, times[2:], t, (90, 1100, 990, 1460), 58)
            for i in range(12):
                x = 540 + (i - 5.5) * 56
                d.ellipse([x - 13, 1517, x + 13, 1543], fill=GOLD if i <= rasi else (255, 255, 255, 90))
        elif key == "hook":
            self.line(d, "2027", 540, int(300 * (0.7 + 0.3 * pop)), YELLOW)
            self.line(d, "మీ రాశి", 760, 130)
            self.line(d, "గెలుపు మంత్రం", 940, 150, GOLD, 940)
            self.spoken(d, times, t, (90, 1090, 990, 1480), 56)
        elif key == "wish":
            self.line(d, "Happy New Year", 560, 120, WHITE, 940)
            self.line(d, "2027", 790, int(280 + 14 * math.sin(t * 6)), YELLOW)
            self.line(d, "శుభాకాంక్షలు!", 1000, 130, GOLD, 940)
            self.spoken(d, times, t, (90, 1110, 990, 1490), 54)
        else:
            self.line(d, "Happy New Year 2027", 520, 84, YELLOW, 940)
            beat = 1 + 0.05 * math.sin(t * 7)
            if self.end == "yt":
                label, colour = "SUBSCRIBE  🔔".replace("  🔔", ""), (214, 24, 24)
                sub = "సబ్‌స్క్రైబ్ చేయండి"
            else:
                label, colour = "FOLLOW  +", (0, 112, 230)
                sub = "ఫాలో అవ్వండి"
            w, h = 340 * beat, 85 * beat
            d.rounded_rectangle([540 - w, 780 - h, 540 + w, 780 + h], radius=60, fill=colour, outline=WHITE, width=8)
            d.text((540, 780), label, font=font(int(82 * beat)), fill=WHITE, anchor="mm")
            self.line(d, sub, 980, 100)
            self.line(d, "Mahanavi Spirituals", 1100, 60, GOLD)
            self.spoken(d, times, t, (90, 1190, 990, 1470), 56)
        flash = max(0.0, 1 - u / 0.18) if start > 1 else 0.0
        if flash:
            d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(150 * flash)))
        return image


def soundtrack(film: Film) -> np.ndarray:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    p = trance.Part
    wish = next(s[1] for s in film.scenes if s[0] == "wish")
    chords = ("F", "C", "Dm", "Bb")
    parts = [p(0.0, wish, chords, pad=0.9, bright=(0.45, 0.6), arp=0.55, bass=0.35, kick=0.3),
             p(wish, n / rate, chords, pad=1.2, bright=(0.7, 0.9), arp=0.8, bass=0.7, kick=0.7, hats=0.4)]
    hits = [("impact", 0.02, 0.5), ("swell", max(0.0, wish - 1.2), 1.2), ("crash", wish, 0.5)]
    tune = trance.render(n / rate, parts, hits)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-23.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= af.ducking(tune, voice, rate, under=10.0)[:, None]
    track = tune + np.stack([voice, voice], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32)


def thumb(film: Film, out: Path) -> None:
    image = film.sky(*FESTIVE).copy()
    d = ImageDraw.Draw(image, "RGBA")
    film.party(d, 0.8, True)
    d.rounded_rectangle([70, 440, 1010, 1490], radius=70, fill=(20, 4, 40, 215), outline=GOLD, width=12)
    film.line(d, "2027లో", 610, 210, YELLOW, 860)
    film.line(d, "మీ రాశి", 820, 160)
    film.line(d, "గెలుపు", 1030, 230, GOLD, 860)
    film.line(d, "మంత్రం!", 1250, 230, GOLD, 860)
    film.line(d, "తెలుసుకోండి", 1420, 96, WHITE, 820)
    image.save(out, quality=93)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--end", choices=("yt", "meta"), required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--thumb", type=Path)
    ap.add_argument("--stills", type=Path)
    args = ap.parse_args()
    film = Film(args.dir, args.end)
    if args.thumb:
        thumb(film, args.thumb)
    if args.stills:
        for i, t in enumerate((2.5, film.scenes[1][1] + 3, film.scenes[7][1] + 5, film.scenes[-2][1] + 4, film.length - 1)):
            film.frame(t).save(args.stills / f"s{i}.jpg")
    if args.out:
        wav = args.out.with_suffix(".wav")
        import wave
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(trance.RATE)
            w.writeframes((soundtrack(film) * 32767).astype("<i2").tobytes())
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i",
               "-", "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a",
               "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)]
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(math.ceil(film.length * FPS)):
            enc.stdin.write(film.frame(k / FPS).tobytes())
        enc.stdin.close()
        assert enc.wait() == 0
        wav.unlink()
        print(args.out, round(film.length, 1), "s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
