"""The thumbnail and the under-90-seconds Facebook cut of Sri Krishna's family line.

    python3 -m channels.stories.toon.krishna_vamsha_extras thumb --audio voice_yt.wav --cues cues_yt.json --out thumb.jpg
    python3 -m channels.stories.toon.krishna_vamsha_extras cut --cues cues.json --work work_meta --out facebook.mp4
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from channels.stories import narration
from channels.stories.toon import krishna_vamsha_film as kf
from channels.stories.toon import vamsha_extras as vx
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera
from channels.stories.toon.film import FPS

# hook, chain, Atri, Yayati, Yadu, Shashabindu, Satvata, Vrishni, Shurasena, Vasudeva, Krishna
KEEP = (0, 1, 2, 5, 6, 8, 14, 15, 18, 19, 20)


def segments(cues: dict, total: float) -> list[tuple[int, int, int, int]]:
    """(scene number, first frame in the scene's file, last, first frame in the whole film) for each piece"""
    cuts = [0.0] + [s - 0.2 for s in cues["starts"][1: len(kf.ORDER) - 1]] + [total]
    frames = [round(c * FPS) for c in cuts[:-1]] + [int(np.ceil(total * FPS))]
    return [(k, 0, frames[k + 1] - frames[k], frames[k]) for k in KEEP]


def thumbnail(film: kf.Film) -> np.ndarray:
    """Krishna with his flute, under the name of the video in large letters"""
    u = film.mark("krishna", 1) + 0.9
    made = film.shot_krishna(film.cut("krishna") + u, u, film.span("krishna"))
    made.eye, made.target = np.asarray(made.eye) + (0.0, 0.1, 0.75), np.asarray(made.target) + (0.0, 0.36, 0.0)
    vp = camera(made.eye, made.target, made.fov)
    image = film.renderer.render([s.arrays() for s in made.soups if s.items], vp, made.eye, made.focus, made.reach, made.look)
    film.shine(image, vp, made)
    shade = np.ones((vf.H, 1), np.float32)
    shade[:760, 0] = np.linspace(0.42, 1.0, 760)
    image = (image.astype(np.float32) * shade[..., None]).astype(np.uint8)

    def paint(d):
        for words, y, size, colour in (("శ్రీకృష్ణుడి", 424, 184, vf.YELLOW), ("వంశవృక్షం", 628, 184, vf.WHITE)):
            f, _ = vf.fitted(words, size, 960)
            d.text((540, y), words, font=f, fill=colour, anchor="mm", stroke_width=16, stroke_fill=(48, 6, 18, 255))
        d.rounded_rectangle([70, 1338, 914, 1494], radius=78, fill=(150, 16, 36, 255), outline=vf.GOLD_T, width=9)
        f, _ = vf.fitted("బ్రహ్మ నుంచి 57 తరాలు", 90, 780)
        d.text((492, 1414), "బ్రహ్మ నుంచి 57 తరాలు", font=f, fill=vf.WHITE, anchor="mm")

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
    image = thumbnail(kf.Film(voice, rate, cues))
    Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB)).save(args.out, quality=90)
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
