"""An old sage reads the day's muhurtas, rasi phalalu, a Gita sloka or a life truth (owner, 2026-12-25): a large card
of words on top, timed to his voice, and the sage in a toon set below. Nothing here posts anything.

  python3 -m channels.stories.toon.pravachanam_film --kind muhurta --dir out/pravachanam --stills DIR --at 1,8
  python3 -m channels.stories.toon.pravachanam_film --kind muhurta --dir out/pravachanam --out film.mp4
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.toon import cast, homes, trance
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Renderer, Soup, ball, bead, box, camera, place, rgb, tube, v3
from channels.stories.toon.film import FPS, Shot, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from mahanavi.video.rashi_2027_table import font

W, H = 1080, 1920
TOP, BOTTOM, LEFT, RIGHT = 292, 975, 40, 946
WHITE, YELLOW, GOLD = (255, 255, 255, 255), (255, 214, 64, 255), (232, 178, 60, 255)
INK = (40, 4, 14, 255)
CARD = {"muhurta": (88, 10, 30), "rasi": (30, 18, 74), "gita": (92, 30, 8), "satyam": (8, 46, 52)}
LOOKS = {"muhurta": vf.GOLDEN, "rasi": vf.COSMIC, "gita": vf.BLOOD, "satyam": vf.NIGHT}


def wrap(text: str, f, width: float) -> list[str]:
    out = []
    for given in text.split("\n"):
        line = ""
        for word in given.split():
            trial = f"{line} {word}".strip()
            if line and f.getlength(trial) > width:
                out.append(line)
                line = word
            else:
                line = trial
        out.append(line)
    return out


def largest(text: str, width: float, height: float, top: int, keep_lines: bool) -> tuple[int, list[str]]:
    """the biggest size at which the words fit the box; keep_lines: never break a given line"""
    for size in range(top, 27, -2):
        f = font(size, 800)
        lines = text.split("\n") if keep_lines else wrap(text, f, width)
        if max(f.getlength(x) for x in lines) <= width and len(lines) * size * 1.32 <= height:
            return size, lines
    return 28, wrap(text, font(28, 800), width)


def card(kind: str, head: str, big: str, small: str):
    cx = (LEFT + RIGHT) / 2
    if " - " in big and "\n" not in big:  # one time range: two tall lines read far better than one wide one
        start, end = big.split(" - ")
        big = f"{start} నుంచి\n{end} వరకు"

    def paint(d):
        base = CARD[kind]
        d.rounded_rectangle([LEFT, TOP, RIGHT, BOTTOM], radius=48, fill=(*base, 236), outline=WHITE, width=6)
        d.rounded_rectangle([LEFT + 14, TOP + 14, RIGHT - 14, BOTTOM - 14], radius=38, outline=GOLD, width=4)
        size, lines = largest(head, 820, 100, 68, True)
        d.text((cx, TOP + 82), lines[0], font=font(size, 800), fill=YELLOW, anchor="mm")
        d.line([(LEFT + 90, TOP + 148), (RIGHT - 90, TOP + 148)], fill=GOLD, width=4)
        under = len(small) > 60  # a long meaning is the main thing on the card
        room_for_big = 130 if under else (355 if small else 490)
        keep = "\n" in big or len(big) < 16
        size, lines = largest(big, 850, room_for_big, 190, keep)
        mid = TOP + 160 + room_for_big / 2 + 6
        for i, line in enumerate(lines):
            d.text((cx, mid + (i - (len(lines) - 1) / 2) * size * 1.3), line, font=font(size, 800), fill=WHITE, anchor="mm",
                   stroke_width=max(4, size // 18), stroke_fill=INK)
        if small:
            a, b = TOP + 170 + room_for_big, BOTTOM - 30
            size, lines = largest(small, 830, b - a, 70, False)
            for i, line in enumerate(lines):
                d.text((cx, (a + b) / 2 + (i - (len(lines) - 1) / 2) * size * 1.32), line, font=font(size, 800),
                       fill=WHITE if under else YELLOW, anchor="mm")

    return vf.layer(paint)


class Film(vf.Film):
    def __init__(self, kind: str, voice: np.ndarray, rate: int, cues: dict, scenes: list[dict], ss: float = 1.25):
        self.kind, self.voice, self.rate, self.cues, self.scenes = kind, voice, rate, cues, scenes
        self.length = len(voice) / rate
        self.order = [s["key"] for s in scenes]
        self.cuts = [0.0] + [s - 0.2 for s in cues["starts"][1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.cache: dict = {}
        self.words = []
        for scene in scenes:
            name = scene["key"]
            times = [t - self.cut(name) for t in cues[name]]
            times[0] = 0.0
            for i, part in enumerate(scene["show"]):
                until = times[i + 1] if i + 1 < len(times) else None
                self.say(name, times[i], until, card(kind, part["head"], part["big"], part["small"]))
        # how open the sage's mouth is, for every frame
        hop = rate // FPS
        loud = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, len(voice), hop)])
        loud = np.convolve(loud, np.ones(2) / 2, "same")
        self.mouth = np.clip(loud / (np.percentile(loud, 92) or 1.0), 0, 1)

    # ------------------------------------------------ sets
    def backdrop(self) -> Soup:
        def build():
            tint = {"muhurta": ((196, 140, 84), (150, 110, 70)), "rasi": ((70, 52, 110), (48, 36, 84)),
                    "gita": ((150, 86, 50), (116, 62, 40)), "satyam": ((60, 84, 82), (44, 62, 70))}[self.kind]
            s = homes.ground(rgb(*tint[0]), rgb(*tint[1]), zs=(-26.0, 8.0), seed=5)
            if self.kind != "rasi":
                s.extend(homes.hills(-24.0, 8, {"muhurta": (150, 110, 130), "gita": (110, 50, 56), "satyam": (40, 62, 90)}[self.kind]))
            if self.kind == "muhurta":
                s.extend(homes.palm(-2.7, -5.0, 3.6, 0.22, 3))
                s.extend(homes.palm(2.8, -6.0, 4.0, -0.2, 7))
                s.extend(homes.muggu((0.0, 0.02, 0.9), 0.9))
                s.extend(homes.tulsi((1.25, 0.0, -0.6)))
            if self.kind == "gita":  # the flags of two armies on the field
                rng = np.random.default_rng(3)
                for side, cloth in ((-1, (236, 150, 30)), (1, (190, 30, 46))):
                    for i in range(9):
                        x, z = side * rng.uniform(0.9, 4.2), rng.uniform(-12.0, -3.5)
                        top = rng.uniform(1.7, 2.7)
                        s.add(tube([v3(x, 0, z), v3(x, top, z)], 0.028, sides=6), rgb(110, 76, 40))
                        s.add(box((x + side * 0.24, top - 0.14, z), (0.46, 0.26, 0.02)), rgb(*cloth), cast.CLOTH)
            if self.kind == "satyam":  # a great tree to sit under
                s.add(tube([v3(-1.5, 0, -1.6), v3(-1.4, 1.4, -1.6), v3(-1.0, 2.7, -1.6)], [0.34, 0.26, 0.18], sides=12),
                      rgb(96, 66, 44))
                rng = np.random.default_rng(9)
                for _ in range(90):
                    p = v3(rng.uniform(-3.2, 1.6), rng.uniform(2.5, 4.4), rng.uniform(-2.6, -1.4))
                    s.add(bead(p, rng.uniform(0.18, 0.34)), rgb(40, 116, 76) * rng.uniform(0.8, 1.2), cast.FOLIAGE)
            s.add(ball((0, 0.0, 0.0), (0.62, 0.07, 0.46), detail=(30, 10)), rgb(236, 190, 90))
            return s

        return self.kept("back", build)

    def lights(self, t: float, k: int, shot: Shot) -> None:
        for i, (x, z) in enumerate(((-0.78, 0.45), (0.78, 0.45), (-1.05, -0.15), (1.05, -0.15))):
            shot.add(cast.diya(t, i * 1.7).moved(place((x, 0.0, z), 0.0, 1.35)))
            shot.glows.append(((x, 0.22, z), 0.26, 0.5 + 0.1 * math.sin(t * 7 + i)))
        rng = np.random.default_rng(12)
        stars = Soup()
        if self.kind == "rasi":  # the twelve houses turning behind him; the one being read shines
            now = int(self.order[k][1:]) if self.order[k][1:].isdigit() else -1
            turn = now if now >= 0 else t * 0.8
            for i in range(12):
                a = math.pi * 0.95 + (i - turn) * math.tau / 12
                p = (0.84 * math.cos(a), 1.02 + 0.84 * math.sin(a), -0.55)
                on = i == now
                stars.add(bead(v3(*p), 0.13 if on else 0.075), rgb(255, 214, 80) if on else rgb(150, 130, 220), cast.FLAT)
                if on:
                    shot.glows.append((p, 0.5, 0.8))
        n = 70 if self.kind in ("rasi", "satyam") else 24
        for i in range(n):  # stars, or petals drifting down
            x, y, z = rng.uniform(-3.4, 3.4), rng.uniform(0.2, 4.2), rng.uniform(-5.0, -1.8)
            if self.kind in ("rasi", "satyam"):
                stars.add(bead(v3(x, y, z), 0.014 + 0.008 * math.sin(t * 3 + i)), rgb(255, 244, 200), cast.FLAT)
            else:
                y = (y - t * 0.22) % 4.0
                stars.add(ball((x + 0.12 * math.sin(t + i), y, z * 0.4), (0.04, 0.012, 0.03), detail=(8, 5)),
                          rgb(255, 170, 40) if i % 2 else rgb(236, 90, 110))
        shot.add(stars)

    # ------------------------------------------------ one frame
    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.order)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        say = float(self.mouth[min(int(t * FPS), len(self.mouth) - 1)])
        side = (-1, 0, 1)[k % 3]
        close = ease(u / max(d, 0.1))
        eye = mix((0.42 * side, 1.85, 5.25), (0.18 * side, 1.85, 4.85), close)
        shot = Shot(eye, (0.0, 1.86, 0.0), 40, focus=(0, 1.2, 0.2), reach=3.6)
        shot.look = LOOKS[self.kind]
        shot.add(self.backdrop())
        key = self.order[k]
        left, right = ("bless", "hold")
        if key in ("close", "verse", "lesson"):
            left, right = "bless", "hold" if key != "close" else "bless"
        elif key == "sloka":
            left = right = "fold"
        elif k % 2:
            left = "point"
        sage = vc.rishi(t, left, right, beard=vc.WHITEHAIR, open_mouth=say * 0.9, nod=0.05 * math.sin(t * 2.1) + 0.05 * say,
                        turn=0.10 * math.sin(t * 0.7), closed=key == "sloka")
        shot.add(put(sage, (0, 0.06, 0), -0.10 * side, 1.02))
        self.lights(t, k, shot)
        vp = camera(shot.eye, shot.target, shot.fov)
        image = self.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
        self.shine(image, vp, shot)
        for start, end, words, fade in self.words:
            if start <= t < end:
                words.over(image, ease((t - start) / fade) if fade else 1.0)
        return image


def soundtrack(voice: np.ndarray, rate: int) -> tuple[np.ndarray, int]:
    """his voice over a slow drone-like bed"""
    out_rate = trance.RATE
    voice = resample_poly(voice, out_rate, rate).astype(np.float32)
    n = len(voice)
    parts = [trance.Part(0.0, n / out_rate, ("Dm", "Bb", "F", "C"), pad=1.1, bright=(0.2, 0.4), arp=0.28, step=2)]
    tune = trance.render(n / out_rate, parts, [])[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-27.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= ducking(tune, voice, out_rate, under=10.0)[:, None]
    both = voice.copy()
    for pitch, at, gain in ((880.0, 0.02, 0.10), (587.33, max(0.0, n / out_rate - 2.2), 0.12)):
        piece = vf.chime(out_rate, pitch)
        a = int(at * out_rate)
        piece = piece[: n - a]
        both[a: a + len(piece)] += piece * gain
    track = tune + np.stack([both + 0.10 * room(voice, out_rate, 41), both + 0.10 * room(voice, out_rate, 42)], axis=1)
    edge = int(0.7 * out_rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), out_rate


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", required=True, choices=sorted(CARD))
    ap.add_argument("--story", type=Path, default=Path("channels/stories/pravachanam_sample.json"))
    ap.add_argument("--dir", type=Path, required=True, help="folder with <kind>.wav and <kind>.json (the cues)")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    scenes = [s for s in json.loads(args.story.read_text(encoding="utf-8"))["scenes"] if s["take"] == args.kind]
    voice, rate = narration.read(str(args.dir / f"{args.kind}.wav"))
    cues = json.loads((args.dir / f"{args.kind}.json").read_text(encoding="utf-8"))
    film = Film(args.kind, voice, rate, cues, scenes)
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for t in (float(v) for v in args.at.split(",")):
            cv2.imwrite(str(args.stills / f"{args.kind}_{t:06.1f}.jpg"), film.frame(t))
        return 0
    silent = args.out.with_name(f"silent_{args.out.name}")
    encode(film, 0, int(film.length * FPS), silent)
    track, out_rate = soundtrack(voice, rate)
    wav = args.out.with_suffix(".track.wav")
    vf.write_stereo(wav, track, out_rate)
    tmp = args.out.with_name(f"part_{args.out.name}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-c:v", "copy", "-af",
                    "loudnorm=I=-16:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-shortest", str(tmp)], check=True)
    tmp.replace(args.out)
    silent.unlink()
    wav.unlink()
    print(args.out, round(film.length, 1), "seconds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
