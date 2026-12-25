"""The queued 2027 rashi Shorts (owner 2026-12-25): one a day at a random minute from 08:00 to 08:22 IST, so it is
live by 08:30.

The dates are in stories/rashi_2027_queue.json. cron-job.org pings post-rashi-2027-queue.yml every 10 minutes from
08:00 to 08:50 and GitHub's own schedule is a backup. A day is marked done only after all three sites have the Short,
and post_all leaves alone whatever is already up, so a later ping retries only what failed.

    python3 -m channels.rashi_2027_queue gate [--wait] [--now 2026-12-26T08:30:00]
    python3 -m channels.rashi_2027_queue done --date 2026-12-26
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

from channels.engine import gate, state

QUEUE = Path(__file__).parent / "stories" / "rashi_2027_queue.json"
KEY = "rashi_2027_queue"
WINDOW_START, WINDOW_MINUTES, LATEST = dt.time(8, 0), 22, dt.time(12, 0)


def days() -> dict[str, str]:
    return json.loads(QUEUE.read_text(encoding="utf-8"))["days"]


def output(**values: str) -> None:
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.writelines(f"{k}={v}\n" for k, v in values.items())


def run_gate(now: dt.datetime, wait: bool, force: bool) -> int:
    queue, iso = days(), now.date().isoformat()
    rashi = queue.get(iso, "")
    if not rashi:
        print(f"DECISION: skip, nothing queued for {iso}")
        output(post="false")
        return 0
    if wait:
        return 0 if force else gate.wait(KEY, now, WINDOW_START, WINDOW_MINUTES)
    post, message, _ = gate.decide(KEY, now, state.load(), WINDOW_START, WINDOW_MINUTES, LATEST, force=force)
    print(f"{message} [{rashi}]")
    output(post="true" if post else "false", date=iso, rashi=rashi, last="true" if iso == max(queue) else "false")
    return 0


def done(date: str) -> int:
    marks = state.load()
    state.mark_posted(marks, date, days()[date], "posted", True, dt.datetime.now(gate.IST).isoformat(timespec="seconds"))
    state.save(marks)
    print(f"marked {date} done")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="what", required=True)
    g = sub.add_parser("gate")
    g.add_argument("--wait", action="store_true", help="only sleep up to today's minute; run before the state is pulled")
    g.add_argument("--now", default="", help="fixed IST time for testing")
    d = sub.add_parser("done")
    d.add_argument("--date", required=True)
    a = ap.parse_args(argv)
    if a.what == "done":
        return done(a.date)
    now = dt.datetime.fromisoformat(a.now).replace(tzinfo=gate.IST) if a.now else dt.datetime.now(gate.IST)
    return run_gate(now, a.wait, os.environ.get("FORCE_POST") == "true")


if __name__ == "__main__":
    sys.exit(main())
