"""Daily poster for the 2027 business Short: series dates, the English half of the description, and the scheduled upload body."""
from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from mahanavi.config import Settings
from mahanavi.content import rashi_business as rb
from mahanavi.content import rashi_business_seo as seo
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts import post_rashi_business_short as poster


def test_series_runs_mesha_first_then_one_rashi_a_day() -> None:
    assert poster.SERIES_START == date(2026, 12, 18) and poster.SERIES_DAYS == 12
    assert [poster.rashi_for(date(2026, 12, 18 + i)) for i in range(12)] == list(range(12))
    assert poster.utc_stamp(datetime.fromisoformat("2026-12-18T09:40:00+05:30")) == "2026-12-18T04:10:00.000Z"


def test_outside_the_twelve_days_nothing_is_posted(capsys) -> None:
    assert poster.main(["--date", "2027-01-02", "--plan"]) == 0
    assert "SKIP: outside the 12-day series window" in capsys.readouterr().out


def test_plan_prints_the_go_live_time_and_stops(capsys) -> None:
    assert poster.main(["--plan", "--now", "2026-12-18T08:58:00+05:30"]) == 0
    out = capsys.readouterr().out
    assert "Go-live: Fri 18 Dec 09:40 AM IST, inside Amrit chaughadiya 09:37 AM - 10:49 AM" in out


def test_english_half_has_a_twin_for_every_telugu_line_of_every_rashi() -> None:
    for r in range(12):
        d = rb.one(r)
        assert len(seo.BIZ_EN[r]) == len(d["business"]), r
        assert all(t in seo.TIP_EN for t in d["tips"][:-1]), r                 # the last tip is the care-months line
        assert all(p in seo.PEOPLE_EN for p in d["people"]), r
        assert all(m in seo.MONTH_EN for m in d["care_months"]) and d["care_months"], r
        en = seo.english_block(r, d)
        best = max(range(12), key=lambda i: (d["months"][i]["score"], i))
        assert f"Best month for business in 2027: {seo.MONTH_EN[d['months'][best]['month_te']]}." in en
        assert seo.LORD_EN[r] in en and seo.TRANSLIT[r] in en and d["name_en"] in en
        assert not any("\u0c00" <= c <= "\u0c7f" for c in en), f"Telugu letters leaked into the English block of rashi {r}"


def test_description_is_long_english_rich_and_safe_for_every_rashi() -> None:
    for r in range(12):
        s = seo.build_seo(r)
        assert 2800 < len(s.description) < 3900, (r, len(s.description))     # room is left for the card text the uploader appends (cap 4900)
        assert "http" not in s.description.lower() and "www." not in s.description
        assert "\u2014" not in s.description and "\u2013" not in s.description  # no dashes used as pauses
        assert "tomorrow" not in s.description.lower() and "daily" not in s.description.lower()
        assert "claude" not in s.description.lower() and " ai " not in s.description.lower()
        assert "financial or investment advice" in s.description


def test_english_localization_is_short_enough_and_link_free() -> None:
    for r in range(12):
        loc = seo.localizations(r)["en"]
        assert len(loc["title"]) <= 100 and "2027" in loc["title"] and "Yearly" not in loc["title"]
        assert len(loc["description"]) < 4900 and "http" not in loc["description"].lower()


def test_single_care_month_reads_nelalo_not_nelallo() -> None:
    tula = rb.one(6)["tips"][-1]
    assert tula == "జూన్ నెలలో పెద్ద ఖర్చులను ఆలోచించి చేయండి"
    assert rb.one(0)["tips"][-1] == "ఏప్రిల్, డిసెంబర్ నెలల్లో పెద్ద ఖర్చులను ఆలోచించి చేయండి"


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    token = tmp_path / "youtube_token.json"
    token.write_text('{"token": "fake", "refresh_token": "fake"}', encoding="utf-8")
    (tmp_path / "Images").mkdir()
    return Settings(images_root=tmp_path / "Images", output_dir=tmp_path / "generated", database_path=tmp_path / "db.sqlite",
                    log_dir=tmp_path / "logs", youtube_token_file=token)


def _upload(settings: Settings, tmp_path: Path, **kw):
    video = tmp_path / "v.mp4"
    video.write_bytes(b"fake video bytes")
    yt = MagicMock()
    yt.videos.return_value.insert.return_value.execute.return_value = {"id": "abc123"}
    up = YouTubeShortsUploader(settings)
    with patch.object(up, "_build_service", return_value=yt):
        res = up.upload(video, ShortSeoContent(title="t", description="d", hashtags=["#Shorts"]), **kw)
    return res, yt.videos.return_value.insert.call_args.kwargs


def test_scheduled_upload_is_private_with_publish_at_and_english_localization(settings: Settings, tmp_path: Path) -> None:
    res, kw = _upload(settings, tmp_path, privacy_status="unlisted", publish_at="2026-12-18T04:10:00.000Z", language="te",
                      localizations={"en": {"title": "Mesha Rasi Business 2027", "description": "see https://example.com now"}})
    assert res.success and kw["part"] == "snippet,status,localizations"
    assert kw["body"]["status"] == {"privacyStatus": "private", "publishAt": "2026-12-18T04:10:00.000Z", "selfDeclaredMadeForKids": False}
    assert kw["body"]["snippet"]["defaultLanguage"] == "te" and kw["body"]["snippet"]["defaultAudioLanguage"] == "te"
    assert kw["body"]["localizations"]["en"]["title"] == "Mesha Rasi Business 2027"
    assert "http" not in kw["body"]["localizations"]["en"]["description"]


def test_unscheduled_upload_is_unchanged(settings: Settings, tmp_path: Path) -> None:
    res, kw = _upload(settings, tmp_path, privacy_status="unlisted")
    assert res.success and kw["part"] == "snippet,status"
    assert kw["body"]["status"]["privacyStatus"] == "unlisted" and "publishAt" not in kw["body"]["status"]
    assert "defaultLanguage" not in kw["body"]["snippet"] and "localizations" not in kw["body"]


def _yt_for_sync(in_playlist: list[str], uploads: list[tuple[str, str, str]]):
    """A fake YouTube client: the series playlist holds `in_playlist`, the uploads list holds (video id, title, privacy)."""
    yt = MagicMock()

    def items_list(**kw):
        m = MagicMock()
        if kw["playlistId"] == "UPLOADS":
            m.execute.return_value = {"items": [{"snippet": {"title": t, "resourceId": {"videoId": v}}, "status": {"privacyStatus": p}} for v, t, p in uploads]}
        else:
            m.execute.return_value = {"items": [{"snippet": {"resourceId": {"videoId": v}}} for v in in_playlist]}
        return m

    yt.playlistItems.return_value.list.side_effect = items_list
    yt.channels.return_value.list.return_value.execute.return_value = {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UPLOADS"}}}]}
    return yt


def test_sync_adds_public_business_shorts_missing_from_the_playlist(settings: Settings) -> None:
    mesha_title = seo.labels(0)[1] + " | Mahanavi Spirituals"
    vrush_title = seo.labels(1)[1] + " | Mahanavi Spirituals"
    yt = _yt_for_sync(
        in_playlist=["already"],
        uploads=[("mesha", mesha_title, "public"), ("vrush", vrush_title, "private"),            # still scheduled: skip for now
                 ("already", seo.labels(2)[1], "public"),                                          # already in the playlist
                 ("other", "ఈరోజు రాహు కాలం | Mahanavi Spirituals", "public")])                    # not part of this series
    up = YouTubeShortsUploader(settings)
    with patch.object(up, "add_to_playlist", return_value=True) as add, patch("channels.engine.upload.find_or_create_playlist", return_value="PL1"):
        assert poster.sync_series_playlist(up, yt, say=lambda _m: None) == 1
    add.assert_called_once_with("mesha", "PL1")


def test_sync_never_raises(settings: Settings) -> None:
    yt = MagicMock()
    yt.playlistItems.return_value.list.side_effect = RuntimeError("quota")
    up = YouTubeShortsUploader(settings)
    with patch("channels.engine.upload.find_or_create_playlist", return_value="PL1"):
        assert poster.sync_series_playlist(up, yt, say=lambda _m: None) == 0


# ---------------------------------------------------------------- luck titles and publishing now (owner, 18 Dec 2026, 14:57 IST)

def test_titles_use_the_owners_luck_style_and_mesha_keeps_the_posted_question() -> None:
    from mahanavi.content.branding import BRAND_TITLE_SUFFIX

    assert seo.labels(0)[1] == "2027 లో మేష రాశి వారి వ్యాపారంలో లాభాల నెల ఏది? | Mesha Rasi Business"      # public since 18 Dec: never changes
    for r in range(1, 12):
        needle, title = seo.labels(r)
        disp = rb.one(r)["disp"]
        assert title == f"2027లో {disp} రాశికి అదృష్టం గట్టిగా కొడుతుంది! లక్ష్మీదేవి తలుపు తట్టినట్లే"
        assert needle == f"{disp} రాశికి అదృష్టం గట్టిగా కొడుతుంది" and needle in title            # the guard finds the title it made
        assert seo.question_needle(r) not in title and "ఫలితాలు" not in title
        assert len(title) + len(BRAND_TITLE_SUFFIX) <= 100
    assert len({seo.labels(r)[1] for r in range(12)}) == 12


def test_english_title_follows_the_luck_hook_and_fits() -> None:
    for r in range(12):
        t = seo.english_title(r)
        assert seo.TRANSLIT[r] in t and "2027" in t and "Lakshmi" in t and "Business" in t and len(t) <= 100


def test_guards_know_both_title_styles() -> None:
    from mahanavi.publishers.recent_titles import is_posted

    for r in range(12):
        new_style, old_style = seo.labels(r)[1], f"2027 లో {seo.question_needle(r)} ఏది? | {seo.TRANSLIT[r]} Rasi Business"
        for title in (new_style, old_style):
            assert is_posted([title + " | Mahanavi Spirituals"], *seo.needles(r))
            assert not any(is_posted([title], *seo.needles(o)) for o in range(12) if o != r)             # and never another rashi's


def test_playlist_sync_files_shorts_of_both_title_styles(settings: Settings) -> None:
    yt = _yt_for_sync(in_playlist=[], uploads=[("old", seo.labels(0)[1] + " | Mahanavi Spirituals", "public"),
                                               ("new", seo.labels(1)[1] + " | Mahanavi Spirituals", "public")])
    up = YouTubeShortsUploader(settings)
    with patch.object(up, "add_to_playlist", return_value=True) as add, patch("channels.engine.upload.find_or_create_playlist", return_value="PL1"):
        assert poster.sync_series_playlist(up, yt, say=lambda _m: None) == 2
    assert {c.args for c in add.call_args_list} == {("old", "PL1"), ("new", "PL1")}


class _Run:
    """Everything main() touches outside this module, faked: the YouTube client, the renderer, the thumbnail, the playlist, Telegram."""

    def __init__(self, monkeypatch, settings: Settings, tmp_path: Path, titles=(), fail: str = "") -> None:
        from mahanavi.core.models import PublishTarget, UploadResult
        from mahanavi.video import rashi_business_anim as anim

        self.uploads: list[dict] = []
        self.rendered: list[int] = []
        self.alerts: list[str] = []
        self.playlist_syncs = 0
        self.builds = 0                                  # how often a YouTube client was built: a --plan must never need one
        run = self

        class FakeUploader:
            def __init__(self, _settings) -> None:
                pass

            def _build_service(self):
                run.builds += 1
                return MagicMock()

            def upload(self, out, seo_, privacy_status="public", *, publish_at="", language="", localizations=None):
                run.uploads.append({"privacy": privacy_status, "publish_at": publish_at, "language": language, "title": seo_.title, "localizations": localizations})
                if fail:
                    return UploadResult(target=PublishTarget.YOUTUBE, success=False, error_message=fail)
                return UploadResult(target=PublishTarget.YOUTUBE, success=True, post_url="https://www.youtube.com/watch?v=VID1", video_id="VID1")

        def render(rashi, out, **_kw):
            run.rendered.append(rashi)
            Path(out).write_bytes(b"v")

        def thumbnail(rashi, out, **_kw):
            Path(out).write_bytes(b"t")

        def no_windows(*_a, **_k):
            raise AssertionError("publishing now must not read the good-time windows")

        monkeypatch.setattr(poster, "get_settings", lambda: settings)
        monkeypatch.setattr(poster, "YouTubeShortsUploader", FakeUploader)
        monkeypatch.setattr(poster, "recent_titles", lambda _yt: list(titles))
        monkeypatch.setattr(poster, "set_thumbnail", lambda *_a, **_k: True)
        monkeypatch.setattr(poster, "post_to_blogger", lambda *_a, **_k: False)
        monkeypatch.setattr(poster, "sync_series_playlist", lambda *_a, **_k: setattr(self, "playlist_syncs", self.playlist_syncs + 1) or 0)
        monkeypatch.setattr(poster.gt, "sources", no_windows)
        monkeypatch.setattr(anim, "render", render)
        monkeypatch.setattr(anim, "thumbnail", thumbnail)
        monkeypatch.setattr("mahanavi.notifications.telegram_alert.send_telegram_alert", lambda msg, _s: self.alerts.append(msg) or True)
        settings.output_dir.mkdir(parents=True, exist_ok=True)


def test_publish_now_uploads_public_at_once_without_reading_the_windows(monkeypatch, settings: Settings, tmp_path: Path, capsys) -> None:
    run = _Run(monkeypatch, settings, tmp_path)
    assert poster.main(["--publish-now", "--rashi", "1"]) == 0
    assert run.rendered == [1] and len(run.uploads) == 1
    up = run.uploads[0]
    assert up["privacy"] == "public" and up["publish_at"] == "" and up["language"] == "te"                    # live now: no schedule, not unlisted
    assert up["title"] == seo.labels(1)[1] and up["localizations"]["en"]["title"] == seo.english_title(1)
    assert run.alerts and "is live now" in run.alerts[0] and "VID1" in run.alerts[0] and run.playlist_syncs == 1
    out = capsys.readouterr().out
    assert "Go-live: at once" in out and "VIDEO_ID=VID1" in out


def test_publish_now_plan_prints_and_stops(monkeypatch, settings: Settings, tmp_path: Path, capsys) -> None:
    run = _Run(monkeypatch, settings, tmp_path)
    assert poster.main(["--publish-now", "--rashi", "2", "--plan"]) == 0
    assert not run.uploads and not run.rendered and "Go-live: at once" in capsys.readouterr().out
    assert run.builds == 0                                                                                      # a plan never touches YouTube


@pytest.mark.parametrize("posted", ["new", "old"])
def test_publish_now_never_posts_a_rashi_that_is_already_on_the_channel(monkeypatch, settings: Settings, tmp_path: Path, posted: str, capsys) -> None:
    title = seo.labels(3)[1] if posted == "new" else f"2027 లో {seo.question_needle(3)} ఏది? | Karkataka Rasi Business"
    run = _Run(monkeypatch, settings, tmp_path, titles=[title + " | Mahanavi Spirituals"])
    assert poster.main(["--publish-now", "--rashi", "3"]) == 0
    assert not run.uploads and not run.rendered and "is already on the channel" in capsys.readouterr().out
    assert run.playlist_syncs == 1                                                                              # but its playlist is still tidied


def test_publish_now_does_not_repost_mesha(monkeypatch, settings: Settings, tmp_path: Path) -> None:
    run = _Run(monkeypatch, settings, tmp_path, titles=[seo.labels(0)[1] + " | Mahanavi Spirituals"])
    assert poster.main(["--publish-now", "--rashi", "0"]) == 0 and not run.uploads


def test_publish_now_stops_the_batch_when_the_quota_is_used_up(monkeypatch, settings: Settings, tmp_path: Path, capsys) -> None:
    for reason in poster.STOP_REASONS:
        run = _Run(monkeypatch, settings, tmp_path, fail=f"YouTube Data API upload failed: <HttpError 403 reason='{reason}'>")
        assert poster.main(["--publish-now", "--rashi", "4"]) == 2                                              # the workflow loop breaks on 2
        assert len(run.uploads) == 1 and not run.alerts
    run = _Run(monkeypatch, settings, tmp_path, fail="YouTube Data API upload failed: <HttpError 400 reason='invalidTitle'>")
    assert poster.main(["--publish-now", "--rashi", "4"]) == 1                                                  # any other failure: the loop carries on
    assert "Upload FAILED" in capsys.readouterr().err


def test_a_scheduled_run_is_unchanged_by_publish_now(monkeypatch, settings: Settings, tmp_path: Path) -> None:
    """without the flag, a forced rashi still skips the guard and the video still goes through the window logic (here: refused, no window)"""
    run = _Run(monkeypatch, settings, tmp_path)
    monkeypatch.setattr(poster.gt, "sources", lambda *_a, **_k: [])
    assert poster.main(["--public", "--rashi", "1", "--now", "2026-12-18T23:59:00+05:30"]) == 1 and not run.uploads


def test_an_already_posted_rashi_skips_cleanly_even_when_no_window_is_left(monkeypatch, settings: Settings, tmp_path: Path, capsys) -> None:
    """GitHub's backup schedule ran at 16:18 IST on 18 Dec 2026, after the day's windows had closed, and the run FAILED with "no window is left"
    for Mesha, who was long posted. An already posted rashi is a clean SKIP at any time, and the windows are not even read (_Run makes any read
    of them raise)."""
    run = _Run(monkeypatch, settings, tmp_path, titles=[seo.labels(0)[1] + " | Mahanavi Spirituals"])
    assert poster.main(["--public", "--date", "2026-12-18", "--now", "2026-12-18T16:18:00+05:30"]) == 0
    out = capsys.readouterr().out
    assert "Rashi 0:" in out and "is already on the channel" in out and "no clean window" not in out
    assert not run.uploads and not run.rendered and run.playlist_syncs == 1                                    # nothing posted, the playlist still tidied


def test_a_rashi_that_is_not_on_the_channel_still_fails_when_no_window_is_left(monkeypatch, settings: Settings, tmp_path: Path, capsys) -> None:
    run = _Run(monkeypatch, settings, tmp_path, titles=[])
    monkeypatch.setattr(poster.gt, "sources", lambda *_a, **_k: [])
    assert poster.main(["--public", "--date", "2026-12-19", "--now", "2026-12-19T23:59:00+05:30"]) == 1
    assert "No Abhijit, Amrit or Shubh/Labh window is left today" in capsys.readouterr().err
    assert not run.uploads and not run.rendered


def test_a_scheduled_plan_never_touches_youtube(monkeypatch, settings: Settings, tmp_path: Path) -> None:
    run = _Run(monkeypatch, settings, tmp_path)
    monkeypatch.setattr(poster.gt, "sources", lambda *_a, **_k: [])
    assert poster.main(["--plan", "--date", "2026-12-19", "--now", "2026-12-19T23:59:00+05:30"]) == 1       # no window left: the plan says so
    assert run.builds == 0 and not run.uploads


def test_the_workflow_loops_over_the_rashis_and_stops_on_a_quota_exit() -> None:
    import yaml

    wf = yaml.safe_load(Path(".github/workflows/post-rashi-business.yml").read_text(encoding="utf-8"))
    ins = wf[True]["workflow_dispatch"]["inputs"]
    assert ins["publish_now"]["type"] == "boolean" and ins["publish_now"]["default"] is False
    step = next(s for s in wf["jobs"]["post-rashi-business"]["steps"] if s.get("name", "").startswith("Build and schedule"))
    assert "PUBLISH_NOW" in step["env"] and "--publish-now --rashi" in step["run"] and '-eq 2' in step["run"]
    assert "schedule" in wf[True] and "publish_now" not in str(wf[True]["schedule"])                                # the daily pings never publish at once


# ---------------------------------------------------------------- the read-only check takes several ids (the 11 Shorts of 18 Dec 2026)


def _yt_for_check(videos: dict[str, str], in_playlist: list[str]):
    """A fake YouTube client for --check. `videos` maps video id -> privacy (the uploads list is newest first in that order);
    the series playlist holds `in_playlist`."""
    yt = MagicMock()

    def videos_list(**kw):
        m = MagicMock()
        m.execute.return_value = {"items": [
            {"id": i, "snippet": {"title": f"title {i}", "description": "line one\nline two", "tags": ["a"], "thumbnails": {"high": {}, "maxres": {}},
                                  "defaultLanguage": "te", "defaultAudioLanguage": "te"},
             "status": {"privacyStatus": videos[i]}, "contentDetails": {"duration": "PT14S"}, "localizations": {"en": {}, "te": {}}}
            for i in kw["id"].split(",") if i in videos]}
        return m

    def items_list(**kw):
        m = MagicMock()
        ids = list(videos) if kw["playlistId"] == "UPLOADS" else in_playlist
        m.execute.return_value = {"items": [{"snippet": {"resourceId": {"videoId": v}}} for v in ids]}
        return m

    yt.videos.return_value.list.side_effect = videos_list
    yt.playlistItems.return_value.list.side_effect = items_list
    yt.channels.return_value.list.return_value.execute.return_value = {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UPLOADS"}}}]}
    yt.playlists.return_value.list.return_value.execute.return_value = {"items": [{"id": "PLSERIES", "snippet": {"title": seo.SERIES}}]}
    return yt


def _run_check(settings: Settings, yt, ids: str) -> int:
    with patch.object(poster, "YouTubeShortsUploader") as up:
        up.return_value._build_service.return_value = yt
        return poster.check(settings, ids)


def test_check_reads_several_ids_in_one_go(settings: Settings, capsys) -> None:
    yt = _yt_for_check({"aaa": "public", "bbb": "public", "ccc": "private"}, in_playlist=["aaa", "bbb"])
    assert _run_check(settings, yt, "aaa, bbb,ccc  aaa") == 0                  # commas, spaces and a repeated id are all fine
    out = capsys.readouterr().out
    for vid in ("aaa", "bbb", "ccc"):
        assert f"== {vid} ==" in out and f"title: title {vid}" in out
    assert out.count("privacy: public") == 2 and out.count("privacy: private") == 1
    assert out.count("series playlist PLSERIES: 2 video(s), this Short IS in it, 1 time(s)") == 2
    assert out.count("this Short is NOT in it, 0 time(s)") == 1
    assert "uploads list (newest 50): this Short IS in it, at position 3" in out
    assert "summary: 3 of 3 found, 2 public, 2 in the series playlist, 0 not found" in out
    assert yt.videos.return_value.list.call_count == 1 and yt.videos.return_value.list.call_args.kwargs["id"] == "aaa,bbb,ccc"
    assert yt.channels.return_value.list.call_count == 1 and yt.playlistItems.return_value.list.call_count == 2     # the lists are read once, not per video


def test_check_fails_when_an_id_is_not_on_the_channel(settings: Settings, capsys) -> None:
    yt = _yt_for_check({"aaa": "public"}, in_playlist=["aaa"])
    assert _run_check(settings, yt, "aaa,zzz") == 1
    cap = capsys.readouterr()
    assert "zzz was not found on the channel" in cap.err
    assert "summary: 1 of 2 found, 1 public, 1 in the series playlist, 1 not found" in cap.out


def test_check_of_one_id_prints_the_lines_it_always_did(settings: Settings, capsys) -> None:
    yt = _yt_for_check({"aaa": "public"}, in_playlist=["aaa"])
    assert _run_check(settings, yt, "aaa") == 0
    out = capsys.readouterr().out
    assert "==" not in out and "summary:" not in out                            # no header and no summary for a single id
    assert out.splitlines()[0] == "title: title aaa"
    assert "language: te / audio te | duration PT14S" in out
    assert "localizations: ['en', 'te'] | thumbnails: ['high', 'maxres']" in out
    assert "uploads list (newest 50): this Short IS in it, at position 1" in out
    assert "series playlist PLSERIES: 1 video(s), this Short IS in it, 1 time(s)" in out


def test_check_without_an_id_does_nothing(settings: Settings, capsys) -> None:
    yt = _yt_for_check({"aaa": "public"}, in_playlist=[])
    assert _run_check(settings, yt, " , ") == 1
    assert "needs a video id" in capsys.readouterr().err
    yt.videos.return_value.list.assert_not_called()
