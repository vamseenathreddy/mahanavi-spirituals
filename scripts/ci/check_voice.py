"""Writes down what each scene of a recorded narration really says, next to its script, to find fumbled words.
Reads <voice>_<take>.wav and words.json; posts nothing.

  MAHANAVI_GEMINI_API_KEY=... python3 scripts/ci/check_voice.py --story S.json --takes in --words words.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from channels.stories import live_voice  # noqa: E402


def main() -> int:
    from google import genai

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--story", type=Path, required=True)
    ap.add_argument("--takes", type=Path, required=True)
    ap.add_argument("--words", type=Path, required=True)
    args = ap.parse_args()
    client = genai.Client(api_key=os.environ["MAHANAVI_GEMINI_API_KEY"], http_options={"api_version": "v1beta"})
    scenes = json.loads(args.story.read_text(encoding="utf-8"))["scenes"]
    words = json.loads(args.words.read_text(encoding="utf-8"))
    used: dict = {}
    for sc in scenes:
        take = sc["take"]
        with wave.open(str(args.takes / f"{sc['voice'].lower()}_{take}.wav")) as w:
            rate = w.getframerate()
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        first = used.get(take, 0)
        used[take] = first + len(sc["say"].split())
        lo = (words[take][first - 1][2] + words[take][first][1]) / 2 if first else 0.0
        hi = (words[take][used[take] - 1][2] + words[take][used[take]][1]) / 2 if used[take] < len(words[take]) else len(x) / rate
        got = live_voice.heard(client, x[int(lo * rate):int(hi * rate)].tobytes())
        ok, score = live_voice.check(sc["say"], got)
        print(f"{sc['key']} [{lo:.1f}-{hi:.1f}] match {score:.2f}\n  script: {sc['say']}\n  heard : {' '.join(got.split())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
