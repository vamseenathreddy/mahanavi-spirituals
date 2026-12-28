"""2027 రాశి శాంతి, one Short per rasi (2026-12-28). Draws and times the film; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.shanti_film timing|stills|render|cover --rasi mesha --dir DIR
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories import rasi_pelli_film as rp
from channels.stories.muhurta_2027_film import petal, toran
from channels.stories.ramlalla import ORANGE, RED, YELLOW
from channels.stories.rashi_2027_film import mark_times
from mahanavi.video.rashi_business_anim import SR

rp.RINGS = False  # no wedding rings under the stars here
GAP, LEAD, TAIL = 0.3, 0.2, 1.6
HOLD = {"state": 0.4, "story": 0.6}
W, FPS = mf.W, mf.FPS
ease, clamp = mf.ease, mf.clamp


def story(rasi: str) -> dict:
    return json.loads((Path(__file__).parent / "shanti" / f"{rasi}.json").read_text(encoding="utf-8"))


def timing(d: Path, st: dict) -> None:
    x, rate = narration.read(str(d / "voice_raw.wav"))
    scenes = st["scenes"]
    spans = narration.scene_spans(x, rate, [s["say"] for s in scenes])
    body = len(scenes) - 2
    for end, last in (("yt", body), ("meta", body + 1)):
        keep = [*range(body), last]
        voice, starts = narration.assemble(x, rate, [spans[i] for i in keep], gap=GAP, lead=LEAD, tail=TAIL)
        parts, at = [], 0
        for k, i in enumerate(keep[:-1]):
            cut = int((starts[k + 1] - GAP / 2) * rate)
            parts += [voice[at:cut], np.zeros(int(HOLD.get(scenes[i]["key"], 0) * rate), np.float32)]
            at = cut
        voice = np.concatenate([*parts, voice[at:]])
        extra = 0
        for k in range(1, len(starts)):
            extra += HOLD.get(scenes[keep[k - 1]]["key"], 0)
            starts[k] += extra
        total = len(voice) / rate
        ends = [s - GAP for s in starts[1:]] + [total - TAIL]
        cues = {"total": round(total, 3), "keys": [scenes[i]["key"] for i in keep], "starts": [round(s, 3) for s in starts]}
        for i, a, b in zip(keep, starts, ends, strict=True):
            s = scenes[i]
            cues[s["key"]] = [round(a + t, 2) for t in mark_times(voice[int(a * rate): int(b * rate)], rate, s["say"], s["marks"])]
        narration.write(str(d / f"voice_{end}.wav"), voice, rate)
        (d / f"cues_{end}.json").write_text(json.dumps(cues), encoding="utf-8")
        print(end, "total", round(total, 1))


def picture(name: str) -> tuple[mf.Picture, int]:
    """the god picture without its border, and the height it is shown at"""
    w, h = Image.open(mf.IMG / f"{name}.jpg").size
    top = 0.0 if name == "hanuman_g1" else 0.05
    crop = (round(w * 0.04), round(h * top), round(w * 0.96), round(h * 0.93))
    if w > h:
        return mf.Picture(name, 860, 480, crop), 480
    return mf.Picture(name, 500, 640, crop, 1.01 if name == "hanuman_g1" else 1.06), 640


class Film:
    def __init__(self, cues: dict, st: dict):
        self.c, self.st = cues, st
        r = self.r = st["rasi"]
        sc = {s["key"]: s for s in st["scenes"]}
        self.keys, self.total = cues["keys"], cues["total"]
        self.edges = [0.0, *[s - GAP / 2 for s in cues["starts"][1:]], self.total]
        self.bg = lf.sky((8, 6, 40), (40, 14, 74), (110, 40, 70), (36, 10, 46), (54, 20, 54), 300, True)
        self.subs = {k: [[mf.words(t, 54, lf.WHITE, 830, edge=(30, 6, 30)) for t in lf.wrap(line, 54, 830)]
                         for line in lf.sentences(sc[k]["say"], sc[k]["marks"])] for k in self.keys}
        self.plate = mf.panel(866, 176, (0.07, 0.01, 0.08, 0.85), 34, 3)
        self.toran, self.blessing = toran(), picture("ganesha_g2")[0]
        self.petals = [petal(rgb) for rgb in (ORANGE, YELLOW, RED, (1.0, 0.55, 0.65))]
        self.diyas = [mf.diya(k) for k in range(8)]
        self.series = mf.words(f"{r['name']} · 2027 శాంతులు", 56, mf.CREAM, 860)
        self.name = mf.words(r["name"], 170, mf.GOLD, 900)
        self.sub = mf.words("2027 శాంతులు", 104, mf.CREAM, 880)
        self.red = mf.panel(866, 140, (0.66, 0.02, 0.10, 0.96), 40, 5)
        self.ques = mf.words("ఏ శాంతి చేయాలి?", 96, mf.CREAM, 830)
        self.head = {"state": mf.words("2027లో శని", 96, mf.GOLD, 880), "story": mf.words(r["story"][1], 84, mf.GOLD, 880)}
        self.rows = [(mf.panel(880, 224, (0.13, 0.05, 0.22, 0.94) if i != 1 else (0.50, 0.03, 0.08, 0.96), 40, 4),
                      mf.words(a, 56, mf.GOLD, 800), mf.words(b, 70, mf.CREAM, 820)) for i, (a, b) in enumerate(r["timeline"])]
        self.cards = {}
        self.tag = mf.panel(866, 120, (0.98, 0.72, 0.16, 1.0), 40, 5)
        for k, (pic, head, when) in enumerate(r["cards"]):
            self.cards[f"r{k + 1}"] = (*picture(pic), mf.words(head, 84, mf.GOLD, 880), mf.plain(when, 58, (70, 8, 30), 800))
        self.spic = picture(r["story"][0])
        self.brave = mf.words("భయం వద్దు!", 130, mf.GOLD, 900)
        self.faith = mf.words("భక్తి ఉంటే చాలు", 96, mf.CREAM, 900)
        self.next = mf.words(f"తదుపరి: {r['next']}" if r["next"] else "12 రాశులు పూర్తి!", 110, mf.GOLD, 920)
        self.soon = mf.words("మీ ఇంట శుభం జరగాలి", 66, mf.CREAM, 830)
        self.button = mf.subscribe_button()
        self.press = mf.plain("సబ్‌స్క్రైబ్ చేయండి", 52, (255, 255, 255), 500)
        self.follow = mf.words("తదుపరి రాశి కోసం ఫాలో అవ్వండి" if r["next"] else "మరిన్ని విశేషాల కోసం ఫాలో అవ్వండి", 50, mf.CREAM, 790)
        self.fplate = mf.panel(840, 100, (0.30, 0.02, 0.20, 0.95), 40, 3)

    def draw(self, t: float) -> mf.Frame:
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        out = 1.0 if n == len(self.keys) - 1 else clamp((end - t) / 0.18)
        u, m = t - begin, self.c[key]
        f = mf.Frame(self.bg)
        f.put(self.toran, 540 + 6 * math.sin(t * 1.3), 150 + 3 * math.sin(t * 2.1))
        for k in range(7):
            f.put(self.diyas[(int(t * 10) + k) % 8], k * 175 + 15, 1690 + (k % 2) * 60, 0.6)
        breathe = 1 + 0.016 * math.sin(t * 2.6)

        def pop(at):
            s, a = mf.pop(t, at, 0.6)
            return s, a * out

        if key == "hook":
            f.put(self.name, 540, 420, 1.0, out)
            f.put(self.sub, 540, 590, 1.0, out)
            f.put(rp.constellation(self.r["stars"], t, u + 0.5), 540, 880, breathe, out)
            f.put(self.red, 500, 1185, *pop(m[-1]))
            f.put(self.ques, 500, 1185, *pop(m[-1]))
        else:
            if not key.startswith("end"):
                f.put(self.series, 540, 325, 1.0, out)
            if key in self.head:
                f.put(self.head[key], 540, 435, *pop(begin + 0.02))
            if key == "state":
                for i, (panel, a, b) in enumerate(self.rows):
                    s, al = pop(begin + 0.2 + i * 0.9)
                    cy = 650 + i * 244
                    f.put(panel, 505, cy, s, al)
                    f.put(a, 505, cy - 50, s, al)
                    f.put(b, 505, cy + 48, s, al)
            elif key in self.cards:
                pic, h, head, when = self.cards[key]
                f.put(head, 540, 435, *pop(begin + 0.02))
                pic.put(f, 540, 505 + h / 2 if h == 640 else 780, u / (end - begin), out)
                y = 1195 if h == 640 else 1120
                f.put(self.tag, 500, y, *pop(begin + 0.6))
                f.put(when, 500, y, *pop(begin + 0.6))
            elif key == "story":
                pic, h = self.spic
                pic.put(f, 540, 525 + h / 2 if h == 640 else 830, u / (end - begin), out)
            elif key == "close":
                f.put(rp.constellation(self.r["stars"], t, 9.0), 540, 720, breathe, out)
                f.put(self.brave, 540, 1010, *pop(begin + 0.1))
                f.put(self.faith, 540, 1160, *pop(m[1]))
            elif key.startswith("end"):
                f.put(self.next, 540, 420, *pop(begin + 0.05))
                self.blessing.put(f, 540, 830, u / (end - begin), out)
                f.put(self.soon, 500, 1210, *pop(begin + 0.3))
                s, a = pop(begin + 0.4)
                if key == "end_yt":
                    f.put(self.button, 500, 1320, s * (1 + 0.04 * math.sin(t * 7)), a)
                    f.put(self.press, 500, 1320, s * (1 + 0.04 * math.sin(t * 7)), a)
                else:
                    f.put(self.fplate, 500, 1320, s, a)
                    f.put(self.follow, 500, 1320, s, a)
        for k in range(22):
            x = (30 + (k * 53) % 90) if k % 2 else (W - 30 - (k * 41) % 90)
            y = (k * 173 + t * (130 + 17 * (k % 5))) % 1900 - 40
            f.put(self.petals[k % 4], x + 18 * math.sin(t * 2 + k), y, 0.8 + 0.1 * (k % 4), 0.9)
        now = sum(1 for at in m if t >= at - 0.12) - 1
        if now >= 0 and not key.startswith("end"):
            lines = self.subs[key][now]
            a = ease((t - m[now] + 0.12) / 0.2) * out
            f.put(self.plate, 500, 1374, 1.0, out)
            for k, line in enumerate(lines):
                f.put(line, 500, 1374 + (k - (len(lines) - 1) / 2) * 70, 1.0, a)
        return f


def load(d: Path, end: str, st: dict) -> tuple[Film, dict]:
    cues = json.loads((d / f"cues_{end}.json").read_text(encoding="utf-8"))
    return Film(cues, st), cues


def render(d: Path, st: dict) -> None:
    work = d / "work"
    work.mkdir(exist_ok=True)
    body, cut = work / "body.mp4", 0
    for end, name in (("meta", "meta.mp4"), ("yt", "youtube.mp4")):
        film, cues = load(d, end, st)
        if not cut:
            cut = round(film.edges[-2] * FPS)
            lf.encode(film, 0, cut, body)
        tail = work / f"tail_{end}.mp4"
        lf.encode(film, cut, round(film.total * FPS), tail)
        (work / "list.txt").write_text(f"file '{body.resolve()}'\nfile '{tail.resolve()}'\n", encoding="utf-8")
        silent = work / f"video_{end}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-c", "copy", str(silent)], check=True)
        mix = work / f"mix_{end}.wav"
        bells = {"total": film.total, "remedy": [0, 0, cues["r1"][0]], "close": [0, cues["close"][0]]}
        loud = mf.soundtrack(d / f"voice_{end}.wav", bells, mix, work)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(d / name)], check=True)
        print(name, round(film.total, 1), "s", f"{loud:.1f} LUFS")


def cover(d: Path, st: dict) -> None:
    """the whole question, everything inside the middle square (y 420..1500)"""
    film, _ = load(d, "meta", st)
    f = mf.Frame(film.bg)
    f.put(film.toran, 540, 150)
    f.put(mf.words(f"{st['rasi']['name']} వారు", 170, mf.GOLD, 980), 540, 505)
    f.put(mf.words("2027లో ఎలాంటి", 140, mf.CREAM, 980), 540, 690)
    f.put(mf.words("శాంతులు చేసుకోవాలి?", 130, mf.GOLD, 990), 540, 860)
    name = st["rasi"]["cards"][0][0]
    w, h = Image.open(mf.IMG / f"{name}.jpg").size
    top = 0.0 if name == "hanuman_g1" else 0.05
    crop = (round(w * 0.04), round(h * top), round(w * 0.96), round(h * 0.93))
    size = (800, 446) if w > h else (430, 540)
    mf.Picture(name, *size, crop, 1.01).put(f, 540, 1225, 0.3)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("timing", "stills", "render", "cover"))
    ap.add_argument("--rasi", default="mesha")
    ap.add_argument("--dir", required=True, type=Path)
    a = ap.parse_args()
    st = story(a.rasi)
    if a.what == "timing":
        timing(a.dir, st)
    elif a.what == "render":
        render(a.dir, st)
    elif a.what == "cover":
        cover(a.dir, st)
    else:
        shots = []
        film, _ = load(a.dir, "meta", st)
        for n, key in enumerate(film.keys):
            f = film.draw(film.edges[n] + 0.85 * (film.edges[n + 1] - film.edges[n]))
            for line in mf.unsafe(f.boxes):
                print(key, line)
            shots.append(Image.fromarray(f.img).resize((360, 640), Image.LANCZOS))
        sheet = Image.new("RGB", (360 * 5, 640 * ((len(shots) + 4) // 5)))
        for k, s in enumerate(shots):
            sheet.paste(s, (360 * (k % 5), 640 * (k // 5)))
        sheet.save(a.dir / "sheet.jpg", quality=90)


if __name__ == "__main__":
    main()
