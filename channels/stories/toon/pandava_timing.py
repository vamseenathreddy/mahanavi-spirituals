"""Cuts the two narration takes of the line after the Pandavas into scenes and writes one voice and cue file per ending.

  python3 -m channels.stories.toon.after_timing --takes out/after --out out/after
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from channels.stories import narration
from channels.stories.rashi_2027_film import mark_times
from channels.stories.toon.vamsha_timing import spans

STORY = Path(__file__).parents[1] / "pandava_after.json"
GAP, LEAD, TAIL = 0.45, 0.25, 1.6


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--takes", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    pieces, rate = {}, 0
    for take in ("1", "2"):
        part = [s for s in scenes if s["take"] == take]
        x, rate = narration.read(str(args.takes / f"charon_{take}.wav"))
        for s, (a, b) in zip(part, spans(x, rate, [s["say"] for s in part]), strict=True):
            piece = x[max(0, int((a - 0.06) * rate)): int((b + 0.12) * rate)]
            pieces[s["key"]] = piece
            print(f"  {s['key']:10s} {b - a:6.2f} s  {len(narration.words_only(s['say'])) / (b - a):4.1f} letters/s")
    for name, end in (("yt", "end_yt"), ("meta", "end_meta")):
        chosen = [s for s in scenes if not s["key"].startswith("end_")] + [s for s in scenes if s["key"] == end]
        joined, at, clips = [np.zeros(int(LEAD * rate), np.float32)], LEAD, []
        for i, s in enumerate(chosen):
            clip = narration.shorten_silence(pieces[s["key"]], rate).copy()
            fade = int(0.015 * rate)
            clip[:fade] *= np.linspace(0, 1, fade)
            clip[-fade:] *= np.linspace(1, 0, fade)
            silence = np.zeros(int((GAP if i < len(chosen) - 1 else TAIL) * rate), np.float32)
            clips.append((at, clip))
            joined += [clip, silence]
            at += (len(clip) + len(silence)) / rate
        voice = np.concatenate(joined)
        cues: dict = {"order": [s["key"] for s in chosen], "starts": [round(a, 2) for a, _ in clips]}
        for s, (a, clip) in zip(chosen, clips, strict=True):
            cues[s["key"]] = [round(a + t, 2) for t in mark_times(clip, rate, s["say"], s["marks"])]
        narration.write(str(args.out / f"voice_{name}.wav"), voice, rate)
        (args.out / f"cues_{name}.json").write_text(json.dumps(cues, ensure_ascii=False), encoding="utf-8")
        print(name, round(len(voice) / rate, 2), "s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
