"""The Jesus channel's long prayer (owner, 26 Dec 2026): 16:9, ten minutes or more, a woman's tearful voice, verses and
prayers, "pray with me", a clear Amen. The woman kneels at the cross as in the daily Short; the words stand beside her.

    python3 -m channels.stories.toon.jesus_long --episode channels/stories/jesus_long/ep01.json --voice DIR \
        (--stills DIR | --out film.mp4)

--voice holds one clip per take, aoede_take0.wav onwards. Nothing here posts anything.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path
from types import SimpleNamespace

import cv2
import numpy as np
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import engine, family, homes
from channels.stories.toon import scenic_film as sf
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Renderer, Soup, ball, box, camera, capsule, rgb, v3
from channels.stories.toon.film import put
from channels.stories.toon.jesus_film import SPOT, YAW, saree_over_head
from mahanavi.video.rashi_2027_table import font

W, H, FPS = 1920, 1080, 24
LOOP, LOOP_FPS = 36, 12  # each camera view is drawn once as a short loop, played forward and back
MINUTES = 10.5

NIGHT = vf.look((10, 14, 46), (58, 52, 110), (48, 44, 96), sun=(0.46, 0.42, 0.52), sky=(0.52, 0.54, 0.80),
                ground=(0.44, 0.38, 0.52), start=14.0)

# name: (camera, target, field of view, sky, who is there)
SHOTS = {
    "wide": ((-0.1, 1.7, 5.4), (0.75, 1.15, -1.5), 34, sf.EVENING, "woman"),
    "close": ((-0.5, 1.22, 0.9), (0.02, 1.02, -1.4), 30, sf.EVENING, "woman"),
    "cross": ((-0.55, 0.75, 2.9), (0.75, 1.45, -1.6), 36, sf.EVENING, "woman"),
    "bible": ((0.3, 1.5, 2.15), (0.45, 0.68, -0.9), 34, sf.EVENING, "book"),
    "open": ((-0.2, 1.3, 2.7), (0.35, 0.95, -1.4), 32, sf.DAWN, "open"),
    "night": ((0.1, 1.45, 3.6), (0.5, 1.1, -1.5), 34, NIGHT, "woman"),
    "kneel": ((-1.15, 1.35, 2.0), (0.2, 0.95, -1.4), 32, sf.EVENING, "woman"),
    "dawn": ((-0.4, 1.5, 4.3), (0.8, 1.35, -1.6), 36, sf.DAWN, "open"),
    "family": ((0.0, 1.45, 4.0), (0.6, 0.95, -1.4), 33, sf.EVENING, "family"),
}


def hill() -> Soup:
    s = homes.ground(rgb(92, 74, 62), rgb(70, 58, 56), zs=(-30.0, 8.0), seed=11)
    s.extend(homes.hills(-27.0, 8, (84, 56, 92)))
    s.add(ball((0.35, -0.55, -1.7), (1.9, 0.85, 1.2), detail=(30, 16)), rgb(104, 82, 66))
    wood = rgb(120, 76, 42)
    s.add(box((0.35, 1.35, -1.7), (0.17, 2.3, 0.14)), wood)
    s.add(box((0.35, 1.98, -1.7), (1.12, 0.16, 0.14)), wood)
    rng = np.random.default_rng(3)
    for _ in range(60):
        s.add(ball((rng.uniform(-3, 3), 0.02, rng.uniform(-2.0, 2.0)), (0.07, 0.04, 0.06), detail=(8, 5)), rgb(130, 112, 98))
    return s


def candles(t: float) -> Soup:
    s = Soup()
    for i, (x, z, h) in enumerate(((0.20, -0.95, 0.42), (0.42, -1.1, 0.34), (0.60, -0.9, 0.28))):
        s.add(capsule((x, 0.02, z), (x, h, z), 0.045, 0.045, sides=12), rgb(245, 236, 214))
        flick = 1 + 0.12 * math.sin(t * 2 * math.pi + i * 2) + 0.07 * math.sin(t * 4 * math.pi + i)
        s.add(ball((x + 0.006 * math.sin(t * 2 * math.pi + i), h + 0.09, z), (0.028, 0.062 * flick, 0.028), detail=(12, 10)), rgb(255, 190, 60))
    return s


def book() -> Soup:
    """an open Bible on a flat stone"""
    s = Soup()
    s.add(box((0.55, 0.14, -0.62), (0.86, 0.28, 0.50)), rgb(150, 132, 116))
    for side in (-1, 1):
        x = 0.55 + side * 0.17
        s.add(box((x, 0.29, -0.62), (0.35, 0.03, 0.42)), rgb(120, 38, 34))
        s.add(box((x - side * 0.008, 0.325, -0.62), (0.32, 0.045, 0.39)), rgb(250, 242, 220))
        for row in range(7):
            s.add(box((x - side * 0.008, 0.349, -0.77 + row * 0.048), (0.25, 0.004, 0.010)), rgb(110, 92, 80))
    s.add(box((0.55, 0.352, -0.58), (0.022, 0.006, 0.46)), rgb(206, 46, 60))
    return s


def people(who: str, t: float) -> Soup:
    s = Soup()
    sway = math.sin(t * math.pi * 2 / 3)
    base = dict(legs="kneel", outfit="married", colours=(rgb(214, 214, 226), rgb(108, 76, 140)), smile=0.0, sindoor=False, bindi=False)
    if who in ("woman", "book"):
        she = family.woman(t, "chest", "chest", sad=0.8, tears=1.0, closed=who == "woman", nod=0.12 + 0.015 * sway, **base)
        s.extend(put(she, SPOT, YAW))
        s.extend(put(saree_over_head(), SPOT, YAW))
    elif who == "open":  # hands lifted, face turned up to the cross
        she = family.woman(t, "give", "give", sad=0.5, tears=1.0, closed=False, nod=-0.2 + 0.015 * sway, **base)
        s.extend(put(she, SPOT, YAW))
        s.extend(put(saree_over_head(), SPOT, YAW))
    else:
        she = family.woman(t, "chest", "chest", sad=0.4, tears=0.6, closed=True, nod=0.1 + 0.012 * sway, **base)
        s.extend(put(she, (-0.75, 0.11, -1.15), 1.9))
        s.extend(put(saree_over_head(), (-0.75, 0.11, -1.15), 1.9))
        man = family.nanna(t, "chest", "chest", legs="stand", outfit="tee", smile=0.0, sad=0.4, closed=True, nod=0.12 + 0.012 * sway,
                           slippers=None, towel=None)
        s.extend(put(man, (-1.35, 0.0, -1.65), 1.55))
        girl = family.child(t, "namaste", "namaste", smile=0.2, closed=True, nod=0.08)
        s.extend(put(girl, (-0.15, 0.0, -0.75), 2.35))
    return s


def view(renderer: Renderer, name: str, i: int) -> np.ndarray:
    eye, target, fov, look, who = SHOTS[name]
    t = i / LOOP_FPS
    soups = [hill(), candles(t), vc.sun_disc(t, (0.35, 1.98, -1.95), 0.55), people(who, t)]
    if who == "book":
        soups.append(book())
    vp = camera(eye, target, fov)
    return renderer.render([s.arrays() for s in soups if s.items], vp, eye, (-0.2, 0.9, -1.3), 4.5, look).copy()


def lines_of(text: str, f, width: float) -> list[str]:
    lines = []
    for given in text.split("\n"):
        line = ""
        for w in given.split():
            trial = f"{line} {w}".strip()
            if line and f.getlength(trial) > width:
                lines.append(line)
                line = w
            else:
                line = trial
        lines.append(line)
    return lines


def words(head: str, big: str, width: int = 800, height: int = 700) -> tuple[np.ndarray, np.ndarray, int, int]:
    """the words as colour and alpha, in the right half of the frame"""
    x0, y0, wide, tall = 1010, 90, 870, 900
    card = Image.new("RGBA", (wide, tall), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    for size in range(112, 39, -2):
        f = font(size, 800)
        lines = lines_of(big, f, width)
        step = int(size * 1.38)
        if len(lines) * step <= height and all(f.getlength(x) <= width for x in lines):
            break
    top = (tall - len(lines) * step) // 2 + 40
    d.text((wide // 2, top - 60), head, font=font(52, 800), fill=(255, 214, 90, 255), anchor="mm", stroke_width=6,
           stroke_fill=(24, 10, 28, 255))
    for n, line in enumerate(lines):
        d.text((wide // 2, top + step // 2 + n * step), line, font=f, fill=(255, 255, 255, 255), anchor="mm",
               stroke_width=max(6, size // 10), stroke_fill=(24, 10, 28, 255))
    a = np.asarray(card)
    return a[..., 2::-1].astype(np.uint16), a[..., 3:].astype(np.uint16), x0, y0


def paste(image: np.ndarray, layer, level: float) -> None:
    colour, alpha, x0, y0 = layer
    a = (alpha * int(level * 256)) >> 8
    part = image[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]
    part[:] = ((part.astype(np.uint16) * (255 - a) + colour * a) // 255).astype(np.uint8)


def dove_and_petals(image: np.ndarray, t: float) -> None:
    """a white dove crossing the sky and petals falling"""
    fly = (t % 24.0) / 24.0
    x, y, flap = -140 + 2200 * fly, 250 - 130 * math.sin(fly * math.pi) + 14 * math.sin(t * 2.2), math.sin(t * 8.0)
    at = lambda pts: np.array([(x + a, y + b) for a, b in pts], np.int32)  # noqa: E731
    white, shade = (250, 250, 252), (222, 222, 232)
    cv2.fillPoly(image, [at([(-6, -4), (-44, -52 * flap - 14), (-18, -46 * flap - 18), (20, -6)])], shade, cv2.LINE_AA)
    cv2.ellipse(image, (int(x), int(y)), (34, 13), -8, 0, 360, white, -1, cv2.LINE_AA)
    cv2.fillPoly(image, [at([(-28, 0), (-62, -10), (-60, 14)])], white, cv2.LINE_AA)
    cv2.circle(image, (int(x + 32), int(y - 9)), 11, white, -1, cv2.LINE_AA)
    cv2.fillPoly(image, [at([(41, -11), (53, -7), (41, -4)])], (60, 170, 240), cv2.LINE_AA)
    cv2.fillPoly(image, [at([(-12, -2), (-20, -70 * flap - 8), (6, -58 * flap - 14), (18, 0)])], white, cv2.LINE_AA)
    for i in range(20):
        px = (i * 293 + 70 * math.sin(t * 0.7 + i)) % W
        py = (i * 163 + t * (45 + i % 5 * 12)) % (H + 60) - 30
        cv2.ellipse(image, (int(px), int(py)), (10, max(3, int(6 * abs(math.sin(t * 2.4 + i))))), t * 90 + i * 40, 0, 360,
                    (226, 214, 250) if i % 2 else (245, 242, 250), -1, cv2.LINE_AA)


def subscribe_card() -> tuple[np.ndarray, np.ndarray, int, int]:
    card = Image.new("RGBA", (780, 250), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, 778, 248], 36, fill=(18, 8, 26, 225), outline=(240, 190, 70, 255), width=5)
    d.rounded_rectangle([50, 35, 560, 140], 24, fill=(204, 24, 24, 255))
    d.text((305, 87), "SUBSCRIBE", font=font(62, 800), fill=(255, 255, 255, 255), anchor="mm")
    gold = (255, 205, 80, 255)
    d.pieslice([615, 30, 715, 130], 180, 360, fill=gold)
    d.rectangle([615, 80, 715, 120], fill=gold)
    d.rounded_rectangle([597, 114, 733, 132], 9, fill=gold)
    d.ellipse([650, 132, 680, 158], fill=gold)
    d.ellipse([656, 16, 674, 36], fill=gold)
    d.text((390, 198), "బెల్ నొక్కి  ALL ఎంచుకోండి", font=font(54, 800), fill=(255, 235, 150, 255), anchor="mm")
    a = np.asarray(card)
    return a[..., 2::-1].astype(np.uint16), a[..., 3:].astype(np.uint16), 1055, 770


class Long:
    def __init__(self, scenes: list[dict], cuts: list[float], length: float):
        self.scenes, self.cuts, self.length = scenes, [*cuts, length], length
        engine.W, engine.H = W, H
        renderer = Renderer(ss=1.25)
        self.views = {name: [view(renderer, name, i) for i in range(LOOP)] for name in dict.fromkeys(s["shot"] for s in scenes)}
        self.words = [words(s["head"], s["big"], height=440 if s.get("cta") else 700) for s in scenes]
        self.card = subscribe_card()
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)  # a soft shade behind the words
        shade = np.clip((x - 780) / 520, 0, 1) * 0.42
        self.shade = ((1 - shade) * 256).astype(np.uint16)[..., None]

    def picture(self, k: int, t: float) -> np.ndarray:
        step = int(t * LOOP_FPS) % (2 * LOOP - 2)
        image = self.views[self.scenes[k]["shot"]][step if step < LOOP else 2 * LOOP - 2 - step]
        u = (t - self.cuts[k]) / max(1.0, self.cuts[k + 1] - self.cuts[k])
        zoom = 1.0 + 0.07 * (u if k % 2 == 0 else 1 - u)
        m = np.float32([[zoom, 0, (1 - zoom) * W * 0.3], [0, zoom, (1 - zoom) * H * 0.55]])
        return cv2.warpAffine(image, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.scenes)) if t >= self.cuts[i] - 1e-6)
        u = t - self.cuts[k]
        image = self.picture(k, t)
        if k and u < 0.8 and self.scenes[k]["shot"] != self.scenes[k - 1]["shot"]:  # one view melts into the next
            image = cv2.addWeighted(image, u / 0.8, self.picture(k - 1, t), 1 - u / 0.8, 0)
        image = ((image.astype(np.uint16) * self.shade) >> 8).astype(np.uint8)
        for i in range(55):  # motes of light rising
            x = int((i * 137.5 + 30 * math.sin(t * 0.5 + i)) % W)
            y = int((H + 40) - ((i * 211 + t * (18 + i % 7 * 6)) % (H + 60)))
            cv2.circle(image, (x, y), 2 + i % 2, (150, 215, 255), -1, cv2.LINE_AA)
        dove_and_petals(image, t)
        if self.scenes[k].get("cta"):
            paste(image, self.card, 1.0 if self.scenes[k - 1].get("cta") else min(1.0, u / 0.5))
        left = self.cuts[k + 1] - t
        paste(image, self.words[k], max(0.0, min(1.0, u / 0.5, left / 0.4 if k < len(self.scenes) - 1 else 1.0)))
        return image


def voice_of(episode: dict, folder: Path) -> tuple[np.ndarray, int, list[float]]:
    """every scene's speech from its take, with a quiet moment after each long enough to make the whole ten minutes"""
    scenes = episode["scenes"]
    pieces, rate = [], 0
    for take in dict.fromkeys(s["take"] for s in scenes):
        x, rate = narration.read(str(folder / f"aoede_{take}.wav"))
        for a, b in narration.scene_spans(x, rate, [s["say"] for s in scenes if s["take"] == take]):
            piece = narration.shorten_silence(x[max(0, int((a - 0.06) * rate)): int((b + 0.12) * rate)], rate, keep=0.7).copy()
            fade = int(0.015 * rate)
            piece[:fade] *= np.linspace(0, 1, fade)
            piece[-fade:] *= np.linspace(1, 0, fade)
            pieces.append(piece)
    spoken = sum(len(p) for p in pieces) / rate
    gap = min(4.5, max(1.6, (MINUTES * 60 - spoken) / len(pieces)))
    out, cuts, at = [np.zeros(int(1.0 * rate), np.float32)], [], 1.0
    for i, piece in enumerate(pieces):
        cuts.append(0.0 if i == 0 else at - 0.4)
        silence = np.zeros(int((gap if i < len(pieces) - 1 else 6.0) * rate), np.float32)
        out += [piece, silence]
        at += (len(piece) + len(silence)) / rate
    print(f"speech {spoken:.0f} s, gap {gap:.1f} s, total {at / 60:.1f} min")
    return np.concatenate(out), rate, cuts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", type=Path, required=True)
    ap.add_argument("--voice", type=Path)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    episode = json.loads(args.episode.read_text(encoding="utf-8"))
    scenes = episode["scenes"]
    if args.stills:  # one frame of each scene, before there is a voice
        film = Long(scenes, [6.0 * i for i in range(len(scenes))], 6.0 * len(scenes))
        args.stills.mkdir(parents=True, exist_ok=True)
        for i in range(len(scenes)):
            cv2.imwrite(str(args.stills / f"s{i:02d}.jpg"), film.frame(6.0 * i + 2.0))
        return 0
    voice, rate, cuts = voice_of(episode, args.voice)
    film = Long(scenes, cuts, len(voice) / rate)
    track, out_rate = sf.soundtrack("jesus", SimpleNamespace(voice=voice, rate=rate, cuts=film.cuts))
    wav = args.out.with_suffix(".track.wav")
    vf.write_stereo(wav, track, out_rate)
    tmp = args.out.with_name("part_" + args.out.name)
    ffmpeg = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-maxrate", "950k", "-bufsize", "3M",
         "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-16:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "128k",
         "-movflags", "+faststart", "-shortest", str(tmp)], stdin=subprocess.PIPE)
    for i in range(int(film.length * FPS)):
        ffmpeg.stdin.write(film.frame(i / FPS).data)
    ffmpeg.stdin.close()
    if ffmpeg.wait():
        raise SystemExit("ffmpeg failed")
    tmp.replace(args.out)
    wav.unlink()
    print(args.out, round(film.length / 60, 1), "minutes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
