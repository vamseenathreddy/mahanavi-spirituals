"""Gate for the combined "నేటి ముహూర్తాలు" Short (owner 2026-12-22): one Short with Rahu Kalam, Yamagandam, Gulika, Durmuhurtham, Varjyam and the good times,
replacing the three separate Rahu Kalam / Shubha Ghadiyalu / Durmuhurtham Shorts from Wed 23 Dec 2026 (see scripts/ci/scheduler_gate.py, RETIRED_FROM).

Public every morning at a day-seeded random minute between 05:00 and 05:55 IST: the channel's Studio screens show views climbing from about 5 AM, so the Short
is already live when people wake up and before the earliest Rahu Kalam of the week (Monday, about 8 AM). The workflow is pinged every 10 minutes from 5:00 to 7:50 IST
(GitHub's own schedule and cron-job.org); the gate posts on the first ping after the day's target and never twice a day. A ping after 9:00 IST does nothing.
    STATE_FILE=data/beej_state.json POST_SLOT=muhurta_today python -m channels.muhurta_today_gate [--now 2026-12-23T05:50:00]"""
import datetime as dt
import sys

from channels.engine import gate

CHANNEL_KEY = "muhurta_today"
WINDOW = (dt.time(5, 0), 55, dt.time(9, 0))

if __name__ == "__main__":
    sys.exit(gate.run(CHANNEL_KEY, *WINDOW))
