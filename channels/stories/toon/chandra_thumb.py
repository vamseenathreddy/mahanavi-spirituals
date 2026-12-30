"""Cover of the Chandra vamsham video: all that matters sits inside y 430 to 1490, so every platform's crop keeps it.

  python3 -m channels.stories.toon.chandra_thumb --dir out/chandra --out out/chandra/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import chandra_film as cf
from channels.stories.toon import ravana_film as rf
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera
from channels.stories.toon.film import Shot


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = cf.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = Shot((0.0, 1.55, 5.0), (0.0, 1.05, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
    shot.look = vf.BLOOD
    film.court(shot, 1.0)
    shot.add(cf.put(film.krishna(1.0), (-0.55, 0, 0.3), 0.3, 1.02))
    shot.add(cf.put(cf.king(1.0, "hold", "raise", (170, 50, 40)), (0.55, 0, 0.3), -0.3, 1.02), film.moon(1.0))
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    film.shine(frame, vp, shot)
    image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(image)

    def line(text: str, y: int, size: int, fill) -> None:
        f, size = vf.fitted(text, size, 920)
        d.text((540, y), text, font=f, fill=fill, anchor="mm", stroke_width=max(6, size // 9), stroke_fill=vf.INKED)

    d.rounded_rectangle([190, 440, 890, 610], radius=80, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 525), "చంద్ర వంశం", font=vf.fitted("చంద్ర వంశం", 108, 620)[0], fill=vf.YELLOW, anchor="mm",
           stroke_width=4, stroke_fill=vf.INKED)
    line("కృష్ణుడు, పాండవులు", 1200, 104, vf.WHITE)
    line("ఒకే వంశమా?", 1340, 148, vf.YELLOW)
    line("భారతదేశానికి ఆ పేరు ఎలా?", 1455, 74, rf.PINK)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
