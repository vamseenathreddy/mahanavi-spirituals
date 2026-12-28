"""Each word is placed by its measured time (words.json from scripts/ci/align_words.py).

Cuts the two narration takes of the Rukmini letter story into scenes and writes one voice and cue file per ending.

  python3 -m channels.stories.toon.after_timing --takes out/after --out out/after
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from channels.stories import narration

STORY = Path(__file__).parents[1] / "rukmini_letter.json"
GAP, LEAD, TAIL = 0.45, 0.25, 1.6


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--takes", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    words = json.loads((args.takes / "words.json").read_text(encoding="utf-8"))
    pieces, times, used, audio = {}, {}, {}, {}
    rate = 0
    for sc in scenes:
        take, said = sc["take"], sc["say"].split()
        if take not in audio:
            audio[take], rate = narration.read(str(args.takes / f"{sc["voice"].lower()}_{take}.wav"))
        first = used.get(take, 0)
        part, used[take] = words[take][first:first + len(said)], first + len(said)
        assert [w for w, _, _ in part] == said, sc["key"]
        lo = max(0.0, part[0][1] - 0.08, (words[take][first - 1][2] + part[0][1]) / 2 if first else 0.0)
        after = words[take][used[take]][1] if used[take] < len(words[take]) else 1e9
        hi = min(part[-1][2] + 0.25, (part[-1][2] + after) / 2)
        piece = audio[take][int(lo * rate): int(hi * rate)]
        cut = [(a + 0.14, b - 0.14) for a, b in narration.quiet_runs(piece, rate, -50, 0.30)]  # what shorten_silence removes

        def moved(t: float, cut=cut) -> float:
            return t - sum(max(0.0, min(t, b) - a) for a, b in cut)

        pieces[sc["key"]] = piece
        times[sc["key"]] = [moved(part[next(i for i in range(len(said)) if " ".join(said[i:]).startswith(m))][1] - lo)
                            for m in sc["marks"]]
    for name, end in (("yt", "end_yt"), ("meta", "end_meta")):
        chosen = [s for s in scenes if not s["key"].startswith("end_") and s["key"] != "drop"] + [s for s in scenes if s["key"] == end]
        joined, at, clips = [np.zeros(int(LEAD * rate), np.float32)], LEAD, []
        for i, s in enumerate(chosen):
            clip = narration.shorten_silence(pieces[s["key"]], rate).copy()
            fade = int(0.015 * rate)
            clip[:fade] *= np.linspace(0, 1, fade)
            clip[-fade:] *= np.linspace(1, 0, fade)
            silence = np.zeros(int((GAP + s.get("hold", 0.0) if i < len(chosen) - 1 else TAIL) * rate), np.float32)
            clips.append((at, clip))
            joined += [clip, silence]
            at += (len(clip) + len(silence)) / rate
        voice = np.concatenate(joined)
        cues: dict = {"order": [s["key"] for s in chosen], "starts": [round(a, 2) for a, _ in clips]}
        for s, (a, clip) in zip(chosen, clips, strict=True):
            cues[s["key"]] = [round(a + t, 2) for t in times[s["key"]]]
        narration.write(str(args.out / f"voice_{name}.wav"), voice, rate)
        (args.out / f"cues_{name}.json").write_text(json.dumps(cues, ensure_ascii=False), encoding="utf-8")
        print(name, round(len(voice) / rate, 2), "s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
