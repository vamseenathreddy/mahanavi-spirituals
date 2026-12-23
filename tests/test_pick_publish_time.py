import datetime as dt
import importlib.util
import random
from pathlib import Path

spec = importlib.util.spec_from_file_location("pick_publish_time", Path(__file__).resolve().parents[1] / "scripts/ci/pick_publish_time.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)


def line(at: str, views: int, length: str = "PT4M20S", privacy: str = "public") -> str:
    return f"2026-12-23T01:00:00.000Z STATS\t{at}\t{length}\t{privacy}\tviews={views}\tlikes=0\tcomments=0\tabc\tA title"


def test_random_time_leans_to_the_better_hours_and_stays_away_from_recent_ones(monkeypatch, tmp_path):
    monkeypatch.setattr(P, "SPECS", tmp_path)
    # morning videos (09:45 IST) did far better than evening ones (18:15 IST)
    text = "\n".join([line(f"2026-12-{d:02d}T04:15:00Z", 300) for d in range(1, 11)] + [line(f"2026-12-{d:02d}T12:45:00Z", 3) for d in range(1, 11)])
    videos, day = P.parse(text + "\nSTATS\tchannel\tReddy Linux\tsubscribers=2"), dt.date(2026, 12, 24)
    assert len(videos) == 20 and videos[0]["secs"] == 260
    rng, picked = random.Random(1), []
    for _ in range(600):
        at, i, explore, stats = P.choose(day, videos, dt.datetime(2026, 12, 23, tzinfo=dt.timezone.utc), rng)
        m = at.hour * 60 + at.minute
        assert at.date() == day and 7 <= at.hour < 23 and at.minute not in (0, 30)
        assert abs(m - (9 * 60 + 45)) >= P.GAP and abs(m - (18 * 60 + 15)) >= P.GAP  # not the clock times of recent days
        picked.append(i)
    assert stats[0][1] > stats[3][1] and picked.count(0) > picked.count(3) * 2
    assert len({*picked}) == len(P.BLOCKS)  # every block still gets tried
