"""Jesus channel sample (owner, 26 Dec 2026): the day's Telugu verse and a prayer said with tears. A woman kneels before
a cross on a hill at dusk, candles burning. Nothing here posts anything.

  python3 -m channels.stories.toon.jesus_film --wav a.wav --cues a.json --stills DIR --at 1,20   (or --out film.mp4)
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
from channels.stories.toon import family, homes
from channels.stories.toon import scenic_film as sf
from channels.stories.toon.cast import CLOTH
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, camera, capsule, rgb, tube, v3
from channels.stories.toon.film import FPS, Shot, ease, encode, mix, put

STYLE = ("a Telugu woman praying to God with tears in her eyes, her voice soft, trembling and choked with emotion, "
         "slow, with small breaths and pauses, completely sincere, never theatrical")
SCENES = (
    ('hook', 'అందరూ నిద్రపోయాక... <short pause> ఒంటరిగా నేను ఏడ్చిన రాత్రులు, నీకు మాత్రమే తెలుసు ప్రభువా.', 'అందరూ నిద్రపోయాక...', 'నా ఏడుపు\nనీకు మాత్రమే\nతెలుసు', 'main'),
    ('alone', 'పైకి నవ్వుతూ కనిపిస్తున్నాను తండ్రీ... <short pause> కానీ లోపల... పూర్తిగా విరిగిపోయాను.', 'పైకి నవ్వు', 'లోపల\nవిరిగిపోయాను', 'main'),
    ('verse', 'యేసు చెప్పాడు: <short pause> ప్రయాసపడి భారము మోయుచున్న సమస్త జనులారా, నా యొద్దకు రండి; నేను మీకు విశ్రాంతి కలుగజేతును.', 'మత్తయి 11:28', 'నా యొద్దకు రండి;\nనేను విశ్రాంతి\nఇస్తాను', 'main'),
    ('pr1', 'అందుకే వచ్చాను తండ్రీ... <short pause> ఈ భారం ఇక నేను ఒక్కదాన్నే మోయలేను.', 'ప్రార్థన', 'ఈ భారం\nమోయలేను', 'main'),
    ('pr2', 'ఎవరికీ చెప్పలేని బాధ... అప్పుల భయం, అనారోగ్యం, అవమానాలు... <short pause> అన్నీ నీ పాదాల దగ్గర పెడుతున్నాను.', 'ప్రార్థన', 'నీ పాదాల దగ్గర\nపెడుతున్నాను', 'main'),
    ('family', 'నా పిల్లలను కాపాడు ప్రభువా. <short pause> నా ఇంటికి సమాధానం ఇవ్వు. నా వాళ్ళ కన్నీళ్లు తుడువు.', 'కుటుంబం కోసం', 'నా ఇంటిని\nకాపాడు', 'main'),
    ('trust', 'నువ్వు తప్ప నాకు ఎవరూ లేరు తండ్రీ... <short pause> నా చేయి విడిచిపెట్టకు.', 'నమ్మకం', 'నా చేయి\nవిడిచిపెట్టకు', 'main'),
    ('amen', 'యేసు నామంలో అడుగుతున్నాను తండ్రీ. <long pause> ఆమేన్... <short pause> ఆమేన్.', 'యేసు నామంలో', 'ఆమేన్', 'amen'),
)


def story() -> dict:
    scenes = []
    for key, say, head, big, take in SCENES:
        mark = say.split()[0].strip(".,:!?")
        scenes.append({"voice": "Aoede", "take": take, "key": key, "style": STYLE, "say": say,
                       "show": [{"mark": mark, "head": head, "big": big, "small": ""}], "marks": [mark]})
    return {"title": "jesus prayer sample", "scenes": scenes}


SPOT, YAW = (-0.62, 0.11, -1.35), 1.72  # beside the cross and facing it: the camera sees her face from the side


def saree_over_head() -> Soup:
    """the pallu drawn over her head, falling over her shoulders and spreading on the ground as she kneels:
    one smooth cloth, open only at the face and the joined hands, with a gold border"""
    rows = np.array((  # height, half width, half depth, centre front to back, half opening in degrees
        (1.262, .015, .015, .060, 0), (1.240, .105, .110, .070, 55), (1.170, .172, .180, .072, 88),
        (1.060, .225, .205, .068, 100), (0.950, .230, .245, .020, 86), (0.850, .292, .262, .010, 60),
        (0.700, .295, .292, -.005, 52), (0.540, .295, .305, -.020, 46), (0.400, .320, .350, -.015, 14),
        (0.200, .350, .430, .015, 0), (0.015, .430, .540, .020, 0)), dtype=np.float32)
    fine = np.linspace(0, len(rows) - 1, 4 * len(rows) - 3)
    rows = np.stack([np.interp(fine, np.arange(len(rows)), rows[:, c]) for c in range(5)], axis=1).astype(np.float32)
    n = 64
    share = np.linspace(0, 1, n, dtype=np.float32)
    rings, edges = [], [[], []]
    for y, wide, deep, zc, gap in rows:
        g = math.radians(float(gap))
        a = g + (math.tau - 2 * g) * share
        fold = 1 + (0.035 if y < 0.6 else 0.012) * np.sin(a * 11) * min(1.0, max(0.0, (1.0 - y) * 2))
        ring = np.stack([wide * fold * np.sin(a), np.full(n, y), zc + deep * fold * np.cos(a)], axis=1)
        rings.append(ring)
        edges[0].append(ring[0])
        edges[1].append(ring[-1])
    pts = np.concatenate(rings).astype(np.float32)
    faces = []
    for r in range(len(rows) - 1):
        for i in range(n - 1):
            a, b = r * n + i, (r + 1) * n + i
            faces += [(a, b, a + 1), (a + 1, b, b + 1)]
    faces = np.array(faces)
    normals = np.zeros_like(pts)
    face_n = np.cross(pts[faces[:, 1]] - pts[faces[:, 0]], pts[faces[:, 2]] - pts[faces[:, 0]])
    for c in range(3):
        np.add.at(normals, faces[:, c], face_n)
    normals /= np.linalg.norm(normals, axis=1, keepdims=True) + 1e-9
    out = pts - np.array((0, 0, 0.02), np.float32)
    out[:, 1] = 0
    if (normals * out).sum() < 0:
        normals = -normals
    s = Soup()
    s.add((pts, normals.astype(np.float32), faces), rgb(226, 222, 236), CLOTH)
    for edge in edges:
        s.add(tube(np.array(edge, np.float32), 0.011, sides=8), rgb(236, 184, 60))
    s.add(tube(rings[-1], 0.012, sides=8), rgb(236, 184, 60))
    return s


VIEWS = ("hook", "verse", "alone", "pr1", "family", "trust", "join", "pr2")


def subscribe_card():
    """Subscribe, the bell and All, drawn so the ask can be seen as well as heard"""
    def paint(d):
        d.rounded_rectangle([150, 1150, 930, 1420], 40, fill=(18, 8, 26, 215), outline=(240, 190, 70, 255), width=5)
        d.rounded_rectangle([200, 1195, 650, 1300], 24, fill=(204, 24, 24, 255))
        d.text((425, 1247), "SUBSCRIBE", font=sf.font(58, 800), fill=(255, 255, 255, 255), anchor="mm")
        gold = (255, 205, 80, 255)
        d.pieslice([730, 1190, 830, 1290], 180, 360, fill=gold)
        d.rectangle([730, 1240, 830, 1280], fill=gold)
        d.rounded_rectangle([712, 1274, 848, 1292], 9, fill=gold)
        d.ellipse([765, 1292, 795, 1318], fill=gold)
        d.ellipse([771, 1176, 789, 1196], fill=gold)
        d.text((540, 1364), "బెల్ 🔔 నొక్కి  ALL ఎంచుకోండి".replace("🔔 ", ""), font=sf.font(52, 800), fill=(255, 235, 150, 255), anchor="mm")

    return vf.layer(paint)


def follow_card():
    """the Facebook and Instagram ending: follow only"""
    def paint(d):
        d.rounded_rectangle([150, 1150, 930, 1330], 40, fill=(18, 8, 26, 215), outline=(240, 190, 70, 255), width=5)
        d.rounded_rectangle([290, 1188, 790, 1292], 24, fill=(36, 104, 230, 255))
        d.text((540, 1240), "+ FOLLOW", font=sf.font(58, 800), fill=(255, 255, 255, 255), anchor="mm")

    return vf.layer(paint)


class JesusFilm(sf.Film):
    def __init__(self, voice, rate, cues, scenes):
        super().__init__("jesus", voice, rate, cues, scenes)
        marks = [0.0]
        for name in self.order:
            marks += [t for t in cues[name] if t - marks[-1] >= 4.0]
        amen = cues["bless" if "bless" in self.order else self.order[-1]][0]
        marks = [m for m in marks if m < amen - 2.0] + [amen]
        self.plan = [(a, b, VIEWS[i % len(VIEWS)]) for i, (a, b) in enumerate(zip(marks, marks[1:]))]
        self.plan.append((amen, self.length, "amen"))
        for mark, card in (("cta", subscribe_card), ("follow", follow_card)):
            asks = [t for part, t in zip(scenes[-1]["show"], cues[self.order[-1]]) if part.get(mark)]
            if asks:
                self.words.append((asks[0], self.length + 1, card(), 0.35))

    def heavens(self, image, vp, t: float) -> np.ndarray:
        """light streaming from the cross, a dove crossing, petals falling"""
        p = vp @ np.array((0.35, 1.98, -1.75, 1.0), np.float32)
        if p[3] > 0:
            cx, cy = (p[0] / p[3] + 1) * 540 / 4, (1 - p[1] / p[3]) * 960 / 4
            y, x = np.mgrid[0:480, 0:270].astype(np.float32)
            angle, dist = np.arctan2(y - cy, x - cx), np.hypot(x - cx, y - cy)
            rays = np.clip(np.sin(angle * 13 + t * 0.35) + 0.5 * np.sin(angle * 7 - t * 0.5), 0, 1.5)
            light = rays * np.exp(-(dist / 190) ** 2) * np.clip(dist / 40, 0, 1) * 0.20
            light = cv2.resize(light.astype(np.float32), (1080, 1920))
            image = cv2.add(image, cv2.merge([(light * 120).astype(np.uint8), (light * 200).astype(np.uint8),
                                              (light * 255).astype(np.uint8)]))
        fly = (t % 16.0) / 16.0
        x, y, flap = -120 + 1320 * fly, 1010 - 190 * math.sin(fly * math.pi) + 14 * math.sin(t * 2.2), math.sin(t * 8.0)
        dove = lambda pts: np.array([(x + a, y + b) for a, b in pts], np.int32)  # noqa: E731
        white, shade = (250, 250, 252), (222, 222, 232)
        cv2.fillPoly(image, [dove([(-6, -4), (-44, -52 * flap - 14), (-18, -46 * flap - 18), (20, -6)])], shade, cv2.LINE_AA)
        cv2.ellipse(image, (int(x), int(y)), (34, 13), -8, 0, 360, white, -1, cv2.LINE_AA)
        cv2.fillPoly(image, [dove([(-28, 0), (-62, -10), (-60, 14)])], white, cv2.LINE_AA)
        cv2.circle(image, (int(x + 32), int(y - 9)), 11, white, -1, cv2.LINE_AA)
        cv2.fillPoly(image, [dove([(41, -11), (53, -7), (41, -4)])], (60, 170, 240), cv2.LINE_AA)
        cv2.fillPoly(image, [dove([(-12, -2), (-20, -70 * flap - 8), (6, -58 * flap - 14), (18, 0)])], white, cv2.LINE_AA)
        for i in range(22):
            px = (i * 173 + 70 * math.sin(t * 0.7 + i)) % 1080
            py = (i * 263 + t * (70 + i % 5 * 18)) % 1980 - 30
            cv2.ellipse(image, (int(px), int(py)), (11, max(3, int(7 * abs(math.sin(t * 2.4 + i))))), t * 90 + i * 40, 0, 360,
                        (226, 214, 250) if i % 2 else (245, 242, 250), -1, cv2.LINE_AA)
        return image

    def hill(self) -> Soup:
        def build():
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

        return self.kept("hill", build)

    def candles(self, t: float) -> Soup:
        s = Soup()
        for i, (x, z, h) in enumerate(((0.20, -0.95, 0.42), (0.42, -1.1, 0.34), (0.60, -0.9, 0.28))):
            s.add(capsule((x, 0.02, z), (x, h, z), 0.045, 0.045, sides=12), rgb(245, 236, 214))
            flick = 1 + 0.12 * math.sin(t * 11 + i * 2) + 0.07 * math.sin(t * 17 + i)
            s.add(ball((x + 0.006 * math.sin(t * 9 + i), h + 0.09, z), (0.028, 0.062 * flick, 0.028), detail=(12, 10)), rgb(255, 190, 60))
        return s

    def picture(self, k: int, t: float) -> np.ndarray:
        start, end, key = [v for v in self.plan if t >= v[0]][-1] if t >= self.plan[0][0] else self.plan[0]
        a = ease((t - start) / max(0.1, end - start))
        path = {"hook": ((-0.38, 1.22, 0.45), (-0.42, 1.2, 0.95), (-0.4, 1.42, -1.4), (-0.45, 1.38, -1.4)),
                "join": ((-0.55, 1.3, 2.2), (-0.45, 1.25, 1.8), (-0.35, 1.3, -1.45), (-0.4, 1.28, -1.45)),
                "alone": ((-0.3, 1.5, 2.6), (-0.15, 1.7, 4.0), (-0.2, 1.3, -1.5), (-0.1, 1.35, -1.6)),
                "verse": ((0.5, 1.5, 3.7), (0.15, 1.45, 3.3), (-0.05, 1.3, -1.6), (-0.1, 1.25, -1.6)),
                "pr1": ((-0.45, 1.2, 1.55), (-0.5, 1.15, 1.05), (-0.45, 1.32, -1.4), (-0.48, 1.3, -1.4)),
                "pr2": ((-0.9, 1.3, 2.4), (-0.6, 1.25, 2.1), (-0.3, 1.15, -1.5), (-0.3, 1.15, -1.5)),
                "family": ((0.55, 1.6, 3.4), (0.1, 1.4, 2.8), (-0.15, 1.25, -1.5), (-0.25, 1.2, -1.5)),
                "trust": ((-0.55, 1.25, 1.7), (-0.45, 1.2, 1.15), (-0.45, 1.34, -1.4), (-0.45, 1.3, -1.4)),
                "amen": ((-0.3, 1.4, 3.2), (0.0, 2.0, 5.2), (-0.1, 1.25, -1.5), (0.15, 1.6, -1.7))}
        e0, e1, t0, t1 = path[key]
        shot = Shot(mix(e0, e1, a), mix(t0, t1, a), 40, focus=(-0.4, 0.9, -1.3), reach=4.0)
        shot.look = sf.EVENING
        shot.add(self.hill())
        shot.add(vc.sun_disc(t, (0.35, 1.98, -1.95), 0.55))
        shot.add(self.candles(t))
        she = family.woman(t, "chest", "chest", legs="kneel", outfit="married", colours=(rgb(214, 214, 226), rgb(108, 76, 140)),
                           smile=0.0, sad=0.8, tears=1.0, closed=key in ("join", "pr2", "trust", "amen"), nod=0.12 if key != "amen" else -0.18,
                           sindoor=False, bindi=False)
        shot.add(put(she, SPOT, YAW))
        shot.add(put(saree_over_head(), SPOT, YAW))
        vp = camera(shot.eye, shot.target, shot.fov)
        image = self.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
        self.shine(image, vp, shot)
        image = self.heavens(image, vp, t)
        for i in range(40):  # motes of light rising
            x = int((i * 137.5 + 30 * math.sin(t * 0.5 + i)) % 1080)
            y = int(1900 - ((i * 211 + t * (30 + i % 7 * 9)) % 1900))
            cv2.circle(image, (x, y), 2 + i % 3, (150, 215, 255), -1, cv2.LINE_AA)
        return image


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", type=Path, default=Path("channels/stories/jesus_sample.json"))
    ap.add_argument("--write-story", action="store_true")
    ap.add_argument("--wav", type=Path)
    ap.add_argument("--cues", type=Path)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    if args.write_story:
        args.story.write_text(json.dumps(story(), ensure_ascii=False, indent=1), encoding="utf-8")
        return 0
    voice, rate = narration.read(str(args.wav))
    film = JesusFilm(voice, rate, json.loads(args.cues.read_text(encoding="utf-8")),
                     json.loads(args.story.read_text(encoding="utf-8"))["scenes"])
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
                    "loudnorm=I=-16:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    "-shortest", str(args.out)], check=True)
    silent.unlink()
    wav.unlink()
    print(args.out, round(film.length, 1), "seconds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
