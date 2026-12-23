"""Plan + gate for the Reddy Linux tech Shorts: two cards a day (morning and evening), never repeating.

Card index = (days since START) * 2 + slot, so nothing can drift. When the bank runs out nothing posts (a workflow warning says so).
    python -m channels.tech_series --slot am|pm [--now 2026-11-30T09:30:00]     # writes post=true/false
"""
import argparse
import datetime as dt
import os
import sys
from zoneinfo import ZoneInfo

from channels.engine import gate as gate_mod
from channels.engine import state as state_mod

IST = ZoneInfo("Asia/Kolkata")
START = dt.date(2026, 11, 30)
# Off since 23 Dec 2026. Owner: "do only one video per day that too 3d only stop 2d videos". The one daily video is the
# 3D explainer (content/tech_3d). Set False only if the owner asks for these Shorts again.
PAUSED = True
WINDOWS = {"am": (dt.time(9, 0), 50, dt.time(9, 55)), "pm": (dt.time(18, 30), 50, dt.time(19, 25))}
SLOTS = {"am": 0, "pm": 1}


def bank_size() -> int:
    """Number of cards, read straight from the bank file so the gate step needs no installed packages."""
    import importlib.util
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("tech_bank", Path(__file__).resolve().parents[1] / "src/mahanavi/content/tech_bank.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.count()


def card_index(d: dt.date, slot: str, total: int) -> int | None:
    n = (d - START).days * 2 + SLOTS[slot]
    return n if 0 <= n < total else None


def gate(slot: str, now: dt.datetime) -> int:
    total = bank_size()
    d = now.astimezone(IST).date()
    idx = card_index(d, slot, total)
    if PAUSED:
        post, msg, iso = False, "DECISION: skip, Reddy Linux Shorts are paused by the owner (23 Dec 2026)", d.isoformat()
    elif idx is None:
        post, msg, iso = False, f"DECISION: skip, no tech card for {d} {slot} (starts {START}, {total} cards)", d.isoformat()
    else:
        os.environ["POST_SLOT"] = f"tech_{slot}"
        post, msg, iso = gate_mod.decide(f"tech_{slot}", now, state_mod.load(), *WINDOWS[slot], force=os.environ.get("FORCE_POST") == "true")
        if total - idx <= 16:
            print(f"::warning::tech bank: only {total - idx} cards left, add more to src/mahanavi/content/tech_bank.py")
    print(msg)
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"post={'true' if post else 'false'}\ndate={iso}\n")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", choices=sorted(SLOTS), required=True)
    ap.add_argument("--now", default="")
    a = ap.parse_args()
    sys.exit(gate(a.slot, dt.datetime.fromisoformat(a.now).replace(tzinfo=IST) if a.now else dt.datetime.now(IST)))
