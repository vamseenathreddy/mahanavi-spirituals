"""The Jesus prayer Shorts, morning and night (owner, 27 Dec 2026): our own Jesus pictures, moving, in an arched golden
window in the middle; the words above; light, stars or dawn around. Same command line as jesus_film.

  python3 -m channels.stories.toon.jesus_glory --story s.json --wav a.wav --cues a.json --stills DIR --at 1,20   (or --out film.mp4)
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from channels.stories import narration
from channels.stories.toon import scenic_film as sf
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.film import FPS, ease, encode
from channels.stories.toon.jesus_film import follow_card, subscribe_card

ART = Path(__file__).resolve().parents[3] / "channels/jesus/assets/backgrounds"
X, Y, W, H = 200, 730, 680, 740  # the window
NAMES = {"portrait": "02_jesus_portrait", "cross": "01_cross_sunrise", "bible": "06_bible_candle", "hands": "09_praying_hands_bible",
         "kneel": "07_kneeling_prayer", "church": "10_church_sunset", "gate": "08_heaven_gate", "dove": "05_dove"}
ORDER = {"word": ("portrait", "bible"), "pray": ("hands", "portrait", "kneel", "cross", "church"),
         "bless": ("portrait",), "ask": ("portrait",)}
FOCUS = {"portrait": 0.12, "cross": 0.3, "bible": 0.75, "hands": 0.6, "kneel": 0.7, "church": 0.65, "gate": 0.35, "dove": 0.3}


def picture_of(name: str) -> np.ndarray:
    """the drawing, cleared of its corner ornaments, cut to the window's shape and enlarged once"""
    im = Image.open(ART / f"jesus_bg_{NAMES[name]}.webp").convert("RGB")
    im = im.crop((9, 9, im.width - 9, im.height - 9))
    tall = min(im.height, round(im.width * H / W))
    top = round((im.height - tall) * FOCUS[name])
    im = im.crop((0, top, im.width, top + tall)).resize((round(W * 1.16), round(H * 1.16)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)


def arch(grow: int = 0) -> list[tuple[float, float]]:
    x0, y0, x1, y1 = X - grow, Y - grow, X + W + grow, Y + H + grow
    r = (x1 - x0) / 2
    top = [(x0 + r - r * math.cos(a), y0 + r * 0.72 - r * 0.72 * math.sin(a)) for a in np.linspace(0, math.pi, 60)]
    return [(x0, y1), *top, (x1, y1)]


def backdrop(night: bool) -> np.ndarray:
    stops = ((0, (10, 12, 40)), (0.55, (34, 30, 78)), (1, (12, 10, 34))) if night else ((0, (52, 34, 82)), (0.55, (196, 108, 66)), (1, (70, 36, 46)))
    ys = np.linspace(0, 1, 1920)
    rgb = np.stack([np.interp(ys, [s for s, _ in stops], [c[i] for _, c in stops]) for i in range(3)], axis=1)
    image = np.repeat(rgb[:, None, ::-1], 1080, axis=1).astype(np.uint8)
    if night:  # a crescent moon
        cv2.circle(image, (930, 210), 62, (205, 232, 250), -1, cv2.LINE_AA)
        cv2.circle(image, (903, 192), 56, tuple(int(v) for v in image[192, 800]), -1, cv2.LINE_AA)
    return image


class GloryFilm(sf.Film):
    def __init__(self, voice, rate, cues, scenes, night: bool):
        super().__init__("jesus", voice, rate, cues, [])
        self.length = len(voice) / rate
        self.order = [s["key"] for s in scenes]
        self.night = night
        self.back = backdrop(night)
        self.arts = {name: picture_of(name) for name in NAMES}
        mask = Image.new("L", (1080, 1920), 0)
        ImageDraw.Draw(mask).polygon(arch(), fill=255)
        self.mask = (np.asarray(mask, np.float32) / 255.0)[Y - 4:Y + H + 4, X - 4:X + W + 4, None]

        def frame_paint(d):
            for grow, wide, colour in ((16, 10, (214, 158, 52, 255)), (4, 5, (255, 226, 140, 255))):
                pts = arch(grow)
                d.line(pts + pts[:1], fill=colour, width=wide, joint="curve")

        self.border = vf.layer(frame_paint)
        glow = np.zeros((480, 270), np.float32)
        cv2.fillPoly(glow, [(np.array(arch(30)) / 4).astype(np.int32)], 1.0)
        glow = cv2.resize(cv2.GaussianBlur(glow, (0, 0), 14), (1080, 1920))
        self.glow = cv2.merge([(glow * 40).astype(np.uint8), (glow * 110).astype(np.uint8), (glow * 160).astype(np.uint8)])
        self.plan = []  # (from, picture)
        ends = [cues["starts"][i + 1] if i + 1 < len(scenes) else self.length for i in range(len(scenes))]
        for scene, a, b in zip(scenes, cues["starts"], ends, strict=True):
            kind = scene["key"] if scene["key"] in ORDER else "ask"
            names = ORDER[kind]
            steps = max(1, min(len(names), round((b - a) / 7.0))) if len(names) > 1 else 1
            self.plan += [(a + (b - a) * i / steps, names[i]) for i in range(steps)]
        self.plan[0] = (0.0, self.plan[0][1])
        self.words = []
        for i, scene in enumerate(scenes):
            times = list(cues[scene["key"]])
            times[0] = 0.0 if i == 0 else times[0]
            for j, part in enumerate(scene["show"]):
                until = times[j + 1] if j + 1 < len(times) else (cues["starts"][i + 1] if i + 1 < len(scenes) else self.length + 1)
                if part.get("follow") or part.get("cta"):
                    continue
                self.words.append((times[j], until, sf.words(part["head"], part["big"], part.get("small", ""), big_max=92,
                                                              top=430, bottom=712, shade=(360, 720)), 0.25))
        for i, scene in enumerate(scenes):
            for mark, card, line in (("cta", subscribe_card, "ప్రతిరోజూ ఉదయం, రాత్రి\nప్రార్థన కోసం"),
                                     ("follow", follow_card, "ప్రతిరోజూ ఉదయం, రాత్రి\nప్రార్థన కోసం")):
                asks = [t for part, t in zip(scene["show"], cues[scene["key"]]) if part.get(mark)]
                if asks:
                    self.words.append((asks[0], self.length + 1, card(), 0.3))
                    self.words.append((asks[0], self.length + 1, sf.words("", line, big_max=72, top=430, bottom=712, shade=(360, 720)), 0.3))

    def window(self, name: str, t: float, since: float) -> np.ndarray:
        art = self.arts[name]
        zoom = 1.0 + 0.11 * ease(min(1.0, since / 9.0))
        s = zoom / 1.16
        dx = (W - art.shape[1] * s) / 2 + 7 * math.sin(t * 0.35)
        dy = (H - art.shape[0] * s) * 0.35 + 5 * math.sin(t * 0.9)
        return cv2.warpAffine(art, np.float32([[s, 0, dx + 4], [0, s, dy + 4]]), (W + 8, H + 8), flags=cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_REFLECT)

    def frame(self, t: float) -> np.ndarray:
        image = self.back.copy()
        # light turning behind the window
        y, x = np.mgrid[0:480, 0:270].astype(np.float32)
        angle, dist = np.arctan2(y - 265, x - 135), np.hypot(x - 135, y - 265)
        rays = np.clip(np.sin(angle * 14 + t * 0.3) + 0.5 * np.sin(angle * 7 - t * 0.45), 0, 1.5)
        light = cv2.resize((rays * np.exp(-(dist / 175) ** 2) * 0.2).astype(np.float32), (1080, 1920))
        image = cv2.add(image, cv2.merge([(light * 110).astype(np.uint8), (light * 190).astype(np.uint8), (light * 255).astype(np.uint8)]))
        image = cv2.add(image, cv2.convertScaleAbs(self.glow, alpha=0.8 + 0.2 * math.sin(t * 1.6)))
        if self.night:
            for i in range(90):
                px, py = int(i * 397 % 1080), int(i * 211 % 1400)
                b = int(120 + 120 * max(0.0, math.sin(t * 2.0 + i * 1.7)))
                cv2.circle(image, (px, py), 1 + (i % 7 == 0) * 2, (b, b, b), -1, cv2.LINE_AA)
        i = max(i for i, (a, _) in enumerate(self.plan) if t >= a)
        a, name = self.plan[i]
        inside = self.window(name, t, t - a)
        if i and t - a < 0.8 and self.plan[i - 1][1] != name:
            before = self.window(self.plan[i - 1][1], t, t - self.plan[i - 1][0])
            inside = cv2.addWeighted(inside, ease((t - a) / 0.8), before, 1 - ease((t - a) / 0.8), 0)
        region = image[Y - 4:Y + H + 4, X - 4:X + W + 4]
        region[:] = (inside * self.mask + region * (1 - self.mask)).astype(np.uint8)
        self.border.over(image, 1.0)
        for i in range(46):  # motes of light rising
            px = int((i * 137.5 + 30 * math.sin(t * 0.5 + i)) % 1080)
            py = int(1900 - ((i * 211 + t * (30 + i % 7 * 9)) % 1900))
            cv2.circle(image, (px, py), 2 + i % 3, (150, 215, 255), -1, cv2.LINE_AA)
        for cx, h in ((88, 120), (150, 88), (930, 88), (992, 120)):  # candles
            cv2.rectangle(image, (cx - 17, 1560 - h), (cx + 17, 1560), (205, 232, 245), -1)
            f = 1 + 0.15 * math.sin(t * 11 + cx) + 0.08 * math.sin(t * 17 + cx)
            cv2.circle(image, (cx, 1532 - h), int(30 * f), (40, 120, 200), 2, cv2.LINE_AA)
            cv2.ellipse(image, (cx, 1538 - h), (10, int(23 * f)), 4 * math.sin(t * 7 + cx), 0, 360, (80, 200, 255), -1, cv2.LINE_AA)
        for start, end, layer_, fade in self.words:
            if start <= t < end:
                layer_.over(image, ease((t - start) / fade) if start else 1.0)
        return image


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", type=Path, required=True)
    ap.add_argument("--wav", type=Path, required=True)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    story = json.loads(args.story.read_text(encoding="utf-8"))
    voice, rate = narration.read(str(args.wav))
    film = GloryFilm(voice, rate, json.loads(args.cues.read_text(encoding="utf-8")), story["scenes"], bool(story.get("night")))
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for t in (float(v) for v in args.at.split(",")):
            cv2.imwrite(str(args.stills / f"jesus_{t:06.1f}.jpg"), film.frame(t))
        return 0
    silent, wav = args.out.with_name(f"silent_{args.out.name}"), args.out.with_suffix(".track.wav")
    encode(film, 0, int(film.length * FPS), silent)
    track, out_rate = sf.soundtrack("jesus", film)
    vf.write_stereo(wav, track, out_rate)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-c:v", "copy", "-af",
                    "loudnorm=I=-15:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-shortest", str(args.out)], check=True)
    silent.unlink()
    wav.unlink()
    print(args.out, round(film.length, 1), "seconds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
