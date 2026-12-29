"""What each rashi does when there is nothing to do (owner, 2026-12-29), for fun. Words are our own.
Draws on letgo_film's sky, discs and signs. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.freetime_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

lf.STORY = json.loads((Path(__file__).parent / "rashi_freetime.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = lf.STORY["traits"]


def timing(d: Path) -> None:
    x, rate = lf.narration.read(str(d / "aoede_a.wav"))
    scenes = lf.STORY["scenes"]
    spans = dict(zip((s["key"] for s in scenes),
                     lf.narration.scene_spans(x, rate, [s["say"] for s in scenes]), strict=True))
    for end in ("yt", "meta"):
        body = [s for s in scenes if not s["key"].startswith("end_")] + [lf.SC[f"end_{end}"]]
        voice, starts = lf.narration.assemble(x, rate, [spans[s["key"]] for s in body], gap=0.25, lead=0.15, tail=1.2)
        total = len(voice) / rate
        ends = [s - 0.25 for s in starts[1:]] + [total - 1.2]
        cues = {"total": round(total, 3), "keys": [s["key"] for s in body], "starts": [round(s, 3) for s in starts]}
        for s, a, b in zip(body, starts, ends, strict=True):
            cues[s["key"]] = [round(a + t, 2) for t in lf.mark_times(voice[int(a * rate):int(b * rate)], rate, s["say"], s["marks"])]
            print(f"{end} {s['key']:8} {a:7.2f} {b - a:5.2f}s {len(lf.narration.words_only(s['say'])) / (b - a):4.1f}/s")
        lf.narration.write(str(d / f"voice_{end}.wav"), voice, rate)
        (d / f"cues_{end}.json").write_text(json.dumps(cues), encoding="utf-8")
        print(end, "total", round(total, 1))


class Film(lf.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.header = mf.words("ఖాళీ సమయంలో ఏం చేస్తారు?", 54, mf.GOLD, 860)
        self.acts = [[mf.words(line, 100, mf.GOLD, 860) for line in lf.wrap(a, 100, 860)] for _, a, _ in lf.TRAITS]
        self.punch = [[mf.words(line, 62, lf.ROSE, 820) for line in lf.wrap(p, 62, 820)] for _, _, p in lf.TRAITS]
        self.h1 = mf.words("పని లేనప్పుడు", 132, mf.CREAM, 880)
        self.h2 = mf.words("మీ రాశి ఏం చేస్తుంది?", 108, mf.GOLD, 900)
        self.laugh = mf.words("నవ్వకుండా ఉండలేరు!", 84, lf.ROSE, 840)
        self.ask = mf.words("మీరు ఏం చేస్తారు?", 100, mf.CREAM, 860)

    def rashi(self, f, i, key, t, begin, end, out):
        _, act_at, punch_at = self.c[key]
        f.put(self.header, 540, 318, 1.0, out)
        s, o = mf.pop(t, begin + 0.02)
        self.wheel(f, t, 610, 215, o * out, i)
        f.put(self.disc, 540, 610, s * (1 + 0.02 * math.sin(t * 3)), o * out)
        f.put(self.signs[i], 540, 610, s * (1 + 0.03 * math.sin(t * 3)), o * out)
        f.put(self.names[i], 540, 910, s, o * out)
        s, o = mf.pop(t, act_at - 0.1, 0.55)
        for n, line in enumerate(self.acts[i]):
            f.put(line, mf_cx, 1050 + 110 * n, s, o * out)
        s, o = mf.pop(t, punch_at - 0.1)
        for n, line in enumerate(self.punch[i]):
            f.put(line, mf_cx, 1150 + 110 * (len(self.acts[i]) - 1) * 0.6 + 72 * n, s, o * out)
        for k in range(12):
            f.put(self.lit if k <= i else self.unlit, 540 + (k - 5.5) * 52, 1484, 1.0, out)

    def hook(self, f, t, key, begin, end, out):
        _, pick, last = self.c[key]
        self.wheel(f, t * 3, 870, 290, out)
        f.put(self.disc_big, 540, 870, 0.75 + 0.02 * math.sin(t * 4), out)
        f.put(self.signs[int(t * 3) % 12], 540, 870, 1.3, out)
        f.put(self.h1, 540, 350, 1.0, out)
        s, o = mf.pop(t, begin + 0.3)
        f.put(self.h2, 540, 484, s, o * out)
        s, o = mf.pop(t, last)
        f.put(self.laugh, mf_cx, 1200, s * (1 + 0.04 * math.sin(t * 6)), o * out)

    def end_yt(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.wheel(f, t, 700, 320, 1.0)
        f.put(self.disc_big, 540, 700, 0.7, 1.0)
        f.put(self.signs[int(t * 2) % 12], 540, 700, 1.3)
        f.put(self.ask, mf_cx, 340, 1.0, mf.ease((t - begin) / 0.4))
        s, o = mf.pop(t, b)
        f.put(self.cmt, mf_cx, 1100, s, o)
        s, o = mf.pop(t, c)
        f.put(self.button, mf_cx, 1210, s, o)
        f.put(self.press, mf_cx + 48, 1212, s, o)

    def end_meta(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        self.wheel(f, t, 700, 320, 1.0)
        f.put(self.disc_big, 540, 700, 0.7, 1.0)
        f.put(self.signs[int(t * 2) % 12], 540, 700, 1.3)
        f.put(self.ask, mf_cx, 340, 1.0, mf.ease((t - begin) / 0.4))
        s, o = mf.pop(t, c)
        f.put(self.fplate, mf_cx, 1190, s, o)
        f.put(self.follow, mf_cx, 1190, s, o)

    def draw(self, t):
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        out = 1.0 if n == len(self.keys) - 1 else mf.clamp((end - t) / 0.18)
        f = self.background(t)
        if key.startswith("r"):
            self.rashi(f, int(key[1:]), key, t, begin, end, out)
        else:
            {"hook": self.hook, "end_yt": self.end_yt, "end_meta": self.end_meta}[key](f, t, key, begin, end, out)
        self.subtitle(f, key, t, out)
        return f

    def background(self, t):
        a = mf.clamp(t / self.total)
        f = mf.Frame(lf.cv2.addWeighted(self.night, 1 - 0.6 * a, self.dawn, 0.6 * a, 0))
        for x, y, ph, sp in self.glints:
            f.put(self.glint, x, y, 1.0, max(0.0, math.sin(t * sp + ph)))
        for k, (x, y, size, speed) in enumerate(self.flow):
            f.put(self.diyas[(int(t * 10) + k) % 8], (x + speed * t) % (lf.W + 200) - 100, y + 6 * math.sin(t * 1.4 + k), size)
        return f


mf_cx = lf.CX


def render(d: Path) -> None:
    work = d / "work"
    work.mkdir(exist_ok=True)
    body, cut = work / "body.mp4", 0
    for end, name in (("yt", "youtube.mp4"), ("meta", "meta.mp4")):
        film, cues = load(d, end)
        split = round(film.edges[-2] * lf.FPS)
        if not cut:
            cut = split
            lf.encode(film, 0, cut, body)
        assert split == cut
        tail, mix = work / f"tail_{end}.mp4", work / f"mix_{end}.wav"
        lf.encode(film, cut, round(film.total * lf.FPS), tail)
        (work / "list.txt").write_text(f"file '{body.resolve()}'\nfile '{tail.resolve()}'\n")
        bells = {"total": film.total, "remedy": [0, 0, cues["starts"][1]], "close": [0, cues["starts"][-1]]}
        print(f"sound {mf.soundtrack(d / f'voice_{end}.wav', bells, mix, work):.1f} LUFS")
        lf.subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-i", str(mix),
                           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", str(lf.SR),
                           "-shortest", "-movflags", "+faststart", str(d / name)], check=True)
        print(name, round(film.total, 1), "s")


def load(d, end):
    cues = json.loads((d / f"cues_{end}.json").read_text(encoding="utf-8"))
    return Film(cues), cues


def cover(d: Path) -> None:
    film = Film({"total": 20.0, "keys": ["hook"], "starts": [0.0], "hook": [0, 1, 2]})
    f = mf.Frame(lf.cv2.addWeighted(film.night, 0.55, film.dawn, 0.45, 0))
    for text, size, colours, y in (("పని లేనప్పుడు", 140, mf.CREAM, 500), ("12 రాశుల వాళ్ళు", 124, mf.GOLD, 660)):
        f.put(mf.words(text, size, colours, 900), 540, y)
    film.wheel(f, 0.0, 970, 225, 1.0)
    f.put(mf.words("?", 230, mf.CREAM, 300), 540, 970)
    f.put(mf.words("ఏం చేస్తారు?", 160, lf.WHITE, 900), 540, 1320)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("timing", "stills", "render", "cover"))
    ap.add_argument("--dir", required=True, type=Path)
    a = ap.parse_args()
    if a.what == "timing":
        timing(a.dir)
    elif a.what == "render":
        render(a.dir)
    elif a.what == "cover":
        cover(a.dir)
    else:
        film, _ = load(a.dir, "yt")
        shots = []
        for k in ("hook", "r0", "r3", "r7", "r10", "r11", "end_yt"):
            n = film.keys.index(k)
            f = film.draw(film.edges[n] + 0.85 * (film.edges[n + 1] - film.edges[n]))
            for line in mf.unsafe(f.boxes):
                print(k, line)
            shots.append(Image.fromarray(f.img).resize((360, 640), Image.LANCZOS))
        sheet = Image.new("RGB", (1440, 1280))
        for k, s in enumerate(shots):
            sheet.paste(s, (360 * (k % 4), 640 * (k // 4)))
        sheet.save(a.dir / "sheet.jpg", quality=90)


if __name__ == "__main__":
    main()
