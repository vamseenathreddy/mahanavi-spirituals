"""The thumbnail and the under-90-seconds Facebook cut of the Sri Venkateswara film.

    python3 -m channels.stories.toon.srivaru_extras thumb --audio voice_yt.wav --cues cues_yt.json --out thumb.jpg
    python3 -m channels.stories.toon.srivaru_extras cut --cues cues.json --work work_meta --out facebook.mp4
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from channels.stories import narration
from channels.stories.toon import srivaru_film as sf
from channels.stories.toon import vamsha_extras as vx
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera
from channels.stories.toon.film import FPS

# all but the potter (6), the clay pot (7) and Annamayya (9)
KEEP = (0, 1, 2, 3, 4, 5, 8, 10, 11)


def segments(cues: dict, total: float) -> list[tuple[int, int, int, int]]:
    """(scene number, first frame in the scene's file, last, first frame in the whole film) for each piece"""
    cuts = [0.0] + [s - 0.2 for s in cues["starts"][1: len(sf.ORDER) - 1]] + [total]
    frames = [round(c * FPS) for c in cuts[:-1]] + [int(np.ceil(total * FPS))]
    return [(k, 0, frames[k + 1] - frames[k], frames[k]) for k in KEEP]


def thumbnail(film: sf.Film) -> np.ndarray:
    """the Lord in his sanctum under the name of the video"""
    made = film.sanctum(1.0, (0.0, 1.75, 3.9), (0.0, 1.72, 0.0), 40)
    vp = camera(made.eye, made.target, made.fov)
    image = film.renderer.render([s.arrays() for s in made.soups if s.items], vp, made.eye, made.focus, made.reach, made.look)
    film.shine(image, vp, made)

    def paint(d):
        for words, y, size, colour in (("తిరుమల శ్రీవారు", 1180, 140, vf.YELLOW), ("భక్తి విశేషాలు", 1350, 130, vf.WHITE)):
            f, _ = vf.fitted(words, size, 800)
            d.text((510, y), words, font=f, fill=colour, anchor="mm", stroke_width=16, stroke_fill=(48, 6, 18, 255))

    vf.layer(paint).over(image, 1.0)
    return image


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("thumb", "cut"))
    ap.add_argument("--audio", type=Path)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--work", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    cues = json.loads(args.cues.read_text(encoding="utf-8"))
    if args.what == "cut":
        vx.segments = segments
        print(f"{args.out}: {vx.short_cut(cues, args.work, args.out):.1f} s")
        return 0
    voice, rate = narration.read(str(args.audio))
    image = thumbnail(sf.Film(voice, rate, cues))
    Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB)).save(args.out, quality=90)
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
