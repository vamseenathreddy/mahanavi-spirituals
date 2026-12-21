"""Gate for the Jesus Worship Waves THIRD Bible Quote Short of the day: day-seeded target minute inside
17:00-18:50 IST (a late backup run may still post until 19:00 IST). It shares the quote state file with
the other two Quotes and uses POST_SLOT=eve so it has its own daily marker. Run via:

  POST_SLOT=eve python -m channels.jesus.scripts.ci.gate_eve
"""
import datetime as dt
import sys

from channels.engine import gate

WINDOW_START = dt.time(17, 0)
WINDOW_MINUTES = 110
LATEST = dt.time(19, 0)

# 2026-12-21: Jesus Worship Waves was flagged REACH COLLAPSE two weeks running (median 14 views on 24
# settled posts, many Telugu verse Shorts at 1 to 3). This third daily Quote is the first slot to go (4 Shorts a
# day to 3). Set EVE_ENABLED = True to bring it back. A forced run (FORCE_POST or --force) still posts.
EVE_ENABLED = False


def paused(force: bool) -> bool:
    return not EVE_ENABLED and not force


if __name__ == "__main__":
    import os
    if paused("--force" in sys.argv or os.environ.get("FORCE_POST") == "true"):
        print("DECISION: skip, the evening Quote slot is paused (Jesus reach collapse, 2026-12-21)")
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as f:
                f.write("post=false\ndate=\n")
        sys.exit(0)
    sys.exit(gate.run("jesus_eve", WINDOW_START, WINDOW_MINUTES, LATEST))
