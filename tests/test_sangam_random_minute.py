"""Divine Mantra Sangam posts go out at the day's random minute, not on the 10-minute ping grid (owner 2026-12-23)."""
import datetime as dt
import runpy
import sys
from pathlib import Path

import pytest
import yaml

from channels import verse_series
from channels.beej import gate as beej_gate
from channels.calendar import gate as calendar_gate
from channels.engine import gate
from channels.mantra_sangam.scripts.ci import gate_timings

IST = gate.IST
ROOT = Path(__file__).resolve().parents[1]

SLOTS = [(key, start, minutes) for kind, (key, start, minutes, _) in gate_timings.SLOTS.items() if kind != "rashi"]
SLOTS += [("beej_mantra_sangam", beej_gate.WINDOW_START, beej_gate.WINDOW_MINUTES)]
SLOTS += [(f"cal_{kind}", *calendar_gate.WINDOWS[kind][:2]) for kind in ("today", "festivals")]
SLOTS += [(f"verse_{key}", *verse_series.SERIES[key].window[:2]) for key in ("vishnu_hi", "sangam_top_hi")]

WORKFLOWS = [f"post-mantra-sangam-{k}.yml" for k in ("rahu", "shubh", "durm", "purana")] + [
    "post-beej-mantra-sangam.yml", "post-calendar-mantra-today.yml", "post-calendar-mantra-festivals.yml",
    "post-vishnu-hindi.yml", "post-sangam-top-hindi.yml"]


def post_moment(key, start, minutes, day, delay=40):
    """Replay 10-minute pings from the window start, each reaching the gate `delay` seconds after its minute."""
    ping = dt.datetime.combine(day, start, tzinfo=IST)
    target = gate.target_time(key, day, start, minutes)
    while True:
        now = ping + dt.timedelta(seconds=delay)
        secs = gate.wait_seconds(key, now, start, minutes)
        if secs:
            return now + dt.timedelta(seconds=secs), target
        if now >= target:
            return now, target
        ping += dt.timedelta(minutes=10)


@pytest.mark.parametrize("key,start,minutes", SLOTS)
def test_post_lands_on_the_random_minute(key, start, minutes):
    digits = set()
    for i in range(60):
        moment, target = post_moment(key, start, minutes, dt.date(2026, 12, 24) + dt.timedelta(days=i))
        assert dt.timedelta(0) <= moment - target < dt.timedelta(minutes=1)
        digits.add(moment.minute % 10)
    assert len(digits) >= 8  # any minute, not only the ping minutes


def test_wait_mode_sleeps_to_the_target_and_writes_no_decision(monkeypatch, tmp_path):
    slept, out = [], tmp_path / "out.txt"
    monkeypatch.setattr(gate.time, "sleep", slept.append)
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    monkeypatch.delenv("FORCE_POST", raising=False)
    day = dt.date(2026, 12, 24)
    target = gate.target_time("beej_mantra_sangam", day, beej_gate.WINDOW_START, beej_gate.WINDOW_MINUTES)
    now = (target - dt.timedelta(minutes=4)).strftime("%Y-%m-%dT%H:%M:%S")
    monkeypatch.setattr(sys, "argv", ["gate", "--wait", "--now", now])
    assert gate.run("beej_mantra_sangam", beej_gate.WINDOW_START, beej_gate.WINDOW_MINUTES, beej_gate.LATEST) == 0
    assert slept == [240] and not out.exists()


def test_no_wait_when_forced_or_on_an_off_day(monkeypatch):
    monkeypatch.setattr(gate.time, "sleep", lambda secs: pytest.fail(f"slept {secs}"))
    before = gate.target_time("verse_sangam_top_hi", dt.date(2026, 12, 24), dt.time(8, 0), 50) - dt.timedelta(minutes=3)
    monkeypatch.setenv("FORCE_POST", "true")
    assert verse_series.wait("sangam_top_hi", before) == 0
    monkeypatch.delenv("FORCE_POST")
    assert verse_series.wait("sangam_top_hi", dt.datetime(2027, 1, 15, 8, 0, tzinfo=IST)) == 0  # series over
    monkeypatch.setenv("TIMING_KIND", "durm")  # retired slot
    monkeypatch.setattr(sys, "argv", ["gate", "--wait"])
    monkeypatch.delenv("GITHUB_OUTPUT", raising=False)
    with pytest.raises(SystemExit) as done:
        runpy.run_module("channels.mantra_sangam.scripts.ci.gate_timings", run_name="__main__")
    assert done.value.code == 0


@pytest.mark.parametrize("name", WORKFLOWS)
def test_workflow_waits_before_it_pulls_the_state(name):
    wf = yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8"))
    job = next(iter(wf["jobs"].values()))
    runs = [step.get("run", "") for step in job["steps"]]
    wait = next(i for i, r in enumerate(runs) if "--wait" in r)
    pull = next(i for i, r in enumerate(runs) if "drive_state_sync.py pull" in r)
    assert wait < pull  # a state pulled before the sleep would be stale when pushed back
    assert job["timeout-minutes"] >= 20
    if "calendar" in name:  # that gate imports the content package
        assert next(i for i, r in enumerate(runs) if "pip install -e ." in r) < wait
    assert not any('inputs.public }}" = "true"' in r for r in runs)  # a GitHub-scheduled run has no inputs, it must post public too
