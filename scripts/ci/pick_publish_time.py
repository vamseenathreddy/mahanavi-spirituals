"""Pick when the day's Reddy Linux video goes public: a random time, leaning to the hours that have drawn more views.

    python scripts/ci/pick_publish_time.py --day 2026-12-24 --stats stats.txt

stats.txt holds the STATS lines printed by scripts/ci/reddy_stats.py (every video with its publish time and views).
Never a fixed time: the hour block is drawn by weight, the minute inside it is random, and the clock times of the last
days are avoided. About one day in three another block is tried, so that other hours get measured too.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import re
import statistics
from pathlib import Path

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
BLOCKS = [(7, 10), (10, 13), (13, 16), (16, 19), (19, 23)]  # IST hours
SPECS = Path(__file__).resolve().parents[2] / "content/tech_3d"
GAP = 40  # minutes away from the clock times of the last days


def parse(text: str) -> list[dict]:
    out = []
    for line in text.splitlines():
        f = line.partition("STATS\t")[2].split("\t")
        if len(f) < 8 or f[0] == "channel":
            continue
        m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", f[1])
        secs = sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0
        out.append({"at": dt.datetime.fromisoformat(f[0].replace("Z", "+00:00")), "secs": secs, "privacy": f[2], "views": int(f[3].split("=")[1])})
    return out


def blocks(videos: list[dict], now: dt.datetime) -> list[tuple[int, float]]:
    """per hour block: (videos, score). 1.0 = as good as usual for its kind (Short or long), pulled to 1.0 when few."""
    seen = [v for v in videos if v["privacy"] == "public" and now - v["at"] >= dt.timedelta(hours=24)]
    usual = {k: max(1.0, statistics.median([v["views"] for v in seen if (v["secs"] <= 180) == k] or [1])) for k in (True, False)}
    got: list[list[float]] = [[] for _ in BLOCKS]
    for v in seen:
        hour = v["at"].astimezone(IST).hour
        for i, (a, b) in enumerate(BLOCKS):
            if a <= hour < b:
                got[i].append(min(4.0, v["views"] / usual[v["secs"] <= 180]))
    return [(len(g), (sum(g) + 3.0) / (len(g) + 3)) for g in got]


def recent_clocks(day: dt.date, videos: list[dict]) -> list[int]:
    """minutes after midnight IST at which the last videos went (or were planned to go) public"""
    planned = []
    for p in SPECS.glob("*.json"):
        at = json.loads(p.read_text(encoding="utf-8")).get("publish_at")
        if at:
            t = dt.datetime.fromisoformat(at.replace("Z", "+00:00")).astimezone(IST)
            if t.date() < day:
                planned.append(t)
    long = [v["at"].astimezone(IST) for v in videos if v["secs"] > 180 and v["privacy"] == "public" and v["at"].astimezone(IST).date() < day]
    return [t.hour * 60 + t.minute for t in sorted(planned)[-3:] + sorted(long)[-3:]]


def choose(day: dt.date, videos: list[dict], now: dt.datetime, rng: random.Random) -> tuple[dt.datetime, int, bool, list[tuple[int, float]]]:
    stats, avoid = blocks(videos, now), recent_clocks(day, videos)
    free = [[m for m in range(a * 60, b * 60) if m % 30 and all(abs(m - x) >= GAP for x in avoid)] for a, b in BLOCKS]
    explore = rng.random() < 1 / 3
    weights = [(1 / (1 + n) if explore else score ** 4) if free[i] else 0.0 for i, (n, score) in enumerate(stats)]
    i = rng.choices(range(len(BLOCKS)), weights)[0]
    m = rng.choice(free[i])
    return dt.datetime.combine(day, dt.time(m // 60, m % 60), IST), i, explore, stats


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--day", required=True, type=dt.date.fromisoformat, help="IST date the video goes public")
    ap.add_argument("--stats", required=True, type=Path)
    a = ap.parse_args(argv)
    videos = parse(a.stats.read_text(encoding="utf-8"))
    if not videos:
        raise SystemExit("no STATS video lines in the file")
    at, i, explore, stats = choose(a.day, videos, dt.datetime.now(dt.timezone.utc), random.SystemRandom())
    print(f"publish_at: {at.astimezone(dt.timezone.utc):%Y-%m-%dT%H:%M:00Z}  ({at:%H:%M} IST on {at:%d %b})")
    print(f"hour block {BLOCKS[i][0]:02d}-{BLOCKS[i][1]:02d} IST, " + ("trying this hour to learn more" if explore else "drawn by views"))
    for (s, e), (n, score) in zip(BLOCKS, stats):
        print(f"  {s:02d}-{e:02d} IST: {n} videos, score {score:.2f}")
    print(f"videos counted: {len(videos)}, their views added up: {sum(v['views'] for v in videos)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
