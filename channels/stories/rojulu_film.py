"""2027 లో మీ రాశికి ఎన్ని రోజులు అనుకూలం (owner, 1 Jan 2027): ranked bars of the days Jupiter or Saturn sits in a
favourable house from each moon sign in 2027 (Lahiri, Swiss Ephemeris). Rows fill from the bottom up; Leo comes last.

  python3 -m channels.stories.rojulu_film --dir out/rojulu --end yt --out out/rojulu/youtube.mp4
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw

from channels.stories import swabhavam_film as sf

g = sf.g
STORY = json.loads((Path(__file__).parent / "rojulu_2027.json").read_text(encoding="utf-8"))
sf.STORY = g.STORY = STORY
TOP, ROW, BG = sf.TOP, sf.ROW, sf.BG
NAMES = [r[0] for r in STORY["rasis"]]
DAYS = [int(r[1]) for r in STORY["rasis"]]
RANK = sorted(range(12), key=lambda i: -DAYS[i])
SHOW = {s["key"]: [NAMES.index(n) for n in s.get("show", [])] for s in STORY["scenes"]}
ORDER = [s["key"] for s in STORY["scenes"]]


def shade(days: int) -> tuple:
    return (34, 176, 98) if days >= 240 else (232, 158, 30) if days >= 170 else (222, 48, 48)


class Film(sf.Film):
    def board(self, t: float, lit: list, shown: set) -> Image.Image:
        image = Image.new("RGB", (g.W, g.H), BG)
        image.paste(self.head(int(t * 12) % len(self.wheel)), (0, 0))
        d = ImageDraw.Draw(image, "RGBA")
        d.rounded_rectangle([60, 382, 950, 570], radius=45, fill=(14, 2, 24, 240), outline=g.GOLD, width=8)
        for text, y, size, ink in (("2027లో మీ రాశికి", 436, 68, g.WHITE), ("ఎన్ని రోజులు అనుకూలం?", 520, 82, g.YELLOW)):
            d.text((505, y), text, font=g.fit(text, size, 840), fill=ink, anchor="mm", stroke_width=6, stroke_fill=g.INK)
        for row, i in enumerate(RANK):
            y, on = TOP + row * ROW, i in lit
            d.rounded_rectangle([60, y - 31, 950, y + 31], radius=22,
                                fill=g.YELLOW if on else (255, 255, 255, 26 if row % 2 else 12))
            d.rounded_rectangle([385, y - 13, 820, y + 13], radius=13, fill=(255, 255, 255, 45))
            if i in shown:
                d.ellipse([70, y - 27, 124, y + 27], fill=(*g.COLOURS[i][0], 255))
                mark = self.medal(i).resize((60, 60), Image.LANCZOS)
                image.paste(mark, (67, y - 30), mark)
                d.text((142, y), NAMES[i], font=g.fit(NAMES[i], 44, 230), fill=g.INK if on else g.WHITE, anchor="lm")
                d.rounded_rectangle([385, y - 13, 385 + int(435 * DAYS[i] / 365), y + 13], radius=13, fill=shade(DAYS[i]))
                d.text((932, y), str(DAYS[i]), font=g.font(46), fill=g.INK if on else g.WHITE, anchor="rm")
            else:
                d.text((142, y), "? ? ?", font=g.font(42), fill=(255, 255, 255, 140), anchor="lm")
                d.text((932, y), "??", font=g.font(44), fill=(255, 255, 255, 140), anchor="rm")
        return image

    def frame(self, t: float) -> Image.Image:
        key, start, stop, times = next((s for s in self.scenes if s[1] <= t < s[2]), self.scenes[-1])
        here = ORDER.index(key)
        shown = {i for k in ORDER[:here] for i in SHOW[k]}
        lit = []
        if SHOW[key]:
            told = times[1][1] if len(times) > 1 else start
            lit = SHOW[key]
            if t >= told - 0.05:
                shown |= set(lit)
        image = self.board(t, lit, shown)
        d = ImageDraw.Draw(image, "RGBA")
        if key.startswith("end_"):
            beat = 1 + 0.05 * math.sin(t * 7)
            label, colour = ("SUBSCRIBE", (214, 24, 24)) if self.end == "yt" else ("FOLLOW  +", (0, 112, 230))
            d.rounded_rectangle([505 - 300 * beat, 290 - 62 * beat, 505 + 300 * beat, 290 + 62 * beat], radius=60,
                                fill=colour, outline=g.WHITE, width=8)
            d.text((505, 290), label, font=g.font(int(70 * beat)), fill=g.WHITE, anchor="mm")
        self.foot(image, times, t)
        ImageDraw.Draw(image).text((505, 1592), "2027 లో గురువు లేదా శని అనుకూలంగా ఉన్న రోజులు (లాహిరి)", font=g.font(26),
                                   fill=(190, 170, 200), anchor="mm")
        return image


def soundtrack(film: Film):
    rate = g.trance_rate if hasattr(g, "trance_rate") else sf.trance.RATE
    trance = sf.trance
    voice = g.resample_poly(film.voice, rate, film.rate).astype(g.np.float32)
    n = len(voice)
    p = trance.Part
    top = next(s[1] for s in film.scenes if s[0] == "i")
    chords = ("Dm", "Bb", "F", "C")
    parts = [p(0.0, top, chords, pad=0.9, bright=(0.4, 0.7), arp=0.6, bass=0.45, kick=0.4),
             p(top, n / rate, chords, pad=1.2, bright=(0.7, 0.9), arp=0.8, bass=0.7, kick=0.6, hats=0.4)]
    hits = [("impact", 0.02, 0.8), ("swell", max(0.0, top - 1.2), 1.0), ("crash", top, 0.5)]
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
    image = film.board(0.0, [], set())  # the cover must not give the answers away
    d = ImageDraw.Draw(image, "RGBA")
    d.rounded_rectangle([70, 1412, 940, 1560], radius=70, fill=(214, 24, 24), outline=g.WHITE, width=7)
    d.text((505, 1485), "ఒక రాశికి 35 రోజులే!", font=g.fit("ఒక రాశికి 35 రోజులే!", 96, 800), fill=g.WHITE, anchor="mm")
    image.save(out, quality=93)


sf.Film, sf.thumb, sf.soundtrack = Film, thumb, soundtrack

if __name__ == "__main__":
    raise SystemExit(sf.main())
