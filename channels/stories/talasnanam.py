"""తలస్నానం: which weekday is held auspicious for a head bath, for women and men (owner, 2026-12-28). One animated
Short: a week table that fills as a woman's voice reads it. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.talasnanam build --dir DIR      (needs MAHANAVI_GEMINI_API_KEY)
    PYTHONPATH=src:. python3 -m channels.stories.talasnanam stills --dir DIR     (no voice: made-up timing)
"""
from __future__ import annotations

import argparse
import math
import os
import random
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories.ramlalla import dot
from mahanavi.video.rashi_business_anim import SR

FPS, W, H, TAU = mf.FPS, mf.W, mf.H, 2 * math.pi
GOOD, BEST, NO, OK = "good", "best", "no", "ok"
# (scene, day, planet picture, women, men, spoken)
DAYS = [
    ("sun", "ఆదివారం", "surya", GOOD, NO, "ఆదివారం. స్త్రీలు చేయవచ్చు. పురుషులు చేయకపోవడం మంచిది."),
    ("mon", "సోమవారం", "chandra", OK, OK, "సోమవారం. ఇద్దరికీ సాధారణం. చేయవచ్చు."),
    ("tue", "మంగళవారం", "mangala", NO, NO, "మంగళవారం. ఇద్దరూ చేయకపోవడం మంచిది."),
    ("wed", "బుధవారం", "budha", GOOD, BEST, "బుధవారం. స్త్రీలు చేయవచ్చు. పురుషులకు అత్యంత శుభకరం."),
    ("thu", "గురువారం", "guru", NO, NO, "గురువారం. ఇద్దరూ చేయకపోవడం మంచిది."),
    ("fri", "శుక్రవారం", "shukra", BEST, NO, "శుక్రవారం. స్త్రీలకు అత్యంత శుభకరం. పురుషులు చేయకపోవడం మంచిది."),
    ("sat", "శనివారం", "shani", NO, BEST, "శనివారం. పురుషులకు అత్యంత శుభకరం. స్త్రీలు చేయకపోవడం మంచిది."),
]
LINES = [("hook", "తలస్నానం ఏ రోజు చేస్తే అదృష్టమో తెలుసా? స్త్రీలకు, పురుషులకు ఒకే రోజు కాదు!"),
         *[(d[0], d[5]) for d in DAYS],
         ("note", "ఇది సంప్రదాయ నమ్మకం. ప్రాంతం, కుటుంబ ఆచారాలను బట్టి మారవచ్చు. ఆరోగ్యమే ముందు."),
         ("end_yt", "మరిన్ని ధర్మ విశేషాల కోసం సబ్‌స్క్రైబ్ చేయండి!"),
         ("end_meta", "మరిన్ని ధర్మ విశేషాల కోసం ఫాలో అవ్వండి!")]
STYLE = "warm, lively Telugu woman sharing a family tradition with a smile, clear and unhurried"
GAP, LEAD, TAIL = 0.25, 0.2, 1.4
ROW0, STEP = 700, 106


def mark(kind: str) -> mf.Sprite:
    s, c = mf.surface(100, 100) if hasattr(mf, "surface") else mf.canvas(100, 100)
    rgb = {GOOD: (0.10, 0.55, 0.20), BEST: (0.95, 0.66, 0.05), NO: (0.78, 0.06, 0.08), OK: (0.16, 0.36, 0.70)}[kind]
    c.arc(50, 50, 40, 0, TAU)
    c.set_source_rgb(*rgb)
    c.fill()
    c.set_source_rgb(1, 1, 1)
    c.set_line_width(10)
    c.set_line_cap(mf.cairo.LINE_CAP_ROUND)
    if kind == NO:
        for a, b in (((33, 33), (67, 67)), ((67, 33), (33, 67))):
            c.move_to(*a)
            c.line_to(*b)
    elif kind == BEST:  # a star
        for k in range(10):
            r = 27 if k % 2 == 0 else 12
            x, y = 50 + r * math.sin(k * TAU / 10), 50 - r * math.cos(k * TAU / 10)
            c.line_to(x, y) if k else c.move_to(x, y)
        c.close_path()
        c.fill()
    else:
        c.move_to(30, 52)
        c.line_to(45, 66)
        c.line_to(72, 36)
    c.stroke()
    return mf.Sprite.of(s)


def planet(name: str) -> mf.Sprite:
    im = Image.open(Path("assets/images/deities") / f"graha_{name}.jpg").convert("RGB")
    side = min(im.size)
    im = im.crop(((im.width - side) // 2, 0, (im.width + side) // 2, side)).resize((96, 96), Image.LANCZOS).convert("RGBA")
    alpha = Image.new("L", (384, 384), 0)
    ImageDraw.Draw(alpha).ellipse((8, 8, 376, 376), fill=255)
    im.putalpha(alpha.resize((96, 96), Image.LANCZOS))
    ImageDraw.Draw(im).ellipse((2, 2, 93, 93), outline=(255, 208, 96, 255), width=4)
    return mf.Sprite.pil(im)


class Film:
    def __init__(self, cues: dict):
        self.total, self.keys, self.starts = cues["total"], cues["keys"], cues["starts"]
        self.bg = lf.sky((6, 26, 52), (20, 70, 92), (66, 24, 60), (30, 10, 40), (40, 16, 50), 160, False)
        self.toran = mf.toran() if hasattr(mf, "toran") else None
        self.title = mf.words("తలస్నానం", 170, mf.GOLD, 920)
        self.ask = mf.words("ఏ రోజు చేస్తే అదృష్టం?", 82, mf.CREAM, 920)
        self.head = mf.panel(900, 92, (0.95, 0.70, 0.12, 1.0), 30, 4)
        self.h = [mf.plain(t, 48, (60, 8, 20), 250) for t in ("వారం", "స్త్రీలు", "పురుషులు")]
        self.row = mf.panel(900, 96, (0.10, 0.03, 0.14, 0.93), 28, 3)
        self.lit = mf.panel(916, 110, (0.55, 0.08, 0.30, 0.98), 32, 6)
        self.names = [mf.words(d[1], 46, mf.CREAM, 215) for d in DAYS]
        self.planets = [planet(d[2]) for d in DAYS]
        self.marks = {k: mark(k) for k in (GOOD, BEST, NO, OK)}
        self.tags = {k: mf.words(v, 44, mf.GOLD if k == BEST else mf.CREAM, 180) for k, v in
                     {GOOD: "మంచిది", BEST: "శ్రేష్ఠం", NO: "వద్దు", OK: "సాధారణం"}.items()}
        self.plate = mf.panel(880, 112, (0.07, 0.01, 0.08, 0.9), 34, 3)
        self.foot = {k: [mf.words(t, 46, mf.CREAM, 830) for t in v] for k, v in {
            "hook": ["స్త్రీలకు, పురుషులకు", "ఒకే రోజు కాదు!"], "note": ["సంప్రదాయ నమ్మకం · ఆచారాలు మారవచ్చు", "ఆరోగ్యమే ముందు"],
            "end_yt": ["మరిన్ని ధర్మ విశేషాల కోసం", "సబ్‌స్క్రైబ్ చేయండి 🔔".replace(" 🔔", "")],
            "end_meta": ["మరిన్ని ధర్మ విశేషాల కోసం", "ఫాలో అవ్వండి"]}.items()}
        self.foot.update({d[0]: [mf.words(t.strip() + ".", 46, mf.CREAM, 850) for t in d[5].split(".")[1:] if t.strip()] for d in DAYS})

    def draw(self, t: float) -> mf.Frame:
        n = max([k for k, s in enumerate(self.starts) if t >= s - GAP / 2] or [0])
        key, begin = self.keys[n], self.starts[n]
        f = mf.Frame(self.bg)
        rnd = random.Random(7)
        for k in range(46):  # water falling
            x, speed, r = rnd.randrange(10, 1070), rnd.randrange(260, 620), rnd.randrange(3, 8)
            y = (rnd.randrange(0, 1960) + t * speed) % 1960 - 20
            for j in range(3):
                f.put(self.drop(r - j), x, y - j * r * 2.2, 1.0, 0.55 - j * 0.15)
        f.put(self.title, 540, 335, 1 + 0.015 * math.sin(t * 2.4))
        f.put(self.ask, 540, 480)
        f.put(self.head, 520, 596)
        for s, x in zip(self.h, (240, 565, 800), strict=True):
            f.put(s, x, 596)
        done = key in ("note", "end_yt", "end_meta")
        for i, d in enumerate(DAYS):
            k = self.keys.index(d[0])
            on = self.starts[k] - 0.1
            y = ROW0 + i * STEP
            now = k == n
            s, a = mf.pop(t, 0.15 + i * 0.12, 0.4)
            f.put(self.lit if now else self.row, 520, y, s, a)
            f.put(self.planets[i], 135, y, s * (1.12 + 0.06 * math.sin(t * 6) if now else 1.0), a)
            f.put(self.names[i], 305, y, s, a)
            if t >= on or done:
                for kind, x, at in ((d[3], 560, on + 0.5), (d[4], 800, on + 1.2)):
                    s2, a2 = mf.pop(t, at, 0.4)
                    f.put(self.marks[kind], x - 75, y, s2 * 0.82, a2)
                    f.put(self.tags[kind], x + 38, y, s2, a2)
        lines = self.foot[key]
        a = mf.ease((t - begin + 0.1) / 0.3)
        gap = 66
        for j, line in enumerate(lines):
            f.put(line, 500, 1462 + (j - (len(lines) - 1) / 2) * gap, 1.0, a)
        return f

    _drops: dict = {}

    def drop(self, r: int) -> mf.Sprite:
        r = max(2, r)
        if r not in self._drops:
            s, c = mf.canvas(r * 4, r * 4)
            dot(c, r * 2, r * 2, r, (0.70, 0.90, 1.0))
            self._drops[r] = mf.Sprite.of(s)
        return self._drops[r]


def cover(film: Film, out: Path) -> None:
    """everything inside the middle square (y 420..1500)"""
    f = mf.Frame(film.bg)
    f.put(mf.words("తలస్నానం", 210, mf.GOLD, 960), 540, 570)
    f.put(mf.words("ఏ రోజు చేస్తే", 130, mf.CREAM, 940), 540, 790)
    f.put(mf.words("అదృష్టం?", 180, mf.GOLD, 940), 540, 990)
    for i, p in enumerate(film.planets):
        f.put(p, 138 + i * 134, 1180, 1.28)
    f.put(mf.panel(920, 170, (0.70, 0.02, 0.10, 0.98), 48, 6), 540, 1380)
    f.put(mf.words("స్త్రీలకు · పురుషులకు", 92, mf.CREAM, 860), 540, 1380)
    Image.fromarray(f.img).save(out, quality=93)


def speak(d: Path) -> None:
    from google import genai

    from channels.stories import live_voice

    client = genai.Client(api_key=os.environ["MAHANAVI_GEMINI_API_KEY"].strip(), http_options={"api_version": "v1beta"})
    for key, say in LINES:
        problem = None
        for model in live_voice.MODELS:
            try:
                x = live_voice.line(client, model, "Aoede", STYLE, say, tries=2)
                narration.write(str(d / f"{key}.wav"), x, live_voice.RATE)
                print(f"{key} {model} {len(x) / live_voice.RATE:.1f}s", flush=True)
                break
            except RuntimeError as err:
                problem = err
        else:
            raise SystemExit(f"{key} could not be read: {problem}")


def assemble(d: Path, end: str) -> dict:
    keys = [k for k, _ in LINES if not k.startswith("end")] + [f"end_{end}"]
    clips = [narration.read(str(d / f"{k}.wav")) for k in keys]
    rate = clips[0][1]
    pieces, starts, at = [np.zeros(int(LEAD * rate), np.float32)], [], LEAD
    for n, (x, _) in enumerate(clips):
        starts.append(round(at, 3))
        quiet = np.zeros(int((GAP if n < len(clips) - 1 else TAIL) * rate), np.float32)
        pieces += [x, quiet]
        at += (len(x) + len(quiet)) / rate
    narration.write(str(d / f"voice_{end}.wav"), np.concatenate(pieces), rate)
    return {"total": round(at, 3), "keys": keys, "starts": starts}


def build(d: Path) -> None:
    for end, name in (("meta", "meta.mp4"), ("yt", "youtube.mp4")):
        cues = assemble(d, end)
        film = Film(cues)
        silent, mix = d / f"silent_{end}.mp4", d / f"mix_{end}.wav"
        lf.encode(film, 0, round(film.total * FPS), silent)
        bells = {"total": film.total, "remedy": [0, 0, cues["starts"][6]], "close": [0, cues["starts"][-1]]}
        mf.soundtrack(d / f"voice_{end}.wav", bells, mix, d)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(d / name)], check=True)
        print(name, film.total, "s")
    cover(film, d / "thumb.jpg")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("build", "stills"))
    ap.add_argument("--dir", required=True, type=Path)
    a = ap.parse_args()
    a.dir.mkdir(parents=True, exist_ok=True)
    if a.what == "stills":
        keys = [k for k, _ in LINES[:-2]] + ["end_yt"]
        film = Film({"total": 50.0, "keys": keys, "starts": [0.2 + 5 * i for i in range(len(keys))]})
        for t in (2, 22, 47):
            Image.fromarray(film.draw(t).img).resize((540, 960)).save(a.dir / f"s{t}.jpg")
        cover(film, a.dir / "thumb.jpg")
        return
    speak(a.dir)
    build(a.dir)


if __name__ == "__main__":
    main()
