"""The 2027 by-rasi Shorts (new house, vehicle, students, abroad, children): the pelli yogam film with each
subject's own words, picture and closing art (owner 2026-12-28). Draws and times; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.y2027_film split --cat illu --take 1 --dir OUT
    PYTHONPATH=src:. python3 -m channels.stories.y2027_film build --name illu_mesha --dir OUT/illu_mesha
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import narration
from channels.stories import rasi_pelli_film as pf
from channels.stories.pelli_make import KEYS
from channels.stories.y2027_make import CATS, ORD
from channels.stories.ramlalla import dot, gold

mf, surface, TAU = pf.mf, pf.surface, 2 * math.pi
HERE = Path(__file__).parent / "y2027"


def load_story(name: str) -> dict:
    return json.loads((HERE / f"{name}.json").read_text(encoding="utf-8"))


def split(d: Path, cat: str, take: int) -> None:
    """one long clip -> each rasi's voice_raw.wav (its seven scenes and the two shared closing lines)"""
    scenes = json.loads((HERE / f"take_{cat}_{take}.json").read_text(encoding="utf-8"))["scenes"]
    x, rate = narration.read(str(d / "take.wav"))
    spans = narration.scene_spans(x, rate, [s["say"] for s in scenes])
    cut = [x[max(0, int((a - 0.08) * rate)): int((b + 0.15) * rate)] for a, b in spans]
    quiet = np.zeros(int(1.6 * rate), np.float32)
    for n in range(4):
        key = KEYS[4 * (take - 1) + n]
        parts = [*cut[7 * n: 7 * n + 7], cut[-2], cut[-1]]
        voice = np.concatenate([p for part in parts for p in (part, quiet)])
        out = d / f"{cat}_{key}"
        out.mkdir(parents=True, exist_ok=True)
        narration.write(str(out / "voice_raw.wav"), voice, rate)
    for s, (a, b) in zip(scenes, spans, strict=True):
        pace = len(narration.words_only(s["say"])) / max(0.1, b - a)
        print(f"{s['key']:8} {a:7.2f} {b - a:6.2f}s {pace:5.1f} c/s{'  <-- CHECK' if not 7 < pace < 24 else ''} {s['say'][:30]}")
    paces = [len(narration.words_only(s["say"])) / max(0.1, b - a) for s, (a, b) in zip(scenes, spans, strict=True)]
    if sum(not 6 < p < 28 for p in paces) > 1:
        raise SystemExit("the clip could not be split into its lines")


def allow_ordinals(live_voice) -> None:
    """a checker may write ఏడో ("seventh") as 7: such a digit is not a wrong date"""
    strict = live_voice.check
    if getattr(strict, "lenient", False):
        return

    def check(script: str, heard: str) -> tuple[bool, float]:
        ok, score = strict(script, heard)
        if ok or score < 0.9:
            return ok, score
        said, got = live_voice.parts(script)[0], list(live_voice.parts(heard)[0])
        for n, word in ORD.items():
            if word in script and got.count(n) > said.count(n):
                got.remove(n)
        return got == said, score

    check.lenient = True
    live_voice.check = check


def speak_live(d: Path, cat: str, take: int) -> None:
    """the take read line by line by a Live voice (no daily limit), every line checked against the script, then
    written out as each rasi's voice_raw.wav"""
    import os

    from channels.stories import live_voice

    key = os.environ["MAHANAVI_GEMINI_API_KEY"].strip()
    from google import genai

    allow_ordinals(live_voice)
    client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})
    scenes = json.loads((HERE / f"take_{cat}_{take}.json").read_text(encoding="utf-8"))["scenes"]
    clips = []
    for n, s in enumerate(scenes):
        problem = None
        for model in live_voice.MODELS:
            try:
                clips.append(live_voice.line(client, model, "Aoede", s.get("style", ""), s["say"], tries=4))
                print(f"line {n + 1}/{len(scenes)} {model} {len(clips[-1]) / live_voice.RATE:.1f}s", flush=True)
                break
            except RuntimeError as err:
                problem = err
        else:
            raise SystemExit(f"line {n + 1} could not be read: {problem}")
    quiet = np.zeros(int(1.6 * live_voice.RATE), np.float32)
    for k in range(4):
        rasi = KEYS[4 * (take - 1) + k]
        parts = [*clips[7 * k: 7 * k + 7], clips[-2], clips[-1]]
        out = d / f"{cat}_{rasi}"
        out.mkdir(parents=True, exist_ok=True)
        narration.write(str(out / "voice_raw.wav"), np.concatenate([p for x in parts for p in (x, quiet)]), live_voice.RATE)


def art(cat: str, size: float = 1.0, cy: int = 350):
    """the closing picture: a drawing of the subject in a ring of light with fireworks"""
    def draw(t: float, u: float) -> mf.Sprite:
        s, c = surface(1000, 700)
        m = pf.ease(u / 0.8)
        beat = 1 + 0.04 * math.sin(t * 5)
        pf.glow(c, 500, cy, 360 * size * m, (1.0, 0.75, 0.3), 0.75)
        c.save()
        c.translate(500, cy)
        c.scale(m * beat * 1.15 * size, m * beat * 1.15 * size)
        c.arc(0, 0, 210, 0, TAU)
        c.set_source_rgba(0.35, 0.03, 0.14, 0.95)
        c.fill_preserve()
        c.set_source(gold(-210, -210, 210, 210))
        c.set_line_width(14)
        c.stroke()
        c.set_line_width(18)
        c.set_line_cap(mf.cairo.LINE_CAP_ROUND)
        c.set_line_join(mf.cairo.LINE_JOIN_ROUND)
        c.set_source(gold(-150, -150, 150, 150))

        def path(pts, fill=False, close=False):
            c.move_to(*pts[0])
            for p in pts[1:]:
                c.line_to(*p)
            if close or fill:
                c.close_path()
            c.fill() if fill else c.stroke()

        def circle(x, y, r, fill=True):
            c.new_path()
            c.arc(x, y, r, 0, TAU)
            c.fill() if fill else c.stroke()

        if cat == "illu":
            path([(-140, -10), (0, -130), (140, -10)])
            path([(-105, -30), (-105, 115), (105, 115), (105, -30)])
            path([(-32, 115), (-32, 35), (32, 35), (32, 115)], fill=True)
        elif cat == "vahanam":
            path([(-150, 50), (-140, -5), (-80, -10), (-45, -75), (65, -75), (105, -10), (145, 5), (150, 50)], close=True)
            path([(5, -75), (5, -10)])
            for x in (-90, 90):
                circle(x, 60, 36)
        elif cat == "vidya":
            path([(0, -60), (-140, -100), (-140, 80), (0, 115), (140, 80), (140, -100), (0, -60), (0, 115)])
            for y in (-40, 0, 40):
                path([(-112, y - 20), (-28, y + 2)])
                path([(28, y + 2), (112, y - 20)])
        elif cat == "videsi":
            path([(0, -150), (22, -110), (22, -35), (150, 40), (150, 70), (22, 30), (18, 90), (55, 122), (55, 145), (0, 130),
                  (-55, 145), (-55, 122), (-18, 90), (-22, 30), (-150, 70), (-150, 40), (-22, -35), (-22, -110)], fill=True)
        else:  # a cradle with a moon over it
            path([(-120, -10), (-95, 75), (95, 75), (120, -10)], close=True)
            c.new_path()
            c.arc(0, 40, 130, 0.35, math.pi - 0.35)
            c.stroke()
            path([(-120, -10), (-120, -95)])
            circle(-30, -25, 38)
            circle(78, -105, 28)
        c.restore()
        for b in range(5):
            bx, by = (150, 850, 210, 800, 500)[b], (150, 190, 560, 540, 70)[b]
            v = (u - 0.6 - b * 0.35) % 2.0
            if u > 0.6 + b * 0.35 and v < 1.1:
                r = 130 * pf.ease(v / 1.1)
                for k in range(16):
                    a = k * TAU / 16
                    dot(c, bx + r * math.cos(a), by + r * math.sin(a) + 40 * v * v, 8 * (1 - v / 1.25), ((1, .85, .3), (.55, .85, 1), (1, .45, .6))[b % 3])
        return mf.Sprite.of(s)
    return draw


class Film(pf.Film):
    def __init__(self, cues: dict, st: dict):
        super().__init__(cues, st)
        c, r = CATS[st["cat"]], st["rasi"]
        self.series = mf.words(f"{r['name']} · {c['name']} 2027", 56, mf.CREAM, 860)
        self.sub = mf.words(f"{c['name']} 2027", 96, mf.CREAM, 880)
        self.ques = mf.words(c["ques"], 84, mf.CREAM, 830)
        self.head["dates"] = mf.words(c["head"], 92, mf.GOLD, 880)
        self.head["remedy"] = mf.words(c["remedy_head"], 92, mf.GOLD, 880)
        self.head["time"] = mf.words("ఎప్పుడు ఎలా ఉంటుంది?", 92, mf.GOLD, 880)
        self.label["care"] = mf.words(c["care_label"], 60, mf.CREAM, 830)
        self.label["remedy"] = mf.words(c["mantra"], 56, mf.CREAM, 840)
        self.confirm = mf.words(c["confirm"], 46, mf.CREAM, 840)
        crop = Image.open(Path("assets/images/deities") / f"{c['picture']}.jpg").size
        w, h = crop
        side_w = min(w, int(h * 640 / 600))
        self.shiva = mf.Picture(c["picture"], 640, 600, ((w - side_w) // 2, 0, (w + side_w) // 2, int(side_w * 600 / 640)))
        self.bless1 = mf.words(c["bless"][0], 130, mf.GOLD, 900)
        self.bless2 = mf.words(c["bless"][1], 100, mf.GOLD, 900)
        self.brave = mf.words(c["brave"], 100, mf.CREAM, 900)
        self.mandap = art(st["cat"], 0.8)(1.0, 1.0)  # the closing screen: this subject, not the wedding canopy


def cover(d: Path, st: dict) -> None:
    """everything inside the middle square (y 420..1500)"""
    film, _ = pf.load(d, "meta", st)
    c = CATS[st["cat"]]
    f = mf.Frame(film.bg)
    f.put(film.toran, 540, 150)
    f.put(mf.words(st["rasi"]["name"], 180, mf.GOLD, 960), 540, 540)
    f.put(mf.words(f"{c['name']} 2027", 112, mf.CREAM, 940), 540, 730)
    f.put(art(st["cat"])(1.0, 1.0), 540, 1030, 0.72)
    f.put(mf.panel(920, 170, (0.70, 0.02, 0.10, 0.98), 48, 6), 540, 1380)
    f.put(mf.words(c["ques"], 110, mf.CREAM, 860), 540, 1380)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def build(d: Path, name: str) -> None:
    st = load_story(name)
    pf.Film, pf.union, pf.GAP, pf.TAIL = Film, art(st["cat"], 0.72, 320), 0.25, 1.6
    pf.RINGS = False
    pf.HOLD = {"time": 0.3, "dates": 0.6, "finale": 1.2}
    pf.timing(d, st)
    pf.render(d, st)
    cover(d, st)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("split", "live", "build"))
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--cat", default="illu")
    ap.add_argument("--take", type=int, default=1)
    ap.add_argument("--name", default="")
    a = ap.parse_args()
    if a.what == "split":
        split(a.dir, a.cat, a.take)
    elif a.what == "live":
        speak_live(a.dir, a.cat, a.take)
    else:
        build(a.dir, a.name)


if __name__ == "__main__":
    main()
