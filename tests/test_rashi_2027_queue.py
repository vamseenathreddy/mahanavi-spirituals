"""The queued 2027 rashi Shorts: one a day from 26 Dec, live by 08:30 IST, never twice."""
import datetime as dt
from pathlib import Path

from channels import rashi_2027_queue as queue
from channels.engine import gate

ROOT = Path(__file__).resolve().parents[1]


def test_one_rashi_a_day_with_no_gap_and_the_words_ready() -> None:
    days = queue.days()
    assert [dt.date.fromisoformat(d) for d in days] == [dt.date(2026, 12, 26) + dt.timedelta(i) for i in range(9)]
    assert list(days.values()) == ["karka", "simha", "kanya", "tula", "vrischika", "dhanu", "makara", "kumbha", "meena"]
    for rashi in days.values():
        assert (ROOT / f"channels/stories/{rashi}_2027_post.json").is_file()


def test_the_minute_leaves_time_to_be_live_by_half_past_eight() -> None:
    for day in queue.days():
        at = gate.target_time(queue.KEY, dt.date.fromisoformat(day), queue.WINDOW_START, queue.WINDOW_MINUTES)
        assert dt.time(8, 0) <= at.time() <= dt.time(8, 22)


def test_the_gate_posts_once_after_the_minute(tmp_path, monkeypatch) -> None:
    out = tmp_path / "out"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    monkeypatch.setenv("STATE_FILE", str(tmp_path / "state.json"))
    monkeypatch.setenv("POST_SLOT", queue.KEY)
    monkeypatch.delenv("FORCE_POST", raising=False)

    def ask(now: str) -> dict[str, str]:
        out.write_text("", encoding="utf-8")
        assert queue.main(["gate", "--now", now]) == 0
        return dict(line.split("=", 1) for line in out.read_text(encoding="utf-8").splitlines())

    assert ask("2026-12-26T07:59:00")["post"] == "false"
    first = ask("2026-12-26T08:30:00")
    assert (first["post"], first["rashi"], first["last"]) == ("true", "karka", "false")
    assert queue.main(["done", "--date", "2026-12-26"]) == 0
    assert ask("2026-12-26T08:40:00")["post"] == "false"
    last = ask("2027-01-03T08:30:00")
    assert (last["post"], last["rashi"], last["last"]) == ("true", "meena", "true")
    assert ask("2027-01-04T08:30:00") == {"post": "false"}


def test_the_workflow_and_its_pings_are_wired() -> None:
    wf = (ROOT / ".github/workflows/post-rashi-2027-queue.yml").read_text(encoding="utf-8")
    assert "channels.rashi_2027_queue gate" in wf and "channels.post_all" in wf
    assert "cronjob_disable.py post-rashi-2027-queue.yml" in wf
    assert '"post-rashi-2027-queue.yml"' in (ROOT / "scripts/ci/cronjob_create.py").read_text(encoding="utf-8")
