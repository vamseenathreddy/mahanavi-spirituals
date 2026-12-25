"""Two rashis together: their star figures side by side in space, joined by a glowing heart. Uses scenic_film's words and sound.

  python3 -m channels.stories.toon.pair_film --wav pair.wav --cues pair.json --stills DIR --at 1,12   (or --out film.mp4)
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np

from channels.stories import narration
from channels.stories.toon import scenic_film as sf
from channels.stories.toon import space_sky as space
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.film import FPS, ease, encode
from channels.stories.toon.make_pair_story import PAIRS
from mahanavi.video.rashi_2027_table import font

NAMES = ("మేషం", "వృషభం", "మిథునం", "కర్కాటకం", "సింహం", "కన్య", "తుల", "వృశ్చికం", "ధనుస్సు", "మకరం", "కుంభం", "మీనం")
LEFT, RIGHT = (90, 955, 330, 230), (660, 955, 330, 230)


def heart(image, t: float, x: float) -> None:
    """a heart between the two, with a thread of light to each side"""
    e = ease(x)
    if e <= 0:
        return
    for end in (430, 650):
        stop = int(540 + (end - 540) * e)
        cv2.line(image, (540, 1070), (stop, 1070), (150, 120, 255), 5, cv2.LINE_AA)
        space.glow(image, int(540 + (end - 540) * ((t * 0.8) % 1)), 1070, 34, (170, 150, 255), e)
    size = (4.6 + 0.45 * math.sin(t * 5)) * e
    a = np.linspace(0, math.tau, 90)
    pts = np.stack([16 * np.sin(a) ** 3, -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a))], axis=1)
    pts = (pts * size + (540, 1062)).astype(np.int32)
    space.glow(image, 540, 1070, 150, (90, 60, 220), e)
    cv2.fillPoly(image, [pts], (80, 60, 235), cv2.LINE_AA)
    cv2.polylines(image, [pts], True, (170, 215, 255), 4, cv2.LINE_AA)


def name_layer(a: int, b: int):
    def paint(d):
        for x, r in ((255, a), (795, b)):
            size = 86
            while font(size, 800).getlength(NAMES[r]) > 300:
                size -= 2
            d.text((x, 1290), NAMES[r], font=font(size, 800), fill=sf.WHITE, anchor="mm", stroke_width=8, stroke_fill=sf.INK)
    return vf.layer(paint)


class PairFilm(sf.Film):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.names = [name_layer(p[0], p[1]) for p in PAIRS]

    def picture(self, k: int, t: float) -> np.ndarray:
        name, u = self.order[k], t - self.cuts[k]
        image = space.sky(t, 2)
        x = min(1.0, u / 1.1)
        if name.startswith("p"):
            n = int(name[1:]) - 1
            a, b = PAIRS[n][:2]
            was = PAIRS[n - 1][:2] if n else ((a - 1) % 12, (b - 1) % 12)
            space.constellation(image, vf.stamp, t, was[0], a, x, LEFT)
            space.constellation(image, vf.stamp, t, was[1], b, x, RIGHT)
            self.names[n].over(image, ease(u / 0.6))
        else:  # the opening and the last word: the signs keep changing on both sides
            step = t * 0.9
            for box, shift in ((LEFT, 0), (RIGHT, 6)):
                space.constellation(image, vf.stamp, t, (int(step) + shift) % 12, (int(step) + shift + 1) % 12,
                                    min(1.0, (step % 1) * 1.6), box)
        heart(image, t, min(1.0, max(0.0, u - 0.5) / 0.7))
        return image


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", type=Path, default=Path("channels/stories/rashi_pairs.json"))
    ap.add_argument("--wav", type=Path, required=True)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    scenes = json.loads(args.story.read_text(encoding="utf-8"))["scenes"]
    voice, rate = narration.read(str(args.wav))
    film = PairFilm("pair", voice, rate, json.loads(args.cues.read_text(encoding="utf-8")), scenes)
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for t in (float(v) for v in args.at.split(",")):
            cv2.imwrite(str(args.stills / f"pair_{t:06.1f}.jpg"), film.frame(t))
        return 0
    silent, wav = args.out.with_name(f"silent_{args.out.name}"), args.out.with_suffix(".track.wav")
    encode(film, 0, int(film.length * FPS), silent)
    track, out_rate = sf.soundtrack("pair", film)
    vf.write_stereo(wav, track, out_rate)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-c:v", "copy", "-af",
                    "loudnorm=I=-16:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-shortest", str(args.out)], check=True)
    silent.unlink()
    wav.unlink()
    print(args.out, round(film.length, 1), "seconds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
