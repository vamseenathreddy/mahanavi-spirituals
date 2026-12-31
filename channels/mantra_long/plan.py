"""The order of one long video: every spoken clip once, and the sequence they are shown and heard in."""
import json
from pathlib import Path

SPECS = Path(__file__).resolve().parent / "specs"
STORY = "a warm, clear female Hindi storyteller: lively, full of wonder, natural pace, never flat or slow"
CHANT = "a devotee reciting Sanskrit verse with devotion: calm, measured, clear every syllable, a gentle melodic rise and fall"


def load(slug):
    return json.loads((SPECS / f"{slug}.json").read_text(encoding="utf-8"))


def clips(spec):
    """{key: (style, text)}: what has to be voiced, each once"""
    out = {}
    for i, t in enumerate(spec["hook"]):
        out[f"hook{i}"] = (STORY, t)
    for i, t in enumerate(spec["intro"]):
        out[f"intro{i}"] = (STORY, t)
    for i, verse in enumerate(spec["verses"]):
        out[f"v{i:02d}"] = (CHANT, "\n".join(verse["text"]))
        out[f"m{i:02d}"] = (STORY, verse["meaning"])
    for key in ("second", "third", "ask"):
        out[key] = (STORY, spec[key])
    return out


def sequence(spec, seconds):
    """[(clip key, kind, verse index or None, silence after)]; the verses are recited a third time only if still under 9 minutes"""
    n = len(spec["verses"])
    seq = [(f"hook{i}", "hook", i, 0.5) for i in range(len(spec["hook"]))]
    seq += [(f"intro{i}", "intro", i, 0.7) for i in range(len(spec["intro"]))]
    for i in range(n):
        seq += [(f"v{i:02d}", "verse", i, 0.9), (f"m{i:02d}", "meaning", i, 1.1)]
    def length(part):
        return sum(seconds[k] + gap for k, _, _, gap in part)

    again = [("second", "bridge", 0, 0.8)] + [(f"v{i:02d}", "path2", i, 1.3) for i in range(n)]
    if length(seq + again) + seconds["ask"] <= 14.5 * 60:  # longer than 15 minutes may be refused at upload
        seq += again
    if length(seq) + seconds["ask"] < 9 * 60:
        seq += [("third", "bridge", 1, 0.8)] + [(f"v{i:02d}", "path3", i, 2.0) for i in range(n)]
    return seq + [("ask", "ask", 0, 4.0)]
