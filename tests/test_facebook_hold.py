import datetime as dt

from channels import y2027_queue as q


def test_a_refused_facebook_is_owed_alone():
    assert q.left_after("all", "youtube: posted x\nfacebook failed\ninstagram: posted y") == "facebook"


def test_held_facebook_items_wait_and_new_ones_go(monkeypatch):
    monkeypatch.setattr(q, "items", lambda: [{"id": "a", "at": "2026-12-30T08:00", "branch": "a"},
                                             {"id": "b", "at": "2026-12-30T09:00", "branch": "b"}])
    now = dt.datetime(2026, 12, 30, 10, 0, tzinfo=q.gate.IST)
    status = {"a": {"left": "facebook"}, "_facebook_held_until": "2026-12-31T08:00:00+05:30"}
    assert q.pick(now, status, {"a", "b"})["id"] == "b"
    assert q.pick(now, {"a": {"left": "facebook"}}, {"a", "b"})["id"] == "a"
    assert q.pick(now, {"a": {"left": "facebook"}, "_facebook_backlog_at": "2026-12-30T09:00:00+05:30"}, {"a", "b"})["id"] == "b"


def test_the_pause_file_stops_facebook_only(tmp_path, monkeypatch):
    from channels.engine import meta

    pause = tmp_path / "pause.txt"
    pause.write_text("2099-01-01T00:00:00+05:30")
    monkeypatch.setattr(meta, "PAUSE_FILE", pause)
    video = tmp_path / "v.mp4"
    video.write_bytes(b"x")
    said = []
    monkeypatch.setattr(meta, "targets", lambda token, get=None: {"page": "1", "instagram": "2", "token": "t"})
    assert meta.post(video, "title", "k", to=("facebook",), say=said.append) == 0
    assert said == ["facebook: paused by the owner, nothing sent"]
    assert meta.facebook_paused()
    pause.write_text("2000-01-01T00:00:00+05:30")
    assert not meta.facebook_paused()
