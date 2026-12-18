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
