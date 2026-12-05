import importlib.util
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

_s = importlib.util.spec_from_file_location("pg", Path(__file__).resolve().parents[1] / "scripts" / "ci" / "purana_short_gate.py")
pg = importlib.util.module_from_spec(_s)
_s.loader.exec_module(pg)
IST = ZoneInfo("Asia/Kolkata")


def test_slot_is_daily_only_while_rashi_series_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(pg, "DATA_DIR", tmp_path)
    late = lambda y, m, d: datetime(y, m, d, 18, 55, tzinfo=IST)  # noqa: E731
    assert pg._decide(late(2026, 12, 8), False)[0] == "post"      # Tuesday inside the series
    assert pg._decide(late(2026, 12, 5), False)[0] == "none"      # Saturday before it starts
    assert pg._decide(late(2027, 2, 2), False)[0] == "none"       # Tuesday after it ends
    assert pg._decide(late(2027, 2, 7), False)[0] == "post"       # Sunday story day is unchanged
