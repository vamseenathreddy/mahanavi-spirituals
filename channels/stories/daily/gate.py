"""Which daily animation is due now. Every ping picks the first one past its random minute and not yet posted today.
The windows start about ten minutes before the owner's posting times, which is how long the voice and video take.

    python3 -m channels.stories.daily.gate [--kind rasi] [--now 2026-12-27T04:30:00]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

from channels.engine import gate, state

FIRST_DAY = dt.date(2026, 12, 27)
STARTS = {"jesus_night": dt.date(2026, 12, 28)}  # 27 Dec's was run by hand
# owner 28 Dec: the morning prayer gives way to a Bible story. Owner 29 Dec: from 30 Dec rasi and muhurta are
# plain text cards again (channels/text_posts.py, post-rashi-daily.yml and post-muhurta-today.yml).
ENDS = {"jesus": dt.date(2026, 12, 28), "rasi": dt.date(2026, 12, 29), "muhurta": dt.date(2026, 12, 29)}
QUEUE = Path(__file__).resolve().parents[2] / "jesus" / "stories" / "queue.json"  # date -> a finished story's name
TRIES = 3  # a failing build stops after this, so it cannot use up the day's voice requests
WINDOWS = {  # kind: (window start, minutes, latest) in IST
    "rasi": (dt.time(3, 48), 50, dt.time(9, 0)),
    "muhurta": (dt.time(4, 50), 48, dt.time(9, 0)),
    "jesus": (dt.time(5, 55), 50, dt.time(10, 0)),  # posts 6 to 7 (owner, 27 Dec 2026)
    "jesus_night": (dt.time(17, 55), 50, dt.time(22, 0)),  # posts 6 to 7 in the evening
    "jesus_story": (dt.time(8, 0), 50, dt.time(11, 0)),  # posts 8 to 9 (owner, 28 Dec 2026)
    "gita": (dt.time(14, 48), 6, dt.time(18, 0)),
    "maata": (dt.time(19, 48), 6, dt.time(23, 0)),
}


def story(day: dt.date) -> str:
    return json.loads(QUEUE.read_text(encoding="utf-8")).get(day.isoformat(), "") if QUEUE.exists() else ""


def due(now: dt.datetime, data: dict, only: str = "") -> str:
    for kind, (start, minutes, latest) in WINDOWS.items():
        if only and kind != only:
            continue
        os.environ["POST_SLOT"] = f"anim_{kind}"
        if kind == "jesus_story" and not story(now.date()):
            continue  # no new story ready for this day: post nothing rather than repeat one
        if not only and now.date() > ENDS.get(kind, dt.date.max):
            continue
        if not only and (now.date() < STARTS.get(kind, FIRST_DAY) or data.get("attempts", {}).get(state.slot_key(now.date().isoformat()), 0) >= TRIES):
            continue
        post, message, _ = gate.decide(f"anim_{kind}", now, data, start, minutes, latest, force=bool(only))
        print(f"{kind}: {message}")
        if post:
            return kind
    return ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kind", default="", choices=("", *WINDOWS))
    ap.add_argument("--now")
    a = ap.parse_args()
    now = dt.datetime.fromisoformat(a.now).replace(tzinfo=gate.IST) if a.now else dt.datetime.now(gate.IST)
    data = state.load()
    kind = due(now, data, a.kind)
    if kind:  # counted before the work starts, so a run that dies still counts
        os.environ["POST_SLOT"] = f"anim_{kind}"
        key = state.slot_key(now.date().isoformat())
        data.setdefault("attempts", {})[key] = data.get("attempts", {}).get(key, 0) + 1
        if not a.now:
            state.save(data)
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"kind={kind}\ndate={now.date().isoformat()}\nstory={story(now.date())}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
