"""Voices every clip of one long video with Gemini Live, checks the words by speech to text, saves voice/<key>.flac.
    python -m channels.mantra_long.voice SLUG OUT_DIR
"""
import asyncio
import os
import re
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf

from channels.mantra_long import plan
from channels.stories import live_voice as lv
from channels.stories import narration

VOICE = "Aoede"


def longest(text):
    """more seconds than this means the reader repeated a part or sat silent"""
    return 6 + 0.22 * len(text)


def pauses(x):
    """silences longer than 0.7 s cut down to it"""
    hop = int(0.02 * lv.RATE)
    keep, run = np.ones(len(x), bool), 0
    for i in range(0, len(x), hop):
        run = run + 1 if np.sqrt(np.mean(x[i:i + hop] ** 2)) < 0.01 else 0
        if run > 35:
            keep[i:i + hop] = False
    return x[keep]


def one(client, style, text):
    """the first reading that passes; a verse may be a little looser (Sanskrit is often written back differently)"""
    chant = style == plan.CHANT
    best, best_score = None, 0.0
    for model in lv.MODELS:
        for _ in range(2):
            try:
                pcm = asyncio.run(asyncio.wait_for(lv._say(client, model, VOICE, style, narration.words_only(text)), 150))  # noqa: SLF001
                heard = lv.heard(client, pcm, hindi=True)
                ok, score = lv.check(text, heard)
                x = pauses(lv.trim(np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0))
                if len(x) / lv.RATE > longest(text):
                    print(f"check: {model} too long {len(x) / lv.RATE:.0f}s | {text}")
                    continue
                if ok or score > best_score:
                    best, best_score = x, score
                if ok:
                    return best, score
                print(f"check: {model} {score:.2f} | {text} | heard: {' '.join(heard.split())}")
            except Exception as exc:  # noqa: BLE001  public log: the kind of failure only
                print(f"check: {model} {type(exc).__name__}")
                time.sleep(8)
        if best_score >= (0.80 if chant else 0.88):
            return best, best_score
    raise RuntimeError(f"no good reading ({best_score:.2f})")


def main(slug, out):
    from google import genai

    client = genai.Client(api_key=os.environ["MAHANAVI_GEMINI_API_KEY"], http_options={"api_version": "v1beta"})
    out = Path(out) / "voice"
    out.mkdir(parents=True, exist_ok=True)
    failed = []
    for key, (style, text) in plan.clips(plan.load(slug)).items():
        path = out / f"{key}.flac"
        tag = out / f"{key}.txt"
        if path.exists() and tag.exists() and tag.read_text(encoding="utf-8") == text and sf.info(path).duration <= longest(text):
            continue
        try:
            x, score = one(client, style, text)
        except RuntimeError as exc:
            failed.append(key)
            print(f"FAILED {key}: {exc}")
            continue
        sf.write(path, x, lv.RATE)
        tag.write_text(text, encoding="utf-8")
        print(f"ok {key} {len(x) / lv.RATE:.1f}s {score:.2f}")
    if failed:
        sys.exit(f"{len(failed)} clips failed: {failed}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
