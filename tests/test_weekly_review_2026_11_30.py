import datetime as dt
import importlib.util
from pathlib import Path

from channels.mantra_sangam.scripts.ci import gate_timings as g
from mahanavi.content import temple_secrets as ts

_p = Path(__file__).resolve().parents[1] / "scripts" / "ci" / "upload_campaign_shorts.py"
_spec = importlib.util.spec_from_file_location("upload_campaign_shorts", _p)
up = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(up)


def test_sangam_slots() -> None:
    days = [dt.date(2026, 12, 1) + dt.timedelta(days=i) for i in range(14)]
    assert all(g.is_off("durm", d) for d in days)
    assert sum(not g.is_off("purana", d) for d in days) == 7
    assert not any(g.is_off(k, d) for k in ("rahu",) for d in days)
    assert sum(not g.is_off("shubh", d) for d in days) == 7


def test_campaign_titles_fit() -> None:
    long = "x" * 100 + " #Shorts 6"
    assert len(up.fit_title(long)) <= 100 and up.fit_title(long).endswith(" #Shorts 6")
    assert up.fit_title("short #Shorts 1") == "short #Shorts 1"


def test_temple_stock_and_titles() -> None:
    assert len({t.slug for t in ts.TEMPLES}) == len(ts.TEMPLES) >= 9
    for t in ts.TEMPLES:
        assert len(t.points) >= 10
        assert len(ts.build(t, dt.date(2027, 1, 1)).title) <= 100
