"""Posts the 2027 by-rasi Shorts and date lists (owner 2026-12-28): everything by 31 Dec noon, at random times,
always before 3 PM, to YouTube, Facebook and Instagram.

The list and each item's earliest time are in stories/y2027_queue.json. Each call posts the first due item whose
video branch exists. What has gone out is kept in status.json on the branch y2027-state.

    python3 -m channels.y2027_queue plan     rewrite the queue's times (before anything is posted)
    python3 -m channels.y2027_queue run      post the next due item
    python3 -m channels.y2027_queue status
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import subprocess
import sys
from pathlib import Path

from channels.engine import gate
from channels.stories.pelli_make import KEYS

# the same poster serves later one-day queues: each names its own list, record branch and hours
QUEUE = Path(__file__).parent / "stories" / os.environ.get("QUEUE_NAME", "y2027_queue.json")
BRANCH = os.environ.get("QUEUE_STATE", "y2027-state")
FIRST = dt.time.fromisoformat(os.environ.get("QUEUE_FIRST", "06:00"))
LAST = dt.time.fromisoformat(os.environ.get("QUEUE_LAST", "14:55"))
MAX_TRIES = 4


def items() -> list[dict]:
    return json.loads(QUEUE.read_text(encoding="utf-8"))["items"]


def plan() -> None:
    rnd = random.Random(2027)
    def series(cat, keys):
        return [{"id": f"{cat}_{k}", "branch": f"y27-{cat}-{k}-media", "spec": f"channels/stories/y2027/{cat}_{k}_post.json"} for k in keys]
    pelli = [{"id": f"pelli_{k}", "branch": f"pelli-{k}-media", "spec": f"channels/stories/pelli/{k}_post.json"} for k in KEYS[1:]]
    groups = [pelli, *(series(c, KEYS) for c in ("illu", "vahanam", "vidya", "videsi", "santanam"))]
    lists = [{"id": f"dates_{k}", "branch": f"y27-dates-{k}-media", "spec": f"channels/stories/y2027/dates_{k}_post.json"}
             for k in ("ekadashi", "pournami", "amavasya", "grahanalu")]
    order = []
    while any(groups):  # subjects mixed at random, the rasis of one subject stay in order
        g = rnd.choices(range(len(groups)), weights=[len(x) for x in groups])[0]
        order.append(groups[g].pop(0))
    for n, item in zip((9, 27, 48, 66), lists, strict=True):
        order.insert(n, item)
    days = [(dt.date(2026, 12, 28), 7 * 60 + 30, 14 * 60 + 40), (dt.date(2026, 12, 29), 6 * 60, 14 * 60 + 40),
            (dt.date(2026, 12, 30), 6 * 60, 14 * 60 + 40), (dt.date(2026, 12, 31), 6 * 60, 11 * 60 + 40)]
    total = sum(b - a for _, a, b in days)
    step, at = total / len(order), []
    for n in range(len(order)):
        left = n * step + rnd.uniform(0.1, 0.7) * step
        for day, a, b in days:
            if left < b - a:
                at.append(dt.datetime.combine(day, dt.time()) + dt.timedelta(minutes=int(a + left)))
                break
            left -= b - a
    for item, when in zip(order, at, strict=True):
        item["at"] = when.isoformat(timespec="minutes")
    QUEUE.write_text(json.dumps({"note": "Owner 2026-12-28: all by 31 Dec noon, random times, before 3 PM IST.", "items": order},
                                indent=1), encoding="utf-8")
    print(len(order), "items,", order[0]["at"], "to", order[-1]["at"])


def git(*args: str, cwd: str | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def read_status() -> dict:
    try:
        git("fetch", "--quiet", "--depth=1", "origin", BRANCH)
        return json.loads(git("show", "FETCH_HEAD:status.json"))
    except subprocess.CalledProcessError:
        if git("ls-remote", "--heads", "origin", BRANCH).strip():
            raise  # it exists but could not be read: posting blind could post twice
        return {}


def write_status(status: dict) -> None:
    import tempfile

    url = f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}.git"
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "status.json").write_text(json.dumps(status, indent=1, sort_keys=True), encoding="utf-8")
        git("init", "-q", "-b", BRANCH, cwd=d)
        git("config", "user.name", "github-actions", cwd=d)
        git("config", "user.email", "actions@github.com", cwd=d)
        git("add", "-A", cwd=d)
        git("commit", "-qm", "status", cwd=d)
        git("push", "-qf", url, BRANCH, cwd=d)


def pick(now: dt.datetime, status: dict, ready: set[str]) -> dict | None:
    """first due, unfinished item with a video; ones that failed wait behind untried ones"""
    if not FIRST <= now.time() <= LAST:
        return None
    stamp = now.replace(tzinfo=None).isoformat(timespec="minutes")
    due = [i for i in items() if i["at"] <= stamp and i["branch"] in ready]
    due = [i for i in due if status.get(i["id"], {}).get("left") != "" and status.get(i["id"], {}).get("tries", 0) < MAX_TRIES]
    return min(due, key=lambda i: (status.get(i["id"], {}).get("tries", 0), i["at"]), default=None)


def media(item: dict) -> None:
    git("fetch", "--quiet", "--depth=1", "origin", f"refs/heads/{item['branch']}")
    out = Path("data/generated/post")
    out.mkdir(parents=True, exist_ok=True)
    for f in ("youtube.mp4", "meta.mp4", "thumb.jpg"):
        (out / f).write_bytes(subprocess.run(["git", "show", f"FETCH_HEAD:{f}"], check=True, capture_output=True).stdout)
    (out / "facebook.mp4").write_bytes((out / "meta.mp4").read_bytes())  # so each app gets its own words
    item["sha"] = git("rev-parse", "FETCH_HEAD").strip()


def left_after(to: str, log: str) -> str:
    """which part is still to post: '' (nothing), 'youtube', 'meta', 'instagram' or 'all'"""
    yt = to not in ("all", "youtube") or "youtube: posted" in log or "youtube: already" in log
    done = {n: f"{n}: posted" in log or f"{n}: already posted" in log for n in ("facebook", "instagram")}
    fb = to in ("youtube", "instagram") or done["facebook"]
    ig = to == "youtube" or done["instagram"]
    if fb and ig:
        return "" if yt else "youtube"
    if yt:
        return "instagram" if fb else "meta"
    return "all"


def run() -> int:
    now = dt.datetime.now(gate.IST)
    status = read_status()
    ready = {line.split("refs/heads/")[1] for line in git("ls-remote", "--heads", "origin").splitlines() if "refs/heads/" in line}
    item = pick(now, status, ready)
    if not item:
        print("nothing due")
        return 0
    mark = status.get(item["id"], {})
    to = mark.get("left", "all")
    held = status.get("_youtube_held_until", "") > now.isoformat()
    if held and to == "youtube":
        print("youtube is on hold")
        return 0
    if held and to == "all":
        to = "meta"
    print(f"posting {item['id']} ({to})")
    # written down before posting: if this run dies, the item counts as tried
    status[item["id"]] = {**mark, "tries": mark.get("tries", 0) + 1, "at": now.isoformat(timespec="minutes")}
    write_status(status)
    media(item)
    base = f"https://cdn.jsdelivr.net/gh/{os.environ['GITHUB_REPOSITORY']}@{item['sha']}"
    cmd = [sys.executable, "-m", "channels.post_all", "--spec", item["spec"], "--dir", "data/generated/post", "--to", to,
           "--meta-url", f"{base}/meta.mp4", "--cover-url", f"{base}/thumb.jpg"]
    res = subprocess.run(cmd, capture_output=True, text=True)
    log = res.stdout + res.stderr
    print(log)
    left = left_after(to, log)
    if held and mark.get("left", "all") == "all":
        left = "youtube" if not left else "all"
    if "uploadLimitExceeded" in log or "quotaExceeded" in log or "exceeded the number of videos" in log:
        status["_youtube_held_until"] = (now + dt.timedelta(hours=2)).isoformat()
        print("::warning::YouTube refused more uploads for now; holding YouTube for two hours")
    status[item["id"]]["left"] = left
    if left != "":
        print(f"::warning::{item['id']}: still to post: {left}")
    else:
        status[item["id"]]["tries"] = 0
    write_status(status)
    return 0 if left == "" or held else 1


def show() -> None:
    status = read_status()
    for i in items():
        m = status.get(i["id"])
        print(i["at"], i["id"], "-" if not m else "done" if m.get("left") == "" else f"left {m.get('left')} tries {m.get('tries')}")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "status"
    sys.exit({"plan": plan, "run": run, "status": show}[what]())
