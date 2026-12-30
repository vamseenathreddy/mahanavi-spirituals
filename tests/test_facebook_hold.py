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
