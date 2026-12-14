"""Gates for the Hindi Shorts (Channel B), on the same IST windows as Channel A.
TIMING_KIND env: rahu | shubh | durm | rashi | purana.

  rahu 00:05-00:30, shubh 01:05-01:30, durm 02:05-02:30 (panchang for the new day), rashi 08:00-08:50, purana 17:00-17:50
Run via: TIMING_KIND=rahu python -m channels.mantra_sangam.scripts.ci.gate_timings
"""
import datetime as dt
import os
import sys

from channels.engine import gate

SLOTS = {  # same windows as Channel A (IST); the day's target minute falls inside the window
    "rahu": ("mantra_rahu", dt.time(0, 5), 25, dt.time(1, 0)),
    "shubh": ("mantra_shubh", dt.time(1, 5), 25, dt.time(2, 0)),
    "durm": ("mantra_durm", dt.time(2, 5), 25, dt.time(3, 0)),
    "rashi": ("mantra_rashi", dt.time(8, 0), 50, dt.time(9, 0)),
    "purana": ("mantra_purana", dt.time(17, 0), 110, dt.time(19, 0)),
}

# Daily Rashi is retired (2026-10-09): the Hindi version becomes a WEEKLY Sunday table like Channel A's.
# Until that is built the rashi slot never posts (manual FORCE_POST still works).
# 2026-11-30 weekly review: Sangam REACH COLLAPSE for the 3rd week (median 3 views on 39 settled posts, about 44 uploads a week).
# Hindi Durmuhurat has been among the weakest posts in every weekly report (0 to 9 views), so it stops. The Purana story drops to
# every other day. To restore, remove "durm" from DISABLED and "purana" from ALTERNATE_DAYS.
# 2026-12-14 weekly review: REACH COLLAPSE again (median 10 views on 32 settled posts). Shubh Muhurat, which overlaps the Rahu Kaal
# card and was 3 of the weak timing posts in recent reports, drops to every other day. To restore, remove "shubh" from ALTERNATE_DAYS.
DISABLED = {"rashi", "durm"}
ALTERNATE_DAYS = {"purana", "shubh"}  # posts when the date ordinal is even

START_DATE = dt.date(2026, 10, 10)  # first day of regular posting (Saturday, from 12:05 AM IST)


def is_off(kind: str, today: dt.date) -> bool:
    return today < START_DATE or kind in DISABLED or (kind in ALTERNATE_DAYS and today.toordinal() % 2 == 1)

if __name__ == "__main__":
    key, start, minutes, latest = SLOTS[os.environ["TIMING_KIND"]]
    today = dt.datetime.now(gate.IST).date()
    if is_off(os.environ["TIMING_KIND"], today) and os.environ.get("FORCE_POST") != "true":
        print(f"DECISION: skip (before {START_DATE}, slot retired, or its off day)")
        out = os.environ.get("GITHUB_OUTPUT")
        if out:
            with open(out, "a") as f:
                f.write(f"post=false\ndate={today.isoformat()}\n")
        sys.exit(0)
    sys.exit(gate.run(key, start, minutes, latest))
