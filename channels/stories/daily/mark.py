"""Marks today's animation as posted (or tried), so no later ping posts it a second time.

    python3 -m channels.stories.daily.mark --kind rasi --date 2026-12-27 --result success
"""
from __future__ import annotations

import argparse
import datetime as dt
import os

from channels.engine import gate, state


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kind", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--result", required=True)
    a = ap.parse_args()
    os.environ["POST_SLOT"] = f"anim_{a.kind}"
    data = state.load()
    state.mark_posted(data, a.date, a.kind, a.result, True, dt.datetime.now(gate.IST).isoformat(timespec="seconds"))
    state.save(data)


if __name__ == "__main__":
    main()
