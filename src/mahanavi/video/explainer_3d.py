"""3D explainer videos for Reddy Linux: realistic Three.js scenes, real photos and real web pages, a natural English voice, music and sound effects. 1920x1080, 30 fps; length "reel" is a vertical 1080x1920 Short with word captions.

A video is one JSON file in content/tech_3d/ (format and rules: its README). Every action on screen is tied to a spoken word, so picture and voice always agree.
Steps (GitHub Actions runs them on several machines; the voice and the real pages need an open network):

    python -m mahanavi.video.explainer_3d check  NAME.json
    python -m mahanavi.video.explainer_3d make   NAME.json WORK [--fake]       real material, voice, sound, timeline -> WORK/
    python -m mahanavi.video.explainer_3d stills WORK OUT                      contact sheets to look at before publishing
    python -m mahanavi.video.explainer_3d part   WORK K N                      render part K of N -> WORK/part_KK.mp4
    python -m mahanavi.video.explainer_3d join   WORK OUT.mp4                  all parts + sound
    python -m mahanavi.video.explainer_3d review WORK OUT.mp4 DIR              checks the finished file (fails if something is wrong) and makes a small copy to look at
--fake: silent stand-in voice and stand-in pictures (layout tests without a network)."""
from __future__ import annotations

import argparse
import asyncio
import bisect
import http.server
import json
import math
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[3]
DIR, WEB = ROOT / "content/tech_3d", ROOT / "web3d"
W, H, FPS = 1920, 1080, 30
VOICES = ("en-US-AndrewMultilingualNeural", "en-US-AndrewNeural", "en-US-BrianMultilingualNeural", "en-US-GuyNeural", "en-GB-RyanNeural")
RATE = "-6%"      # a calm, clear pace
# Names the voice gets wrong, with the spelling it is given instead. Text on screen keeps the real spelling.
SAY_AS = {"Reddy": "Red-dee"}      # plain "Reddy" comes out as "ready" (owner, 23 Dec 2026)
WPS = 2.75        # words a second at that pace (measured on 22 Dec 2026: 643 words, 259 s)
SECONDS = {"short": (240, 300), "long": (480, 540), "reel": (26, 60)}      # "reel" = a vertical Short (1080x1920) for YouTube Shorts
AHAS = {"short": 3, "long": 5, "reel": 0}
SETS = {"earth", "desk", "datacenter", "photo", "keys", "chip", "layers", "compare", "cards"}
BEAT_ONLY = {"key", "talk", "aha", "num", "label", "pin", "list", "quiz"}      # these leave with the beat unless "hold" says otherwise
ACTS = BEAT_ONLY | {"subscribe", "light", "packet", "arc", "dots", "swarm", "mark", "type", "go", "load", "out", "drop", "show", "link", "tick", "cross", "open", "close", "flow", "grow"}
CHAPTER_S, BEAT_GAP, SCENE_GAP, HEAD, TAIL = 2.9, .12, .75, .6, 2.6


def tall(g: dict) -> bool:
    return g.get("length") == "reel"


def pace(g: dict) -> dict:
    """speaking speed and pauses: a Short is quicker than a long video and ends right after the last word"""
    if tall(g):
        return {"rate": "+4%", "wps": 3.0, "beat": .08, "scene": .28, "head": .12, "tail": .9}
    return {"rate": RATE, "wps": WPS, "beat": BEAT_GAP, "scene": SCENE_GAP, "head": HEAD, "tail": TAIL}


# ---------------------------------------------------------------- the spec
def load(path: str | Path) -> dict:
    p = Path(path)
    p = p if p.exists() else DIR / f"{path}.json"
    g: dict = json.loads(p.read_text(encoding="utf-8"))
    bad = check(g)
    if bad:
        raise ValueError(f"{p.name}: " + "; ".join(bad))
    return g


def words(g: dict) -> int:
    return sum(len(b["say"].split()) for s in g["scenes"] for b in s["beats"])


def estimate(g: dict) -> float:
    """length of the finished video in seconds, right to about 3 percent"""
    beats, q = [b for s in g["scenes"] for b in s["beats"]], pace(g)
    return float(words(g) / q["wps"] + len(g["scenes"]) * (q["scene"] + .15) + len(beats) * q["beat"] + sum(float(b.get("pause", 0)) for b in beats) + q["head"] + q["tail"])


_plain = lambda s: str(s or "").replace("**", "")  # noqa: E731
_norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()  # noqa: E731


def check(g: dict) -> list[str]:
    bad = [f"missing {k}" for k in ("title", "length", "headline", "sub", "category", "ask", "tags", "scenes", "sources", "thumb") if k not in g]
    if bad:
        return bad
    if g["length"] not in SECONDS:
        return ["length must be short, long or reel"]
    if len(g["title"]) > 100:
        bad.append("title over 100 characters")
    lo, hi = SECONDS[g["length"]]
    if not lo + 4 <= estimate(g) <= hi - 4:
        bad.append(f"narration has {words(g)} words, that makes about {estimate(g):.0f} s, a {g['length']} video needs {lo + 4} to {hi - 4} s (one second is {pace(g)['wps']} words)")
    reel, wide = tall(g), 14 if tall(g) else 20
    if not 1 <= len(g["headline"]) <= 3 or any(len(_plain(x)) > wide for x in g["headline"]):
        bad.append(f"headline: 1 to 3 lines of {wide} characters")
    if len(g["thumb"].get("text", [])) not in (1, 2, 3) or any(len(_plain(x)) > 14 for x in g["thumb"]["text"]):
        bad.append("thumb.text: 1 to 3 lines of 14 characters")
    if not all(str(s.get("url", "")).startswith("http") and s.get("fact") for s in g["sources"]) or len(g["sources"]) < 3:
        bad.append("sources: at least 3, each with fact and url")
    A = g.get("assets", {})
    sc = g["scenes"]
    kinds = [s.get("set") for s in sc]
    if set(kinds) - SETS:
        bad.append(f"unknown set {set(kinds) - SETS}")
    if len(set(kinds)) < (3 if reel else 4):
        bad.append(f"use at least {3 if reel else 4} different sets")
    real = sum(1 for s in sc if s.get("set") == "photo" or s.get("data", {}).get("page") or s.get("data", {}).get("terminal") or s.get("data", {}).get("image"))
    if real < (3 if reel else 4):
        bad.append(f"only {real} scenes show real material (photo, web page, terminal), need {3 if reel else 4}")
    if sum(1 for s in sc if s.get("set") == "photo") < 2:
        bad.append("use at least 2 real photos")
    ahas = sum(1 for s in sc for b in s["beats"] for a in b.get("do", []) if a.get("act") == "aha")
    if not AHAS[g["length"]] <= ahas <= AHAS[g["length"]] + 3:
        bad.append(f"{ahas} 'aha' moments, need {AHAS[g['length']]} to {AHAS[g['length']] + 3}")
    if not reel and sum(1 for s in sc if s.get("title")) < 4:
        bad.append("at least 4 scenes need a title (they become the chapters)")
    if reel and sum(1 for s in sc for b in s["beats"] for a in b.get("do", []) if a.get("act") == "subscribe") != 1:
        bad.append("a Short asks for the subscription once: one 'subscribe' act near the end")
    for i, s in enumerate(sc, 1):
        d, tag = s.get("data", {}), f"scene {i}"
        if i > 2 and kinds[i - 1] == kinds[i - 2] == kinds[i - 3] and s.get("set") != "photo":
            bad.append(f"{tag}: third {s['set']} scene in a row")
        for kind, key in (("photos", "image"), ("pages", "page")):
            if d.get(key) and d[key] not in {**A.get(kind, {}), **A.get("photos", {}), **A.get("pages", {})}:
                bad.append(f"{tag}: {key} '{d[key]}' is not in assets")
        if len(_plain(s.get("title")).replace("\n", " ")) > 44:
            bad.append(f"{tag}: title over 44 characters")
        for j, b in enumerate(s["beats"], 1):
            t2, n = f"{tag} beat {j}", len(b["say"].split())
            if not 4 <= n <= (40 if reel else 62):
                bad.append(f"{t2}: {n} words, use 4 to {40 if reel else 62}")
            for a in b.get("do", []):
                k = a.get("act")
                if k not in ACTS:
                    bad.append(f"{t2}: unknown act {k}")
                    continue
                for f in ("at", "until"):
                    if isinstance(a.get(f), str) and a[f] not in ("beat", "scene") and _norm(a[f]) not in _norm(b["say"]):
                        bad.append(f"{t2}: {k}.{f} '{a[f]}' is not spoken in this beat")
                lim = {"key": (2, 40), "aha": (2, 34), "talk": (1, 90)}.get(k)
                if lim and (len(a["text"].split("\n")) > lim[0] or any(len(_plain(x)) > lim[1] for x in a["text"].split("\n"))):
                    bad.append(f"{t2}: {k} text, at most {lim[0]} lines of {lim[1]} characters")
                if k == "quiz" and (len(a.get("options", [])) not in (2, 3) or not 0 <= a.get("answer", -1) < len(a["options"]) or len(_plain(a.get("q"))) > 80 or any(len(_plain(x)) > 14 for x in a["options"]) or _norm(a.get("reveal", "?")) not in _norm(" ".join(x["say"] for x in s["beats"][j:]))):
                    bad.append(f"{t2}: quiz needs q (max 80), 2 or 3 options of 14 characters, answer (0 to 2) and reveal: words spoken in a later beat of this scene")
                if k in ("label", "pin") and (len(_plain(a.get("label"))) > 30 or len(_plain(a.get("sub"))) > 44):
                    bad.append(f"{t2}: label up to 30, sub up to 44 characters")
    if "\u2014" in json.dumps(g, ensure_ascii=False):
        bad.append("em dash")
    return bad


# ---------------------------------------------------------------- voice
def _tts(text: str, v: str, dst: Path, tries: int = 7, rate: str = RATE) -> list:
    """one passage in one breath, so the speech flows; returns [(start, length, word)] in seconds"""
    import edge_tts
    last = ""
    for k in range(tries):
        try:
            marks, buf = [], bytearray()

            async def go() -> None:
                async for c in edge_tts.Communicate(text, v, rate=rate, boundary="WordBoundary").stream():  # noqa: B023
                    if c["type"] == "audio":
                        buf.extend(c["data"])  # noqa: B023
                    elif c["type"] == "WordBoundary":
                        marks.append((c["offset"] / 1e7, c["duration"] / 1e7, c["text"]))  # noqa: B023
            asyncio.run(go())
            if len(buf) > 2000 and len(marks) > .8 * len(re.findall(r"\w[\w.'-]*", text)):
                raw = dst.with_suffix(".mp3")
                raw.write_bytes(bytes(buf))
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-ar", "48000", "-ac", "1", "-sample_fmt", "s16", str(dst)], check=True, timeout=180)
                return marks
            last = f"{len(buf)} bytes, {len(marks)} word times"
        except Exception as exc:  # noqa: BLE001
            last = f"{type(exc).__name__}: {str(exc)[:120]}"
        print(f"voice {v}, try {k + 1}: {last}")
        time.sleep(2 + 3 * k)
    raise RuntimeError(f"voice {v}: {last}")


def _fake_tts(text: str, dst: Path) -> list:
    import numpy as np

    from mahanavi.video.explainer_3d_sound import SR, write_wav
    t, out = .1, []
    for w in text.split():
        d = .13 + .052 * len(w)
        out.append((t, d, w.strip(".,?!:;\"'")))
        t += d + (.42 if w[-1] in ".?!" else .18 if w[-1] in ",:;" else .03)
    write_wav(dst, np.zeros(int((t + .2) * SR), np.float32))
    return out


def _align(text: str, marks: list) -> list:
    """character position in the script -> second: [(char, start, end)]"""
    low, p, out = text.lower(), 0, []
    for s, d, w in marks:
        k = low.find(w.lower().strip(), p)
        if k < 0 or k - p > 60:
            continue
        out.append((k, s, s + d))
        p = k + len(w)
    return out


def _spoken(text: str, say_as: dict | None = None) -> tuple[str, Callable[[int], int]]:
    """the text the voice is given (SAY_AS and the file's own "say_as" applied), and the way from a position in it back to the position in the script"""
    out, spans, last, names = "", [], 0, {**SAY_AS, **(say_as or {})}
    for m in re.finditer("|".join(rf"(?<![\w-]){re.escape(n)}(?![\w-])" for n in sorted(names, key=len, reverse=True)), text):
        out += text[last:m.start()]
        spans.append((len(out), len(out) + len(names[m.group()]), m.start(), m.end()))
        out, last = out + names[m.group()], m.end()

    def back(k: int) -> int:
        shift = 0
        for a, b, c, d in spans:      # a..b in the spoken text is c..d in the script
            if k < a:
                break
            if k < b:
                return c
            shift = d - b
        return k + shift
    return out + text[last:], back


def voice(g: dict, work: Path, fake: bool) -> dict:
    """adds start and end to every scene and beat, resolves the 'at' words, writes voice.wav"""
    import numpy as np

    from mahanavi.video.explainer_3d_sound import SR, read_wav, write_wav
    texts, spans = [], []
    for s in g["scenes"]:
        t, sp = "", []
        for b in s["beats"]:
            a = re.sub(r"\s+", " ", b["say"]).strip()
            t += (" " if t else "")
            sp.append((len(t), len(t) + len(a)))
            t += a
        texts.append(t)
        spans.append(sp)
    v = g.get("voice", VOICES[0])
    marks: list = []
    said, q = [_spoken(t, g.get("say_as")) for t in texts], pace(g)
    for name in [v] + [x for x in VOICES if x != v]:      # the whole video is spoken by ONE voice, never a mix
        try:
            with ThreadPoolExecutor(max_workers=3) as ex:
                marks = list(ex.map(lambda i: _fake_tts(said[i][0], work / f"v{i:02d}.wav") if fake else _tts(said[i][0], name, work / f"v{i:02d}.wav", rate=q["rate"]), range(len(texts))))  # noqa: B023
            print(f"voice: {'stand-in' if fake else name}, {sum(len(q) for q in marks)} words timed")
            break
        except RuntimeError as exc:
            print(f"::warning::{exc}; trying another voice for the whole video")
    if not marks:
        raise RuntimeError("no voice available")
    out: dict = json.loads(json.dumps(g))
    T, parts = q["head"], [np.zeros(int(q["head"] * SR), np.float32)]
    for i, s in enumerate(out["scenes"]):
        x, al = read_wav(work / f"v{i:02d}.wav"), [(said[i][1](k), p, q) for k, p, q in _align(said[i][0], marks[i])]
        if not al:
            raise RuntimeError(f"scene {i + 1}: no word timings")
        cuts = [max(0.0, al[0][1] - .06)]
        for j in range(1, len(spans[i])):
            c = spans[i][j][0]
            aft, bef = next((a for a in al if a[0] >= c - 1), al[-1]), [a for a in al if a[0] < c - 1]
            cuts.append((bef[-1][2] + aft[1]) / 2 if bef else aft[1])
        cuts.append(min(len(x) / SR, al[-1][2] + .30))
        s["start"] = T if i else 0.0
        T += s.get("lead", .15 if i else 0)
        parts.append(np.zeros(int(s.get("lead", .15 if i else 0) * SR), np.float32))
        for j, b in enumerate(s["beats"]):
            a0, a1 = cuts[j], cuts[j + 1]
            y = x[int(a0 * SR): int(a1 * SR)].copy()
            f = min(len(y) // 2, int(.012 * SR))
            y[:f] *= np.linspace(0, 1, f)
            y[-f:] *= np.linspace(1, 0, f)
            gap = b.get("pause", 0) + (q["scene"] if j + 1 == len(s["beats"]) else q["beat"])
            b["start"], b["_w"] = round(T, 3), [(c - spans[i][j][0], T + p - a0, T + q - a0) for c, p, q in al if spans[i][j][0] - 1 <= c < spans[i][j][1]]
            parts += [y, np.zeros(int(gap * SR), np.float32)]
            T += len(y) / SR + int(gap * SR) / SR
            b["end"] = round(T, 3)
        s["end"] = round(T, 3)
        s["beats"][0]["start"] = s["start"]
    T += q["tail"]
    out["scenes"][-1]["end"] = out["scenes"][-1]["beats"][-1]["end"] = round(T, 3)
    out["total"] = round(T, 3)
    parts.append(np.zeros(int(q["tail"] * SR), np.float32))
    write_wav(work / "voice.wav", np.concatenate(parts))
    return out


def _when(b: dict, phrase: str, end: bool = False) -> float:
    text = re.sub(r"\s+", " ", b["say"]).strip().lower()
    k = text.find(_norm(phrase))
    if end:
        k += len(_norm(phrase)) - 1
        return float(next((q for c, p, q in reversed(b["_w"]) if c <= k), b["end"]))
    return float(next((p for c, p, q in b["_w"] if c >= k - 1), b["start"]))


def _caption_words(b: dict) -> list:
    """the script words of a beat with the seconds each one is spoken: [[word, start, end]] (the captions of a Short)"""
    text = re.sub(r"\s+", " ", b["say"]).strip()
    out: list = []
    for m in re.finditer(r"\S+", text):
        hit = [(p, q) for c, p, q in b["_w"] if m.start() <= c < m.end()]
        out.append([m.group(), hit[0][0] if hit else None, hit[-1][1] if hit else None])
    for i, w in enumerate(out):      # a word the voice did not report gets a time between its neighbours
        if w[1] is None:
            a = out[i - 1][2] if i else b["start"]
            k = next((j for j in range(i, len(out)) if out[j][1] is not None), len(out)) - i
            z = out[i + k][1] if i + k < len(out) else b["end"] - .05
            w[1], w[2] = a, a + max(.08, (z - a) / k)
    return [[w[0], round(w[1], 3), round(w[2], 3)] for w in out]


def timeline(g: dict, m: dict) -> dict:
    """what the engine reads: scenes with timed acts, plus sound cues and chapters"""
    acc, warm = g.get("accent", "#62b0ff"), g.get("warm", "#ffc36b")
    js = {"fps": FPS, "total": g["total"], "accentCss": acc, "warmCss": warm, "brand": "REDDY LINUX", "headline": g["headline"], "kicker": g.get("kicker"), "headlineFor": min(5.2, g["scenes"][0]["beats"][0]["end"] - .8),
          "portrait": tall(g), "data": m.get("data", {}), "assets": {k: {i: {**v, "src": "work/" + v["src"], **({"depth": "work/" + v["depth"]} if v.get("depth") else {})} for i, v in m.get(k, {}).items()} for k in ("photos", "pages")}, "scenes": [], "thumb": g["thumb"]}
    if tall(g):      # a Short opens with its headline at once
        js["headlineAt"], js["headlineFor"] = .05, min(4.6, g["scenes"][0]["beats"][0]["end"] - .2)
    cues, chapters, no = [], [], 0
    val = {k: v for t in m.get("terminals", {}).values() for k, v in t.get("vars", {}).items()}
    fill = lambda x: re.sub(r"\{\{(\w+)\}\}", lambda q: val[q.group(1)], x) if isinstance(x, str) else x  # noqa: E731
    for si, s in enumerate(g["scenes"]):
        d = dict(s.get("data", {}))
        if s.get("title"):
            no += 1
            if si:
                chapters.append((s["start"], _plain(s["title"]).replace("\n", " ")))
        acts = []
        for j, b in enumerate(s["beats"]):
            for a in b.get("do", []):
                a = {k: fill(v) for k, v in a.items()}
                lead = {"key": .15, "aha": .2, "talk": .12, "label": .1, "light": .1}.get(a["act"], 0)
                t = (_when(b, a["at"]) - lead if isinstance(a.get("at"), str) else b["start"] + float(a.get("at") or .25)) + a.get("delay", 0)
                if a["act"] == "key" and s.get("title") and si and t < s["start"] + CHAPTER_S:
                    t = s["start"] + CHAPTER_S
                h, u = a.pop("hold", None), a.get("until")
                if isinstance(u, str) and u not in ("beat", "scene"):
                    e = _when(b, u, True) + .35
                elif u == "scene" or h == "scene" or (a["act"] not in BEAT_ONLY and u != "beat"):
                    e = s["end"]
                elif isinstance(h, (int, float)):
                    e = s["beats"][min(len(s["beats"]) - 1, j + int(h))]["end"] - .1
                else:
                    e = b["end"] - .05
                a.pop("at", None)
                if a["act"] == "quiz":      # the answer lights up when it is spoken, in a later beat
                    nb = next(x for x in s["beats"][j + 1:] if _norm(a["reveal"]) in _norm(x["say"]))
                    a["revealT"] = round(_when(nb, a["reveal"]), 3)
                    e = nb["end"] - .05
                a["t"], a["until"], a["end"] = round(t, 3), round(max(e, t + 1.1), 3), s["end"]
                if a["act"] == "type" and a.get("asset"):
                    a["text"] = m["terminals"][a["asset"]]["run"]
                if a["act"] == "out":
                    L = m["terminals"][a["asset"]]["lines"] if a.get("asset") else a["lines"]
                    a["lines"] = L[a.get("from", 0): a.get("to")]
                acts.append(a)
        term = sorted((a for a in acts if a["act"] == "mark" and a.get("find")), key=lambda a: a["t"])
        for a, b2 in zip(term, term[1:]):      # in a terminal the highlight moves on, so the eye follows the voice
            a["until"] = round(b2["t"] + .15, 3)
        for k in ("key", "talk", "num", "aha"):      # a new one replaces the old one
            same = sorted((a for a in acts if a["act"] == k), key=lambda a: a["t"])
            for a, b2 in zip(same, same[1:]):
                if b2["t"] < a["until"] + .1 and a.get("pos") == b2.get("pos") and (k != "talk" or a.get("on") == b2.get("on")):
                    a["until"] = round(max(a["t"] + .9, b2["t"] - .12), 3)
        for a in acts:
            k, t = a["act"], a["t"]
            if k == "aha":
                cues.append((t + .1, "chime", .62))
            elif k == "quiz":
                cues += [(a["revealT"] - n, "tick", .5) for n in (3, 2, 1) if a["revealT"] - n > t + .9] + [(a["revealT"], "chime", .7)]
            elif k in ("type",):
                n = len(a["text"])
                cues += [(t + (i + .6) / n * a.get("dur", 1.6), "key", .30) for i in range(n)]
            elif k == "drop":
                n = len(d.get("items", [])) or 1
                e = a.get("each", min(.24, a.get("dur", 2.6) / n))
                cues += [(t + i * e + .61, "clack", .42) for i in range(n)]
            elif k == "mark":
                cues.append((t, "swipe", .55))
            elif k in ("talk", "packet", "arc", "link", "tick", "cross"):
                cues.append((t, "blip", .26 if k == "talk" else .18))
            elif k in ("show", "open", "close", "grow"):
                cues.append((t, "swipe", .5))
            elif k in ("dots", "swarm"):
                cues.append((t, "rise", .9))
            elif k == "go":
                cues.append((t, "click", .5))
            elif k == "subscribe":
                f = .55 if tall(g) else 1.0
                cues += [(t + 1.7 * f, "click", .55), (t + 3.1 * f, "ding", .5)]
        if si and s.get("enter") != "cut":
            cues.append((s["start"] - .5, "whoosh", .30))
        cr = m.get("photos", {}).get(d.get("image"), {}).get("credit") if d.get("image") else None
        js["scenes"].append({"set": s["set"], "no": no, "title": s.get("title"), "start": s["start"], "end": s["end"], "enter": s.get("enter"), "data": d, "credit": cr, "acts": acts,
                             "beats": [{"start": b["start"], "end": b["end"], "shot": b.get("shot"), **({"words": _caption_words(b)} if tall(g) else {})} for b in s["beats"]]})
    if chapters and chapters[0][0] < 10:
        chapters.pop(0)
    js["chapters"] = [(0.0, g.get("intro", "Intro"))] + chapters
    js["cues"] = sorted(cues)
    return js


# ---------------------------------------------------------------- pictures
def _stand_ins(g: dict, out: Path) -> dict:
    """grey placeholders so layouts can be tested without a network"""
    from PIL import Image, ImageDraw
    out.mkdir(parents=True, exist_ok=True)
    m: dict[str, dict] = {"photos": {}, "pages": {}, "terminals": {}, "data": {}}
    A = g.get("assets", {})
    for k in A.get("photos", {}):
        im = Image.linear_gradient("L").resize((1920, 1200)).convert("RGB")
        d = ImageDraw.Draw(im)
        for i in range(12):
            d.rectangle([i * 160, 300 + i * 40, i * 160 + 90, 1100], fill=(60 + i * 12, 90, 160 - i * 8))
        im.save(out / f"photo_{k}.jpg")
        Image.linear_gradient("L").resize((512, 320)).save(out / f"photo_{k}_depth.png")
        m["photos"][k] = {"src": f"photo_{k}.jpg", "depth": f"photo_{k}_depth.png", "credit": "Photo: stand-in for a layout test"}
    for k, a in A.get("pages", {}).items():
        ph = a.get("device") == "phone"
        size, dw = ((1170, 2280), 390) if ph else ((2560, 1504), 1280)
        im = Image.new("RGB", size, "white")
        d = ImageDraw.Draw(im)
        for i in range(40):
            d.rectangle([size[0] * .08, 60 + i * 56, size[0] * (.55 + .35 * ((i * 7) % 5) / 5), 84 + i * 56], fill=(205, 210, 220))
        im.save(out / f"page_{k}.png")
        m["pages"][k] = {"src": f"page_{k}.png", "url": a["url"], "w": dw, "marks": [[[dw * .1, 290 + i * 60, dw * .55, 24]] for i in range(len(a.get("find", [])))]}
    for k, a in A.get("terminals", {}).items():
        m["terminals"][k] = {"run": a.get("show") or a["run"], "lines": a.get("sample") or [f"line {i} of stand-in output" for i in range(12)], "vars": {n: "192.0.2.10" for n in a.get("vars", {})}}
    for k, a in A.get("data", {}).items():
        m["data"][k] = a if isinstance(a, list) else [[50, 8, 6], [40, -74, 5], [1.3, 103.8, 4], [19, 72.8, 3], [-23, -46, 2], [35, 139, 4], [-33, 151, 3], [6, 3, 2]]
    (out / "assets.json").write_text(json.dumps(m), encoding="utf-8")
    return m


def make(spec: Path, work: Path, fake: bool = False) -> dict:
    from mahanavi.video import explainer_3d_assets, explainer_3d_sound
    work.mkdir(parents=True, exist_ok=True)
    g = load(spec)
    m = _stand_ins(g, work) if fake else explainer_3d_assets.build(spec, work)
    g = voice(g, work, fake)
    js = timeline(g, m)
    lift = [(s["start"], s["end"], s.get("energy", (.8 if i == 0 else .6) if tall(g) else .75 if i in (0, len(g["scenes"]) - 1) else .30 + .30 * ((i * 5) % 4) / 3)) for i, s in enumerate(g["scenes"])]
    info = explainer_3d_sound.mix(work / "voice.wav", js["cues"], js["total"], lift, work / "sound.wav", seed=sum(map(ord, g["title"])) % 1000, bed=not fake, fade=(.3, .12) if tall(g) else (2.2, 3.5))
    (work / "timeline.json").write_text(json.dumps(js, ensure_ascii=False), encoding="utf-8")
    print(f"SECONDS {js['total']:.0f} (target {SECONDS[g['length']]}), sound {info}")
    return js


def _serve(work: Path) -> http.server.ThreadingHTTPServer:
    class Q(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path: str) -> str:
            p = path.split("?")[0].lstrip("/")
            base, rel = (work, p[5:]) if p.startswith("work/") else (WEB, p)
            f = (base / rel).resolve()
            return str(f) if f.is_relative_to(base.resolve()) else str(base / "missing")

        def log_message(self, *a: Any) -> None:
            pass
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Q)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


class Browser:
    def __init__(self, work: Path, scale: float = 1.0) -> None:
        from playwright.sync_api import sync_playwright
        self.srv, self.pw = _serve(work), sync_playwright().start()
        self.b = self.pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--disable-dev-shm-usage", "--no-proxy-server"])
        js = json.loads((work / "timeline.json").read_text(encoding="utf-8"))
        self.tall = bool(js.get("portrait"))
        self.pg = self.b.new_page(viewport={"width": H, "height": W} if self.tall else {"width": W, "height": H}, device_scale_factor=scale)
        self.err: list[str] = []
        self.pg.on("pageerror", lambda e: self.err.append(str(e)))
        self.pg.goto(f"http://127.0.0.1:{self.srv.server_address[1]}/index.html")
        self.pg.evaluate("s => window.setup(s)", js)

    def shot(self, t: float, dst: Path, quality: int = 95, **opt: Any) -> None:
        self.pg.evaluate("([t, o]) => window.frame(t, o)", [t, opt])
        if self.err:
            raise RuntimeError("page error: " + self.err[0])
        self.pg.screenshot(path=str(dst), type="jpeg", quality=quality)

    def close(self) -> None:
        self.b.close()
        self.pw.stop()
        self.srv.shutdown()


def _frames(job: tuple) -> int:
    work, out, idx, scale = job
    b = Browser(Path(work), scale)
    for i in idx:
        b.shot(i / FPS, Path(out) / f"{i:06d}.jpg")
    b.close()
    return len(idx)


COST = {"datacenter": 2.7, "cards": 1.9, "keys": 1.85, "chip": 1.8, "layers": 1.7, "compare": 1.7, "desk": 1.5, "earth": 1.0, "photo": .85}      # seconds per frame on one machine, measured


def machines(js: dict, minutes: float = 16.0) -> int:
    """how many machines finish all pictures in about this time"""
    work = float(sum((s["end"] - s["start"]) * FPS * COST.get(s["set"], 2) for s in js["scenes"]))
    return max(4, math.ceil(work / 60 / minutes))


def bounds(js: dict, k: int, n: int) -> tuple[int, int]:
    """frames of part K of N: every part takes about the same time to draw, so slow scenes are cut into shorter parts"""
    f = int(math.ceil(js["total"] * FPS))
    acc, i = [0.0], 0
    for x in range(f):
        while i + 1 < len(js["scenes"]) and x / FPS >= js["scenes"][i + 1]["start"]:
            i += 1
        acc.append(acc[-1] + COST.get(js["scenes"][i]["set"], 2))
    cut = [bisect.bisect_left(acc, acc[-1] * q / n) for q in range(n + 1)]
    cut[0], cut[-1] = 0, f
    return cut[k], cut[k + 1]


def part(work: Path, k: int, n: int, workers: int = 3, scale: float = 1.0) -> Path:
    js = json.loads((work / "timeline.json").read_text(encoding="utf-8"))
    a, z = bounds(js, k, n)
    fr = work / f"frames_{k:02d}"
    shutil.rmtree(fr, ignore_errors=True)
    fr.mkdir(parents=True)
    t0, w = time.time(), max(1, min(workers, z - a))
    cut = [list(range(a + (z - a) * i // w, a + (z - a) * (i + 1) // w)) for i in range(w)]
    with ProcessPoolExecutor(max_workers=w) as ex:
        list(ex.map(_frames, [(str(work), str(fr), c, scale) for c in cut]))
    dst = work / f"part_{k:02d}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-start_number", str(a), "-i", str(fr / "%06d.jpg"), "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-g", str(FPS * 2), "-bf", "2", str(dst)], check=True, timeout=3600)
    shutil.rmtree(fr, ignore_errors=True)
    print(f"part {k + 1} of {n}: frames {a} to {z}, {(time.time() - t0) / max(1, z - a):.2f} s per frame")
    return dst


def duration(path: Path) -> float:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([0-9.]+)", r)
    if not m:
        raise RuntimeError(f"{path} is not a finished video: {r[-200:]}")
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])


def join(work: Path, out: Path) -> Path:
    js, parts = json.loads((work / "timeline.json").read_text(encoding="utf-8")), sorted(work.glob("part_*.mp4"))
    (work / "parts.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in parts), encoding="utf-8")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "parts.txt"), "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)], check=True, timeout=1800)
    d = duration(out)
    if abs(d - js["total"]) > .5:
        raise RuntimeError(f"the joined video is {d:.1f} s, expected {js['total']:.1f} s: a part is missing")
    return out


def review(work: Path, video: Path, out: Path) -> list[str]:
    """look at the finished file the way a viewer gets it: returns what is wrong with it, and leaves a small copy, a sheet and the numbers in OUT"""
    out.mkdir(parents=True, exist_ok=True)
    js = json.loads((work / "timeline.json").read_text(encoding="utf-8"))
    narrow = 360 if js.get("portrait") else 640
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vf", f"scale={narrow}:-2,blackdetect=d=1.3:pix_th=0.05:pic_th=0.995,freezedetect=n=-62dB:d=5", "-af", "silencedetect=noise=-52dB:d=3.5,ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
                       capture_output=True, text=True, timeout=3000).stderr
    end, bad = js["total"], []
    for name, rx in (("black picture", r"black_start:([0-9.]+) black_end:([0-9.]+)"), ("silence", r"silence_start: ([0-9.]+)[\s\S]*?silence_end: ([0-9.]+)"), ("frozen picture", r"freeze_start: ([0-9.]+)[\s\S]*?freeze_end: ([0-9.]+)")):
        bad += [f"{name} from {float(x):.1f} to {float(y):.1f} s" for x, y in re.findall(rx, r) if float(x) < end - 4]
    loud = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r)
    peak = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", r)
    if not loud or not -16.5 <= float(loud[-1]) <= -12:
        bad.append(f"loudness {loud[-1:]} LUFS, expected about -14")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"scale={narrow}:-2,fps=15", "-c:v", "libx264", "-preset", "veryfast", "-crf", "31", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", str(out / "review.mp4")], check=True, timeout=3000)
    sheet = f"fps=1/{max(1.3, end / 31):.3f},scale=270:-2,tile=8x4:padding=4" if js.get("portrait") else f"fps=1/{max(4.0, end / 47):.3f},scale=480:-2,tile=6x8:padding=4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", sheet, "-frames:v", "1", "-q:v", "4", str(out / "review.jpg")], check=True, timeout=3000)
    text = f"{video.name}: {duration(video):.1f} s, {video.stat().st_size / 1e6:.0f} MB, loudness {loud[-1:]} LUFS, peak {peak[-1:]} dBFS\n" + ("PROBLEMS\n" + "\n".join(bad) if bad else "no problems found")
    (out / "review.txt").write_text(text, encoding="utf-8")
    print(text)
    return bad


def thumbnail(work: Path, dst: Path) -> Path:
    b = Browser(work, 1.0)
    size = (H, W) if b.tall else (1280, 720)
    b.pg.evaluate("() => window.thumb()")
    if b.err:
        raise RuntimeError("page error: " + b.err[0])
    b.pg.screenshot(path=str(dst.with_suffix(".png")))
    b.close()
    from PIL import Image
    Image.open(dst.with_suffix(".png")).convert("RGB").resize(size, Image.Resampling.LANCZOS).save(dst, "JPEG", quality=93)
    dst.with_suffix(".png").unlink()
    return dst


def stills(work: Path, out: Path, scale: float = .5) -> list[Path]:
    """three pictures per beat (soon after it starts, in the middle, near its end) on labelled sheets, plus the thumbnail"""
    from PIL import Image, ImageDraw, ImageFont
    out.mkdir(parents=True, exist_ok=True)
    js, b = json.loads((work / "timeline.json").read_text(encoding="utf-8")), Browser(work, scale)
    shots: list[tuple[Path, str]] = []
    for si, s in enumerate(js["scenes"], 1):
        for bi, q in enumerate(s["beats"], 1):
            d = q["end"] - q["start"]
            for k in ((.22, .55, .92) if d > 5 else (.35, .85)):
                t = q["start"] + d * k
                p = out / f"_f{len(shots):04d}.jpg"
                b.shot(t, p)
                shots.append((p, f"scene {si} {s['set']} beat {bi}   {int(t) // 60}:{t % 60:04.1f}"))
    b.close()
    (w, h, cols, rows), f = (540, 960, 4, 2) if b.tall else (960, 540, 3, 3), ImageFont.load_default(size=20)
    per = cols * rows
    sheets: list[Path] = []
    for i in range(0, len(shots), per):
        sh = Image.new("RGB", (w * cols, (h + 28) * rows), (12, 12, 16))
        for j, (p, t) in enumerate(shots[i:i + per]):
            x, y = (j % cols) * w, (j // cols) * (h + 28)
            sh.paste(Image.open(p).resize((w, h)), (x, y + 28))
            ImageDraw.Draw(sh).text((x + 8, y + 3), t, font=f, fill="white")
        sheets.append(out / f"sheet_{i // per + 1:02d}.jpg")
        sh.save(sheets[-1], quality=88)
    for p, _ in shots:
        p.unlink()
    sheets.append(thumbnail(work, out / "thumbnail.jpg"))
    return sheets


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n, args in {"check": ["spec"], "make": ["spec", "work"], "stills": ["work", "out"], "part": ["work", "k", "n"], "join": ["work", "out"], "review": ["work", "video", "out"], "thumb": ["work", "out"]}.items():
        p = sub.add_parser(n)
        for arg in args:
            p.add_argument(arg, type=int if arg in ("k", "n") else Path)
        if n == "make":
            p.add_argument("--fake", action="store_true")
        if n == "part":
            p.add_argument("--workers", type=int, default=3)
            p.add_argument("--scale", type=float, default=1.0)
        if n == "stills":
            p.add_argument("--scale", type=float, default=.5)
    a = ap.parse_args(argv)
    if a.cmd == "check":
        g = load(a.spec)
        print(f"ok: {words(g)} words, about {estimate(g):.0f} s")
    elif a.cmd == "make":
        make(a.spec, a.work, a.fake)
    elif a.cmd == "stills":
        stills(a.work, a.out, a.scale)
    elif a.cmd == "part":
        part(a.work, a.k, a.n, a.workers, a.scale)
    elif a.cmd == "join":
        join(a.work, a.out)
    elif a.cmd == "review":
        return 1 if review(a.work, a.video, a.out) else 0
    else:
        thumbnail(a.work, a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
