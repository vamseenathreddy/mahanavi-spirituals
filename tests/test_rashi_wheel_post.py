"""The poster of the compatibility Short (wheel version): time, title, guard, workflow."""
from __future__ import annotations

from datetime import date
from zoneinfo import ZoneInfo

import yaml

from mahanavi.content import rashi_topics as rt
from mahanavi.scripts import post_rashi_topics_short as topics_poster
from mahanavi.scripts import post_rashi_wheel_short as p

IST = ZoneInfo("Asia/Kolkata")


def test_go_live_is_eight_oh_one_ist():
    t = p.go_live(date(2026, 12, 20), "08:01", IST)
    assert f"{t:%a %d %b %H:%M}" == "Sun 20 Dec 08:01"
    assert topics_poster.utc_stamp(t) == "2026-12-20T02:31:00.000Z"


def test_needle_matches_the_title_and_no_other_short():
    assert p.NEEDLE in rt.people().title
    for k in topics_poster.NEEDLE.values():
        assert p.NEEDLE not in k and k not in rt.people().title        # the four earlier Shorts never count as this one


def test_workflow_is_dispatch_only_with_the_right_inputs():
    d = yaml.safe_load(open(".github/workflows/post-rashi-wheel.yml", encoding="utf-8"))
    assert set(d[True]["workflow_dispatch"]["inputs"]) == {"date", "at", "plan", "public", "sync", "check"}
    assert d[True]["workflow_dispatch"]["inputs"]["at"]["default"] == "08:01" and "schedule" not in d[True]


def test_sync_retries_a_new_playlist_that_answers_404(monkeypatch):
    calls = {"n": 0}

    class Req:
        def __init__(self, fn):
            self.fn = fn

        def execute(self):
            return self.fn()

    class Items:
        def list(self, **kw):
            if kw.get("playlistId") == "PL_NEW":
                calls["n"] += 1
                if calls["n"] < 2:
                    return Req(lambda: (_ for _ in ()).throw(RuntimeError("404 playlist not found")))
                return Req(lambda: {"items": []})
            return Req(lambda: {"items": [{"status": {"privacyStatus": "public"}, "snippet": {"title": "జీవితంలో మీరు ఏ రాశి వారితో జాగ్రత్తగా ఉండాలి? | Rashi Compatibility", "resourceId": {"videoId": "VID1"}}}]})

    class Chans:
        def list(self, **kw):
            return Req(lambda: {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UP"}}}]})

    class YT:
        def channels(self):
            return Chans()

        def playlistItems(self):
            return Items()

    class Up:
        added = []

        def add_to_playlist(self, vid, pid):
            self.added.append((vid, pid))
            return True

    import channels.engine.upload as engine_upload

    monkeypatch.setattr(engine_upload, "find_or_create_playlist", lambda yt, *a: "PL_NEW")
    up, out = Up(), []
    assert p.sync(up, YT(), say=out.append, tries=3, wait=0.0) == 1
    assert up.added == [("VID1", "PL_NEW")] and calls["n"] == 2
