"""Gate for the Jesus Worship Waves Bible Quiz Short: day-seeded target minute inside
09:00-09:40 IST (a late backup run may still post until 11:00 IST). Run via:

  python -m channels.jesus.scripts.ci.gate_quiz
"""
import datetime as dt
import sys

from channels.engine import gate

WINDOW_START = dt.time(9, 0)
WINDOW_MINUTES = 40
LATEST = dt.time(11, 0)

# 2026-12-28: Jesus Worship Waves was flagged REACH COLLAPSE again (median 14 views, views down 71%), as the
# 21 Dec review said would trigger a cut from 3 Shorts a day to 2. The Quiz is the first slot to go; the two
# Telugu Bible Quotes stay. Set QUIZ_ENABLED = True to bring it back. A forced run (FORCE_POST or --force) still posts.
QUIZ_ENABLED = False


def paused(force: bool) -> bool:
    return not QUIZ_ENABLED and not force


if __name__ == "__main__":
    import os
    if paused("--force" in sys.argv or os.environ.get("FORCE_POST") == "true"):
        print("DECISION: skip, the Quiz slot is paused (Jesus reach collapse, 2026-12-28)")
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a") as f:
                f.write("post=false\ndate=\n")
        sys.exit(0)
    sys.exit(gate.run("jesus_quiz", WINDOW_START, WINDOW_MINUTES, LATEST))
