"""Makes one day's voiced animation: script, voice, picture, thumbnail and the words to post it with. Posts nothing.

    python3 -m channels.stories.daily.build --kind rasi --date 2026-12-27 --dir out/daily

Leaves youtube.mp4, meta.mp4, thumb.jpg, spec.json and, when Facebook needs a shorter cut, facebook.mp4 in --dir.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from channels.stories import daily_spec, live_voice, narration
from channels.stories.daily import stories
from mahanavi.content import muhurta_today as muhurta_facts

# Tried in this order: the two main speech models, then the Live models (free without a daily limit, checked against
# the script; owner, 26 Dec 2026), and last the older speech model, which takes no speaking style.
SPEECH = ("gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts")
OLDER = ("gemini-3.1-flash-tts-preview",)
MODELS = (*SPEECH, *OLDER, *live_voice.MODELS)
# A muhurta video is all clock times, which cannot be reliably checked in a Live reading, so it never uses one.
NO_LIVE = {"muhurta"}
FACEBOOK_LIMIT = 89.8
FILM = {"rasi": "rasi", "muhurta": "pond", "gita": "kuru", "maata": "maata"}


def panchang(day: dt.date) -> dict:
    from mahanavi.config import get_settings
    from mahanavi.scripts.post_muhurta_today_short import load_panchang

    if load_panchang(get_settings(), day) != "prokerala":
        raise SystemExit("::error::Prokerala gave no timings, so no muhurta video was made (timings must be Prokerala's)")
    return muhurta_facts.facts(day)


def script(kind: str, day: dt.date) -> tuple[dict, object]:
    if kind == "rasi":
        return stories.rasi(day), None
    if kind == "muhurta":
        return stories.muhurta(day, panchang(day)), None
    return getattr(stories, kind)(day)


def split(x: np.ndarray, rate: int, scenes: list[dict]) -> list[tuple[float, float]]:
    """where each scene is in one clip; refuses a split that gives a scene far too little or too much time"""
    says = [s["say"] for s in scenes]
    spans = narration.scene_spans(x, rate, says)
    if len(scenes) > 1:
        words = np.array([len(narration.words_only(s)) for s in says], float)
        time = np.array([b - a for a, b in spans])
        ratio = (time / time.sum()) / (words / words.sum())
        for scene, r in zip(scenes, ratio, strict=True):
            if scene["key"] != "sloka" and not 0.45 <= r <= 2.0:
                raise ValueError(f"scene {scene['key']} got {r:.2f} times its share of the clip")
    return spans


def record(story: dict, out: Path, key: str) -> dict[str, tuple[np.ndarray, int, list]]:
    """one request per take; the second model is used when the first is out of requests or reads badly"""
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts" / "ci"))
    from voice_sample import joined, speak

    takes, used_up = {}, set()
    # to try one kind of backup on purpose
    models = {"live": live_voice.MODELS, "older": OLDER}.get(os.environ.get("MAHANAVI_VOICE", "").strip(), MODELS)
    if story["title"] in NO_LIVE:
        models = tuple(m for m in models if m not in live_voice.MODELS)
    asked = 0
    for take in dict.fromkeys(s["take"] for s in story["scenes"]):
        scenes = [s for s in story["scenes"] if s["take"] == take]
        problems = []
        for model in models:
            if model in used_up:
                continue
            path = out / f"{take}.wav"
            try:
                if model in live_voice.MODELS:
                    takes[take] = live_voice.take(key, scenes, model)
                else:
                    if asked > 1:
                        time.sleep(21)  # the free tier takes only a few requests a minute
                    asked += 1
                    older = model in OLDER
                    parts = [(say, "") for say, _ in joined(scenes, False)] if older else joined(scenes)
                    path.write_bytes(speak(key, parts, scenes[0]["voice"], model, wait=25))
                    x, rate = narration.read(str(path))
                    takes[take] = (x, rate, split(x, rate, scenes))
                print(f"voice for {take}: {model}")
                break
            except Exception as exc:  # noqa: BLE001
                if "HTTP 429" in str(exc):
                    used_up.add(model)  # no more requests today: not asked again for the other takes
                problems.append(f"{model}: {str(exc)[:200]}")
                print(f"::warning::{problems[-1]}")
        else:
            raise SystemExit(f"::error::no usable voice for {take}: {' | '.join(problems)}")
    return takes


def put_together(story: dict, takes: dict, gap: float, tail: float) -> tuple[np.ndarray, int, dict]:
    clips, starts, at = [], [], 0.0
    for i, (x, rate, spans) in enumerate(takes.values()):
        last = i == len(takes) - 1
        clip, begins = narration.assemble(x, rate, spans, gap=gap, lead=0.25 if i == 0 else 0.0, tail=tail if last else 0.55)
        clips.append(clip)
        starts += [at + b for b in begins]
        at += len(clip) / rate
    voice = np.concatenate(clips)
    ends = [*starts[1:], len(voice) / rate - tail]
    cues: dict = {"starts": starts}
    for scene, a, b in zip(story["scenes"], starts, ends, strict=True):
        times = [a]
        sizes = [len(p["big"]) for p in scene["show"]]
        pauses = [(p + q) / 2 for p, q in narration.quiet_runs(voice[int(a * rate): int(b * rate)], rate, -38, 0.15)]
        for n in range(1, len(scene["show"])):  # a second card comes at the pause nearest its share of the scene
            want = (b - a) * sum(sizes[:n]) / sum(sizes)
            at_ = a + min(pauses, key=lambda p: abs(p - want), default=want)
            if abs(at_ - a - want) > 0.8 or at_ <= times[-1] + 0.4:  # no pause near: go by the share of the words
                at_ = max(a + want, times[-1] + 0.4)
            times.append(at_)
        cues[scene["key"]] = times
    return voice, rate, cues


def render(kind: str, story: dict, day: dt.date, out: Path) -> Path:
    (out / "story.json").write_text(json.dumps(story, ensure_ascii=False, indent=1), encoding="utf-8")
    video = out / "youtube.mp4"
    common = ["--story", str(out / "story.json"), "--wav", str(out / "voice.wav"), "--cues", str(out / "cues.json"), "--out", str(video)]
    if kind == "jesus":
        cmd = [sys.executable, "-m", "channels.stories.toon.jesus_film", *common]
    else:
        cmd = [sys.executable, "-m", "channels.stories.toon.scenic_film", "--kind", FILM[kind], "--take", "main",
               "--date", day.isoformat(), *common]
    subprocess.run(cmd, check=True)
    return video


def words(kind: str, day: dt.date, story: dict, about) -> dict:
    if kind == "rasi":
        return daily_spec.rasi(day)
    if kind == "muhurta":
        return daily_spec.muhurta(day, story)
    if kind == "gita":
        return daily_spec.gita(about["chapter"], about["verse"], f"{about['first']} ।\n{about['second']} ॥",
                               about["meaning"], about["lesson"], about["hook"])
    if kind == "maata":
        return daily_spec.maata(about)
    verse = about["verse"]
    needle = f"కన్నీటి ప్రార్థన | {verse['ref_te']}"
    return {
        "title": f"ఈ మాట ఈ రోజు మీ కోసమే 🙏 {needle}"[:100], "needle": needle,
        "description": [f"\"{verse['text_te']}\" - {verse['ref_te']}", "", "నాతో కలిసి ప్రార్థన చేయండి 🙏", "",
                        f"A heartfelt Telugu Christian prayer from {verse['ref_en']}.", "",
                        "ప్రతిరోజూ ప్రార్థన కోసం ఛానెల్‌ను సబ్స్క్రైబ్ చేసి, బెల్ గుర్తు నొక్కి All ఎంచుకోండి 🔔"],
        "instagram_description": [f"\"{verse['text_te']}\" - {verse['ref_te']}", "", "నాతో కలిసి ప్రార్థన చేయండి 🙏", "",
                                  f"A heartfelt Telugu Christian prayer from {verse['ref_en']}."],
        "meta_tags": ["#TeluguChristianPrayer", "#యేసయ్య", "#ప్రార్థన", "#JesusWorshipWaves"],
        "ai_voice": True,
        "hashtags": ["#Shorts", "#TeluguChristianPrayer", "#యేసయ్య", "#ప్రార్థన", "#తెలుగుబైబిల్", "#Jesus", "#JesusWorshipWaves"],
        "tags": ["telugu christian prayer", "jesus prayer telugu", "కన్నీటి ప్రార్థన", "యేసు ప్రార్థన", "telugu bible verse",
                 verse["ref_en"].lower(), "telugu christian shorts", "yesayya prarthana"],
    }


def seconds(path: Path) -> float:
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                                check=True, capture_output=True, text=True).stdout)


def follow_end(story: dict, cues: dict) -> float:
    """when the first subscribe card of the prayer comes up, less a breath"""
    for scene in story["scenes"]:
        for n, card in enumerate(scene["show"]):
            if card.get("cta"):
                return cues[scene["key"]][n] - 0.2
    raise SystemExit("::error::no subscribe card found, so the Facebook and Instagram cut was not made")


def cut(video: Path, to: Path, end: float) -> None:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-t", f"{end:.2f}", "-c:v", "libx264", "-crf", "20",
                    "-preset", "veryfast", "-af", f"afade=t=out:st={end - 0.6:.2f}:d=0.6", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", str(to)], check=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kind", required=True, choices=("rasi", "muhurta", "gita", "maata", "jesus"))
    ap.add_argument("--date", required=True)
    ap.add_argument("--dir", required=True, type=Path)
    a = ap.parse_args(argv)
    day = dt.date.fromisoformat(a.date)
    key = os.environ.get("MAHANAVI_GEMINI_API_KEY", "").strip()
    if not key:
        raise SystemExit("::error::MAHANAVI_GEMINI_API_KEY is not set")
    a.dir.mkdir(parents=True, exist_ok=True)

    story, about = script(a.kind, day)
    takes = record(story, a.dir, key)
    voice, rate, cues = put_together(story, takes, gap=0.4, tail=1.6)
    if a.kind != "jesus" and len(voice) / rate > FACEBOOK_LIMIT:  # tighter gaps, never a faster voice
        voice, rate, cues = put_together(story, takes, gap=0.2, tail=0.9)
    narration.write(str(a.dir / "voice.wav"), voice, rate)
    (a.dir / "cues.json").write_text(json.dumps(cues), encoding="utf-8")
    video = render(a.kind, story, day, a.dir)

    if a.kind == "jesus":  # Facebook and Instagram are follow-only: they end at Amen, before the subscribe ask
        end = min(follow_end(story, cues), FACEBOOK_LIMIT)
        cut(video, a.dir / "meta.mp4", end)
    else:
        shutil.copy(video, a.dir / "meta.mp4")
        if seconds(video) > FACEBOOK_LIMIT:  # Facebook Reels stop at 90 s: leave out the closing line there
            cut(video, a.dir / "facebook.mp4", min(FACEBOOK_LIMIT, cues["starts"][-1] - 0.2))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", str(video), "-frames:v", "1", "-q:v", "3",
                    str(a.dir / "thumb.jpg")], check=True)
    spec = words(a.kind, day, story, about)
    (a.dir / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{a.kind} {day}: {seconds(video):.1f} s, {spec['title']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
