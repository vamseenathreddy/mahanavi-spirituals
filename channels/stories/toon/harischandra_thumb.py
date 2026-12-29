"""The cover of the Harishchandra story: everything that matters sits inside y 430 to 1490, so the 1:1, 4:5 and 3:4
crops of the three platforms all keep it.

  python3 -m channels.stories.toon.harischandra_thumb --dir out/hari --out out/hari/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import harischandra_film as hf
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera
from channels.stories.toon.film import put


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = hf.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = film.stage(1.0, vf.BLOOD, (0.0, 1.5, 5.4), (0.0, 1.5, 5.4), 1.0)
    film.night(shot, 1.3)
    shot.add(put(hf.poor(0.0, "chest", "hold", keeper=True, nod=0.22), (-0.52, 0, 0.45), 0.35, 1.02))
    shot.add(put(hf.queen(0.0, royal=False, sad=1.0, smile=0.0, tears=1.0, nod=0.12, left="chest", right="chest"),
                 (0.55, 0, 0.5), -0.35, 1.04))
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    film.shine(frame, vp, shot)
    image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")

    shade = np.zeros((1920, 1080, 4), np.uint8)
    shade[..., 3] = (np.clip((np.arange(1920) - 980) / 280, 0, 1) * 170).astype(np.uint8)[:, None]
    image.alpha_composite(Image.fromarray(shade, "RGBA"))
    d = ImageDraw.Draw(image)

    def line(text: str, y: int, size: int, fill) -> None:
        f, size = vf.fitted(text, size, 920)
        d.text((540, y), text, font=f, fill=fill, anchor="mm", stroke_width=max(6, size // 9), stroke_fill=vf.INKED)

    f, _ = vf.fitted("సత్య హరిశ్చంద్రుడు", 100, 860)
    wide = f.getlength("సత్య హరిశ్చంద్రుడు") + 100
    d.rounded_rectangle([540 - wide / 2, 450, 540 + wide / 2, 610], radius=80, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 526), "సత్య హరిశ్చంద్రుడు", font=f, fill=vf.YELLOW, anchor="mm", stroke_width=4, stroke_fill=vf.INKED)
    line("రాజ్యం పోయింది...", 1155, 104, vf.WHITE)
    line("బిడ్డనూ కోల్పోయాడు...", 1290, 104, hf.PINK)
    line("మాట తప్పలేదు!", 1412, 146, vf.YELLOW)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
