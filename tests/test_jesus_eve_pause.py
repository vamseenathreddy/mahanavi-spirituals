import subprocess
import sys


def _run(*args, env=None):
    import os
    e = dict(os.environ, **(env or {}))
    e.pop("FORCE_POST", None)
    e.update(env or {})
    return subprocess.run([sys.executable, "-m", "channels.jesus.scripts.ci.gate_eve", *args],
                          capture_output=True, text=True, env=e)


def test_eve_slot_paused_by_default(tmp_path):
    out = tmp_path / "out.txt"
    r = _run(env={"GITHUB_OUTPUT": str(out)})
    assert r.returncode == 0
    assert "paused" in r.stdout
    assert "post=false" in out.read_text()


def test_hindi_lakshmi_series_paused(tmp_path, monkeypatch):
    import datetime as dt
    from channels import lakshmi108_plan as p
    out = tmp_path / "o.txt"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    monkeypatch.delenv("FORCE_POST", raising=False)
    now = dt.datetime(2026, 12, 25, 17, 30, tzinfo=p.IST)
    assert p.gate("name", now, "hi") == 0
    assert "post=false" in out.read_text()


def test_quiz_slot_paused_by_default(tmp_path):
    import os
    import subprocess
    import sys
    e = dict(os.environ)
    e.pop("FORCE_POST", None)
    out = tmp_path / "q.txt"
    e["GITHUB_OUTPUT"] = str(out)
    r = subprocess.run([sys.executable, "-m", "channels.jesus.scripts.ci.gate_quiz"],
                       capture_output=True, text=True, env=e)
    assert r.returncode == 0
    assert "paused" in r.stdout
    assert "post=false" in out.read_text()
