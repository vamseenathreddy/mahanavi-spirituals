"""Short puranic love stories for Instagram (owner, 2026-12-29). One engine: the words, headings and captions come
from the story's JSON, the sets from katha_<story>.py. Posts nothing.

  python3 -m channels.stories.toon.katha_film STORY --timing --takes out/STORY --out out/STORY
  python3 -m channels.stories.toon.katha_film STORY --dir out/STORY --end meta --out out/STORY/meta.mp4
  python3 -m channels.stories.toon.katha_film STORY --thumb out/STORY/thumb.jpg --dir out/STORY
"""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import after_film as af
from channels.stories.toon import harischandra_timing as timing
from channels.stories.toon import ravana_film as rf
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera

COLOURS = {"Y": vf.YELLOW, "W": vf.WHITE, "P": rf.PINK}


class Base(rf.Film):
    scenes: list = []

    def texts(self) -> None:
        for s in self.scenes:
            key = s["key"]
            if key not in self.order:
                continue
            self.say(key, 0.0, None, af.title(s["head"]))
            self.chain_of(key, [(0.0 if i == 0 else self.mark(key, i) - 0.1, text, 112 if len(text) < 16 else 96, COLOURS[c])
                                for i, (text, c) in enumerate(s["caps"])])


def cover(film, out: Path, spec: dict) -> None:
    shot = film.cover_shot()
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    film.shine(frame, vp, shot)
    image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(image)
    name, one, two = spec["cover"]
    d.rounded_rectangle([130, 440, 950, 610], radius=80, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 525), name, font=vf.fitted(name, 100, 740)[0], fill=vf.YELLOW, anchor="mm", stroke_width=4,
           stroke_fill=vf.INKED)
    for text, y, size, colour in ((one, 1270, 112, vf.WHITE), (two, 1420, 132, vf.YELLOW)):
        f, size = vf.fitted(text, size, 920)
        d.text((540, y), text, font=f, fill=colour, anchor="mm", stroke_width=max(6, size // 9), stroke_fill=vf.INKED)
    image.convert("RGB").save(out, quality=93)


def main() -> int:
    name = sys.argv.pop(1)
    story = Path(__file__).parents[1] / f"{name}.json"
    spec = json.loads(story.read_text(encoding="utf-8"))
    if "--timing" in sys.argv:
        sys.argv.remove("--timing")
        timing.STORY, timing.GAP = story, 0.25
        return timing.main()
    film = importlib.import_module(f"channels.stories.toon.katha_{name}").Film
    film.scenes = spec["scenes"]
    if "--thumb" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--thumb") + 1])
        at = Path(sys.argv[sys.argv.index("--dir") + 1])
        voice, rate = narration.read(str(at / "voice_meta.wav"))
        cover(film(voice, rate, json.loads((at / "cues_meta.json").read_text(encoding="utf-8")), 2.0), out, spec)
        return 0
    af.Film, af.soundtrack = film, rf_soundtrack
    return af.main()


def rf_soundtrack(film):
    """soft and warm under a love story; the darker chords under its trial"""
    import numpy as np
    from scipy.signal import resample_poly

    from channels.stories.toon import trance

    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    bright, dark = ("F", "C", "Dm", "Bb"), ("Dm", "Bb", "Gm", "Am")
    cuts = [*film.cuts[:-1], n / rate]
    trial = set(getattr(film, "trial", ()))
    parts = [trance.Part(cuts[i], cuts[i + 1], dark if key in trial else bright, pad=1.2, bright=(0.3, 0.7), arp=0.5,
                         bass=0.35) for i, key in enumerate(film.order)]
    hits = [("impact", 0.02, 0.45), ("swell", cuts[-3], 1.2)]
    music = trance.render(n / rate, parts, hits)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music *= 10 ** (-23.0 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    music *= af.ducking(music, voice, rate, under=10.0)[:, None]
    track = music + np.stack([voice + 0.10 * af.room(voice, rate, 41), voice + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


if __name__ == "__main__":
    raise SystemExit(main())
