"""Cuts the one narration clip of Sri Rama's family line into its scenes and times every marked word.

narration.scene_spans tries every choice of pauses, which is fine for seven scenes but never ends for twenty-one.
This is the same cost worked out step by step: each scene's share of the speaking time should match its share of
the letters, and longer pauses are preferred as scene ends.

  python3 -m channels.stories.toon.vamsha_timing --raw out/vamsha/voice_raw.wav --out out/vamsha
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from channels.stories import narration
from channels.stories.rashi_2027_film import mark_times, slowed, weight

STORY = Path(__file__).parents[1] / "rama_vamsha.json"
GAP, LEAD, TAIL = 0.45, 0.25, 3.2  # the tail holds the list of all forty names


def spans(x: np.ndarray, rate: int, says: list[str]) -> list[tuple[float, float]]:
    """(start, end) of each scene's speech"""
    total = len(x) / rate
    gaps: list[list[float]] = []
    for a, b in narration.quiet_runs(x, rate, -38, 0.24):
        if gaps and a - gaps[-1][1] < 0.15:
            gaps[-1][1] = b
        else:
            gaps.append([a, b])
    first = gaps[0][1] if gaps and gaps[0][0] < 0.05 else 0.0
    end = gaps[-1][0] if gaps and gaps[-1][1] > total - 0.05 else total
    inner = [g for g in gaps if g[0] > 1.5 and g[1] < total - 0.5]
    letters = np.array([weight(narration.words_only(s)) for s in says], float)

    def speech(a: float, b: float) -> float:
        return (b - a) - sum(max(0.0, min(b, q) - max(a, p)) for p, q in gaps)

    expected = letters / letters.sum() * speech(first, end)  # the seconds each scene should be spoken in
    n, m = len(says), len(inner)
    if m < n - 1:
        raise ValueError(f"only {m} pauses for {n} scenes")

    def cost(k: int, a: float, b: float) -> float:
        return (speech(a, b) - expected[k]) ** 2 / (0.15 * expected[k] + 0.2)

    best = [[float("inf")] * m for _ in range(n - 1)]  # best[k][i]: scene k ends at pause i
    back = [[-1] * m for _ in range(n - 1)]
    for i in range(m):
        best[0][i] = cost(0, first, inner[i][0]) - 0.15 * (inner[i][1] - inner[i][0])
    for k in range(1, n - 1):
        for i in range(k, m):
            options = [(best[k - 1][j] + cost(k, inner[j][1], inner[i][0]), j) for j in range(k - 1, i)]
            value, j = min(options)
            best[k][i], back[k][i] = value - 0.15 * (inner[i][1] - inner[i][0]), j
    i = min(range(n - 2, m), key=lambda i: best[n - 2][i] + cost(n - 1, inner[i][1], end))
    chosen = [i]
    for k in range(n - 2, 0, -1):
        chosen.append(back[k][chosen[-1]])
    chosen.reverse()
    starts = [first] + [inner[i][1] for i in chosen]
    ends = [inner[i][0] for i in chosen] + [end]
    return list(zip(starts, ends, strict=True))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raw", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--tempo", type=float, default=1.0, help="below 1 reads the whole story a little more slowly")
    ap.add_argument("--story", type=Path, default=STORY)
    ap.add_argument("--gap", type=float, default=GAP, help="seconds of quiet between scenes")
    args = ap.parse_args(argv)
    scenes = json.loads(args.story.read_text(encoding="utf-8"))["scenes"]
    says = [s["say"] for s in scenes]
    x, rate = narration.read(str(args.raw))
    if args.tempo < 1:
        x = slowed(x, rate, args.tempo)
    found = spans(x, rate, says)
    pace = [len(narration.words_only(s)) / (b - a) for s, (a, b) in zip(says, found, strict=True)]
    for scene, (a, b), p in zip(scenes, found, pace, strict=True):
        print(f"  {scene['key']:11s} {a:7.2f} - {b:7.2f}  {b - a:5.2f} s  {p:4.1f} letters/s")
    args.out.mkdir(parents=True, exist_ok=True)
    for name, count in (("", len(scenes) - 1), ("_yt", len(scenes))):
        voice, starts = narration.assemble(x, rate, found[:count], gap=args.gap, lead=LEAD, tail=TAIL)
        total = len(voice) / rate
        cues: dict = {"total": round(total, 2), "starts": [round(s, 2) for s in starts]}
        ends = [s - args.gap for s in starts[1:]] + [total - TAIL]
        for scene, a, b in zip(scenes, starts, ends, strict=False):
            piece = voice[int(a * rate): int(b * rate)]
            cues[scene["key"]] = [round(a + t, 2) for t in mark_times(piece, rate, scene["say"], scene["marks"])]
        narration.write(str(args.out / f"voice{name}.wav"), voice, rate)
        (args.out / f"cues{name}.json").write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{name or 'follow'}: {total:.2f} s")
    print(json.dumps(cues, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
