"""Gate for the Mahanavi calendar Shorts (three kinds, one workflow each). Posts only when there is something to post:

  tips      : every day 20:30-21:10 IST, one pooja rule (content/calendar_days.TIPS)
  today     : daily 05:00-06:00 IST, only when today has a festival / vrata (same content as tomorrow, "today" wording)
  tomorrow  : daily 19:30-20:10 IST, only when tomorrow has a festival / vrata
  festivals : the 20th of the month (monthly festival list for NEXT month), 19:00-19:40 IST
  vratas    : the 20th too (owner 2026-12-17), Ekadashi / Pradosham / Sankashti list for NEXT month, 18:00-18:40 IST (an hour before the festival card so the two never queue)

  CAL_KIND=tomorrow|festivals|vratas POST_SLOT=cal_<kind> STATE_FILE=data/beej_state.json python -m channels.calendar.gate
"""
import calendar
import datetime as dt
import os
import sys

from channels.engine import gate
from mahanavi.content import calendar_days

IST = gate.IST
WINDOWS = {"tips": (dt.time(20, 30), 90, dt.time(22, 30)),
           "tomorrow": (dt.time(19, 30), 110, dt.time(22, 0)),
           "today": (dt.time(5, 0), 55, dt.time(6, 15)),
           "festivals": (dt.time(19, 0), 110, dt.time(22, 0)),
           "vratas": (dt.time(18, 0), 110, dt.time(22, 0))}


TIPS_MORNING = (dt.time(9, 0), 50, dt.time(9, 55))
RAMAYANA_STATE = "data/mahanavi_ramayana_state.json"


def ramayana_done_before(today: dt.date, path: str = RAMAYANA_STATE) -> bool:
    """True once every Ramayana story is posted and the last one went out on an earlier day."""
    from channels.engine import state as state_mod
    from mahanavi.content import ramayana_daily as rd
    st = state_mod.load(path)
    if any(s.slug not in st["used_ids"] for s in rd.STORIES):
        return False
    days = [dt.date.fromisoformat(k.split("#")[0]) for k in st["posted"]]
    return bool(days) and max(days) < today


def next_month(d: dt.date) -> tuple[int, int]:
    return (d.year + (d.month == 12), d.month % 12 + 1)


def eligible(kind: str, today: dt.date, channel: str = "mahanavi") -> bool:
    if kind == "tips":
        return channel == "mahanavi"
    if kind == "today":   # same-day morning post (5-6 AM IST) when today is a festival / vrata
        if channel != "mahanavi":
            from mahanavi.content import calendar_days_hi
            return bool(calendar_days_hi.observances(today))
        return bool(calendar_days.observances(today))
    if kind == "tomorrow":
        if channel != "mahanavi":
            from mahanavi.content import calendar_days_hi
            return calendar_days_hi.next_special(today) is not None
        return calendar_days.next_special(today) is not None
    last = calendar.monthrange(today.year, today.month)[1]
    return today.day == min(20, last)   # owner 2026-12-17: both monthly lists on the 20th


def main() -> int:
    kind = os.environ["CAL_KIND"]
    channel = os.environ.get("CAL_CHANNEL", "mahanavi")
    today = dt.datetime.now(IST).date()
    if os.environ.get("FORCE_POST") != "true" and not eligible(kind, today, channel):
        print(f"DECISION: skip, nothing to post for '{kind}' today")
        out = os.environ.get("GITHUB_OUTPUT")
        if out:
            with open(out, "a") as f:
                f.write(f"post=false\ndate={today.isoformat()}\n")
        return 0
    start, minutes, latest = WINDOWS[kind]
    if kind == "tips" and channel == "mahanavi" and ramayana_done_before(today):
        start, minutes, latest = TIPS_MORNING   # owner request 2026-11-09: Pooja Rules takes the 9-10 AM slot once the Ramayana series is complete
    return gate.run(f"cal_{kind}", start, minutes, latest)


if __name__ == "__main__":
    sys.exit(main())
