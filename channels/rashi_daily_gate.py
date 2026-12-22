"""Gate for the daily "నేటి రాశి ఫలాలు" Short (owner 2026-12-22): every day at a random minute between 04:00 and 05:00 IST, like the muhurta Shorts.

The workflow is pinged every 10 minutes from 3:30 to 5:20 IST; the gate posts on the first ping after the day's random target and never twice a day.
    STATE_FILE=data/beej_state.json POST_SLOT=rashi_daily python -m channels.rashi_daily_gate [--now 2026-12-23T04:20:00]"""
import datetime as dt
import sys

from channels.engine import gate

WINDOW = (dt.time(4, 0), 55, dt.time(5, 15))

if __name__ == "__main__":
    sys.exit(gate.run("rashi_daily", *WINDOW))
