"""Generic gate: should THIS call post today, and is it past today's target minute?
Shared by every Pattern-A channel -- same day-seeded-target-minute design as
ramana/scripts/ci/ramana_gate.py (and scripts/ci/cronjob_reschedule.py mirrors each
channel's formula so the daily reschedule orchestrator can compute the same target).

Each channel's own tiny scripts/ci/gate.py just calls run(channel_key, window_start,
window_minutes, latest) with its own window -- see channels/jesus/scripts/ci/gate.py for
the thinnest possible example.
"""
import argparse
import datetime as dt
import hashlib
import math
import os
import sys
import time
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")
PING_GAP_MINUTES = 10  # cron-job.org pings every 10 minutes (scripts/ci/cronjob_create.py, _every_10)


def target_time(channel_key: str, date: dt.date, window_start: dt.time, window_minutes: int) -> dt.datetime:
    """Day-seeded minute inside the window: the same date always gives the same minute, so every
    ping agrees. channel_key salts the hash so different channels don't all land on the same
    offset-from-window-start minute."""
    offset = int(hashlib.sha256(f"{channel_key}-gate-{date.isoformat()}".encode()).hexdigest(), 16) % (window_minutes + 1)
    return dt.datetime.combine(date, window_start, tzinfo=IST) + dt.timedelta(minutes=offset)


def decide(channel_key, now, state, window_start, window_minutes, latest, force=False):
    """Return (post: bool, message: str, date_iso: str)."""
    now = now.astimezone(IST)
    date = now.date()
    iso = date.isoformat()
    tgt = target_time(channel_key, date, window_start, window_minutes)
    key = os.environ.get("POST_SLOT", "")
    key = f"{iso}#{key}" if key else iso
    if key in state.get("posted", {}) and not force:
        return False, f"DECISION: skip, already done ({state['posted'][key]['row']} -> {state['posted'][key]['video_id']})", iso
    if force:
        return True, f"DECISION: post {channel_key} (forced)", iso
    if now < tgt:
        return False, f"DECISION: skip, before target {tgt:%H:%M} IST (now {now:%H:%M})", iso
    if now.time() > latest:
        return False, f"DECISION: skip, missed window (now {now:%H:%M}, latest {latest:%H:%M})", iso
    late = int((now - tgt).total_seconds() // 60)
    return True, f"DECISION: post {channel_key} (target {tgt:%H:%M}, now {now:%H:%M}, {late} min after target)", iso


def wait_seconds(channel_key: str, now: dt.datetime, window_start: dt.time, window_minutes: int) -> int:
    """Seconds this call should sleep so the post goes out at today's random minute, not at the next 10-minute ping. Only the ping that
    comes in the last 10 minutes before the target waits; earlier pings leave it to a later one, a ping after the target posts at once."""
    now = now.astimezone(IST)
    ahead = math.ceil((target_time(channel_key, now.date(), window_start, window_minutes) - now).total_seconds())
    return ahead if 0 < ahead <= PING_GAP_MINUTES * 60 else 0


def wait(channel_key: str, now: dt.datetime, window_start: dt.time, window_minutes: int) -> int:
    """The --wait call of a gate: sleep up to today's target minute. It reads no state, so the workflow pulls the state afterwards and the
    normal gate call still decides whether to post."""
    now = now.astimezone(IST)
    tgt = target_time(channel_key, now.date(), window_start, window_minutes)
    secs = wait_seconds(channel_key, now, window_start, window_minutes)
    print(f"WAIT: {channel_key} target {tgt:%H:%M} IST, now {now:%H:%M}, sleeping {secs} s", flush=True)
    if secs:
        time.sleep(secs)
    return 0


def run(channel_key: str, window_start: dt.time, window_minutes: int, latest: dt.time) -> int:
    """Called by each channel's own scripts/ci/gate.py. Reads state via STATE_FILE (engine.state's
    default), writes GitHub Actions outputs post=true/false and date=<iso>."""
    from . import state as state_mod

    ap = argparse.ArgumentParser()
    ap.add_argument("--now", help="fixed IST time for testing, e.g. 2026-10-07T05:12:00")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--wait", action="store_true", help="only sleep up to today's random minute; run before the state is pulled")
    args = ap.parse_args()
    now = dt.datetime.fromisoformat(args.now).replace(tzinfo=IST) if args.now else dt.datetime.now(IST)
    force = args.force or os.environ.get("FORCE_POST") == "true"
    if args.wait:
        return 0 if force else wait(channel_key, now, window_start, window_minutes)
    post, message, iso = decide(
        channel_key, now, state_mod.load(), window_start, window_minutes, latest,
        force=force,
    )
    print(message)
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"post={'true' if post else 'false'}\ndate={iso}\n")
    return 0
