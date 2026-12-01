"""Stdlib-only plan + gate for the life-truth Shorts (content/life_truths.py): Telugu on Mahanavi Spirituals, Hindi on Devotional Trance Beats.

TEST PHASE (owner approved the idea 2026-12-02): Mon, Wed and Fri only, for 2 weeks, then compare views and subscribers with the usual posts.
APPROVED_TRUTHS is 0, so NOTHING posts until the owner has proofread the lines and says how many are approved.

    python -m channels.truth_plan --lang te|hi [--now 2026-12-04T20:00:00]    # writes post=true/false
"""
import argparse
import datetime as dt
import hashlib
import importlib.util as _ilu
import os
import sys
from pathlib import Path as _Path
from zoneinfo import ZoneInfo

from channels.engine import gate as gate_mod
from channels.engine import state as state_mod

_spec = _ilu.spec_from_file_location("life_truths_gate", _Path(__file__).resolve().parents[1] / "src" / "mahanavi" / "content" / "life_truths.py")
lt = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(lt)

IST = ZoneInfo("Asia/Kolkata")
SERIES_START = dt.date(2026, 12, 4)        # Friday
POST_WEEKDAYS = (0, 2, 4)                  # Mon, Wed, Fri
APPROVED_TRUTHS = 0                        # raise ONLY when the owner has proofread that many lines (index 0 .. N-1)
WINDOWS = {"te": (dt.time(20, 0), 50, dt.time(20, 55)), "hi": (dt.time(20, 30), 50, dt.time(21, 25))}
SLOTS = {"te": "truth", "hi": "truth_hi"}


def plan_for(lang: str, d: dt.date) -> int | None:
    if d < SERIES_START or d.weekday() not in POST_WEEKDAYS:
        return None
    n = sum(1 for k in range((d - SERIES_START).days) if (SERIES_START + dt.timedelta(days=k)).weekday() in POST_WEEKDAYS)
    return n if n < lt.count(lang) and n < APPROVED_TRUTHS else None


def jitter_seconds(lang: str, d: dt.date) -> int:
    return int(hashlib.sha256(f"truth-{lang}-sec-{d.isoformat()}".encode()).hexdigest(), 16) % 60


def gate(lang: str, now: dt.datetime) -> int:
    d = now.astimezone(IST).date()
    ws, wm, latest = WINDOWS[lang]
    if plan_for(lang, d) is None:
        post, msg, iso = False, f"DECISION: skip, no life-truth Short on {d} (approved lines: {APPROVED_TRUTHS})", d.isoformat()
    else:
        post, msg, iso = gate_mod.decide(f"truth_{lang}", now, state_mod.load(), ws, wm, latest, force=os.environ.get("FORCE_POST") == "true")
    print(msg)
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"post={'true' if post else 'false'}\ndate={iso}\n")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["te", "hi"], required=True)
    ap.add_argument("--now", default="")
    a = ap.parse_args()
    sys.exit(gate(a.lang, dt.datetime.fromisoformat(a.now).replace(tzinfo=IST) if a.now else dt.datetime.now(IST)))
