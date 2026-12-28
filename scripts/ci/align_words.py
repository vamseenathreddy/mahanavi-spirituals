"""When each word of a narration is actually spoken (forced alignment, MMS). Writes words.json:
{take: [[word, start, end], ...]}. Reads <voice>_<take>.wav files; posts nothing.

  python3 scripts/ci/align_words.py --story channels/stories/pandava_after.json --takes in --out words.json
"""
from __future__ import annotations

import argparse
import json
import re
import wave
from pathlib import Path

import numpy as np
import torch
import torchaudio
import uroman


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--story", type=Path, required=True)
    ap.add_argument("--takes", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    scenes = json.loads(args.story.read_text(encoding="utf-8"))["scenes"]
    bundle = torchaudio.pipelines.MMS_FA
    model, tokenizer, aligner = bundle.get_model(), bundle.get_tokenizer(), bundle.get_aligner()
    roman = uroman.Uroman()
    result = {}
    for voice, take in dict.fromkeys((s["voice"], s["take"]) for s in scenes):
        with wave.open(str(args.takes / f"{voice.lower()}_{take}.wav")) as w:
            rate = w.getframerate()
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        audio = torchaudio.functional.resample(torch.from_numpy(x)[None], rate, bundle.sample_rate)
        words = [t for s in scenes if (s["voice"], s["take"]) == (voice, take) for t in s["say"].split()]
        spelled = [re.sub("[^a-z']", "", roman.romanize_string(t, lcode="tel").lower()) or "a" for t in words]
        with torch.inference_mode():
            emission, _ = model(audio)
            spans = aligner(emission[0], tokenizer(spelled))
        per_frame = audio.shape[1] / emission.shape[1] / bundle.sample_rate
        result[take] = [[t, round(s[0].start * per_frame, 3), round(s[-1].end * per_frame, 3)]
                        for t, s in zip(words, spans, strict=True)]
        low = [t for t, s in zip(words, spans, strict=True) if sum(p.score for p in s) / len(s) < 0.3]
        print(f"take {take}: {len(words)} words, weak matches: {low}")
    args.out.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
