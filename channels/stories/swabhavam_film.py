"""12 రాశుల అసలు శక్తి: the whole list stays on screen, each row lights as it is spoken, under a turning 3D rasi wheel
(owner, 30 Dec 2026). Wheel frames come from Blender and sit in <dir>/chakra/.

  python3 -m channels.stories.swabhavam_film --dir out/swabhavam --end yt --out out/swabhavam/youtube.mp4
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import wave
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw

from channels.stories import gelupu_film as g
from channels.stories.toon import trance

STORY = json.loads((Path(__file__).parent / "swabhavam.json").read_text(encoding="utf-8"))
g.STORY = STORY
TOP, ROW = 612, 68  # clear of the app's buttons on the right and the caption at the bottom; first row's centre and the rows' pitch
BG = (44, 6, 52)


class Film(g.Film):
    def __init__(self, folder: Path, end: str):
        super().__init__(folder, end)
        self.wheel = sorted((folder / "chakra").glob("f*.png"))

    @lru_cache(maxsize=80)
    def head(self, k: int) -> Image.Image:
        im = Image.open(self.wheel[k]).convert("RGB").resize((1080, 600), Image.LANCZOS)
        fade = Image.linear_gradient("L").resize((1080, 170))
        im.paste(Image.new("RGB", (1080, 170), BG), (0, 430), fade)
        return im

    def board(self, t: float, lit: int | None, shown: int, big: bool) -> Image.Image:
        """the header and the list; rows below `shown` have not had their percentage yet"""
        image = Image.new("RGB", (g.W, g.H), BG)
        image.paste(self.head(int(t * 12) % len(self.wheel)), (0, 0))
        d = ImageDraw.Draw(image, "RGBA")
        d.rounded_rectangle([60, 430, 950, 562], radius=45, fill=(14, 2, 24, 240), outline=g.GOLD, width=8)
        d.text((505, 496), "12 రాశుల అసలు శక్తి", font=g.fit("12 రాశుల అసలు శక్తి", 100, 830), fill=g.YELLOW,
               anchor="mm", stroke_width=6, stroke_fill=g.INK)
        for i, (name, word, pct, _) in enumerate(STORY["rasis"]):
            y, on = TOP + i * ROW, i == lit
            d.rounded_rectangle([60, y - 31, 950, y + 31], radius=22,
                                fill=g.YELLOW if on else (255, 255, 255, 26 if i % 2 else 12))
            ink = g.INK if on else g.WHITE
            d.ellipse([70, y - 27, 124, y + 27], fill=(*g.COLOURS[i][0], 255))
            mark = self.medal(i).resize((60, 60), Image.LANCZOS)
            image.paste(mark, (67, y - 30), mark)
            d.text((142, y), name, font=g.fit(name, 44, 245), fill=ink, anchor="lm")
            d.text((405, y), word, font=g.fit(word, 44, 370), fill=ink if on else g.GOLD, anchor="lm")
            if i < shown or big:
                d.text((930, y), f"{pct}%", font=g.font(46), fill=ink if on else (120, 255, 170), anchor="rm")
            else:
                d.text((930, y), "??%", font=g.font(46), fill=(255, 255, 255, 150), anchor="rm")
        return image

    def foot(self, image: Image.Image, times: list, t: float) -> None:
        self.spoken(ImageDraw.Draw(image, "RGBA"), times, t, (60, 1402, 950, 1560), 42)

    def frame(self, t: float) -> Image.Image:
        key, start, stop, times = next((s for s in self.scenes if s[1] <= t < s[2]), self.scenes[-1])
        u = t - start
        rasi = int(key[1:]) if key[0] == "r" else None
        if rasi is not None:
            told = times[1][1] if len(times) > 1 else start
            image = self.board(t, rasi, rasi + (1 if t >= told - 0.05 else 0), False)
        elif key == "hook":
            image = self.board(t, 7 if u > (stop - start) * 0.62 else None, 0, False)
        else:
            image = self.board(t, None, 12, True)
        d = ImageDraw.Draw(image, "RGBA")
        if key.startswith("end_"):
            beat = 1 + 0.05 * math.sin(t * 7)
            label, colour = ("SUBSCRIBE", (214, 24, 24)) if self.end == "yt" else ("FOLLOW  +", (0, 112, 230))
            d.rounded_rectangle([505 - 300 * beat, 335 - 62 * beat, 505 + 300 * beat, 335 + 62 * beat], radius=60,
                                fill=colour, outline=g.WHITE, width=8)
            d.text((505, 335), label, font=g.font(int(70 * beat)), fill=g.WHITE, anchor="mm")
        if key == "wish":
            self.party(d, t, True)
        self.foot(image, times, t)
        ImageDraw.Draw(image).text((505, 1592), "శాతాలు సరదా అంచనా మాత్రమే", font=g.font(26), fill=(190, 170, 200), anchor="mm")
        return image


def soundtrack(film: Film):
    rate = trance.RATE
    voice = g.resample_poly(film.voice, rate, film.rate).astype(g.np.float32)
    n = len(voice)
    p = trance.Part
    wish = next(s[1] for s in film.scenes if s[0] == "wish")
    chords = ("Dm", "Bb", "F", "C")
    parts = [p(0.0, wish, chords, pad=0.9, bright=(0.4, 0.7), arp=0.6, bass=0.45, kick=0.4),
             p(wish, n / rate, chords, pad=1.2, bright=(0.7, 0.9), arp=0.8, bass=0.7, kick=0.6, hats=0.4)]
    hits = [("impact", 0.02, 0.8), ("swell", max(0.0, film.scenes[8][1] - 1.2), 1.0), ("impact", film.scenes[8][1], 0.6),
            ("crash", wish, 0.5)]
    tune = trance.render(n / rate, parts, hits)[:n]
    tune = g.np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-23.0 / 20) / (float(g.np.sqrt(g.np.mean(tune**2))) or 1.0)
    tune *= g.af.ducking(tune, voice, rate, under=10.0)[:, None]
    track = tune + g.np.stack([voice, voice], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (g.np.linspace(1, 0, edge, dtype=g.np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(g.np.abs(track).max()) or 1.0))
    return track.astype(g.np.float32)


def thumb(film: Film, out: Path) -> None:
    image = film.board(0.0, None, 0, False)  # the cover must not give the percentages away
    d = ImageDraw.Draw(image, "RGBA")
    d.rounded_rectangle([90, 1415, 920, 1550], radius=65, fill=(214, 24, 24), outline=g.WHITE, width=7)
    d.text((505, 1482), "మీ రాశికి ఎంత శాతం?", font=g.fit("మీ రాశికి ఎంత శాతం?", 74, 770), fill=g.WHITE, anchor="mm")
    image.save(out, quality=93)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--end", choices=("yt", "meta"), default="yt")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--thumb", type=Path)
    ap.add_argument("--stills", type=Path)
    a = ap.parse_args()
    film = Film(a.dir, a.end)
    if a.thumb:
        thumb(film, a.thumb)
    if a.stills:
        for i, t in enumerate((3.0, film.scenes[6][1] + 3, film.scenes[11][1] + 3, film.length - 1.5)):
            film.frame(t).save(a.stills / f"s{i}.jpg")
    if a.out:
        wav = a.out.with_suffix(".wav")
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(trance.RATE)
            w.writeframes((soundtrack(film) * 32767).astype("<i2").tobytes())
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{g.W}x{g.H}", "-r", "30", "-i",
               "-", "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a",
               "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(a.out)]
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(math.ceil(film.length * 30)):
            enc.stdin.write(film.frame(k / 30).tobytes())
        enc.stdin.close()
        assert enc.wait() == 0
        wav.unlink()
        print(a.out, round(film.length, 1), "s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
