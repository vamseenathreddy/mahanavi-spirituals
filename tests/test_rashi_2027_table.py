"""The 2027 all-rashi table Short: the months, the text, the card and the poster."""
from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pytest
import yaml
from PIL import Image, ImageDraw

from mahanavi.content import rashi_2027_table as T
from mahanavi.content import rashi_topics as rt
from mahanavi.content.branding import brand_title
from mahanavi.content.rashi_weekly import RASHIS
from mahanavi.scripts import post_rashi_2027_table_short as P
from mahanavi.video import rashi_2027_table as V


def test_twelve_rows_each_with_two_good_and_two_careful_months():
    rows = T.table()
    assert [r["name"] for r in rows] == [x[0] for x in RASHIS]
    order = {m: i for i, m in enumerate(rt.MONTH_TE)}
    for r in rows:
        for key in ("good", "care"):
            assert len(set(r[key])) == 2 and r[key] == sorted(r[key], key=order.get)
        assert not set(r["good"]) & set(r["care"])


def test_months_agree_with_the_careful_and_powerful_shorts_already_posted():
    careful = rt.careful()
    shakti = {row[0].split(". ")[1]: row[1] for row in rt.shakti().rows}
    for i, r in enumerate(T.table()):
        assert careful.rows[i][1].split("|")[0] == ", ".join(r["care"])
        assert shakti[r["name"]] == "బలమైన నెలలు: " + ", ".join(r["good"])
    assert T.leaders() == [row[0].split(". ")[1] for row in rt.shakti().rows[:3]]


def test_title_and_description():
    seo = T.build_seo()
    cap = seo.full_caption()
    assert T.NEEDLE in seo.title and len(brand_title(seo.title)) <= 100
    assert 1500 < len(cap) < 4400
    assert "http" not in cap and "\u2014" not in cap and "\u2013" not in cap
    assert "తరచూ అడిగే ప్రశ్నలు" in cap and "Rashis covered:" in cap and T.WORD[1] in cap
    for r in T.table():
        assert r["name"] in cap and ", ".join(r["good"]) in cap
    assert set(T.localizations()) == {"en"} and len(T.localizations()["en"]["title"]) <= 100


def test_month_cells_are_large_and_fit():
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    assert V.month_size(d, T.table()) >= 38


@pytest.fixture(scope="module")
def scene():
    return V.TableScene()


def test_the_loop_has_no_seam(scene):
    a = scene.frame_arr(0.0).astype(np.int16)
    assert np.array_equal(a, scene.frame_arr(scene.seconds).astype(np.int16))
    step = np.abs(a - scene.frame_arr(1 / 24).astype(np.int16)).mean()
    last = np.abs(a - scene.frame_arr(scene.seconds - 1 / 24).astype(np.int16)).mean()
    assert last < step * 2 + 0.05


def test_something_moves_but_the_text_stays(scene):
    a, b = scene.frame_arr(0.0).astype(np.int16), scene.frame_arr(5.0).astype(np.int16)
    assert np.abs(a - b).sum() > 0
    solid = scene.keep[..., 0] == 0                       # fully opaque text pixels
    assert solid.sum() > 5000 and np.abs(a - b)[solid].max() <= 2


def test_a_past_time_uploads_nothing(monkeypatch, capsys):
    monkeypatch.setattr(P, "get_settings", lambda: SimpleNamespace(timezone="Asia/Kolkata"))
    monkeypatch.setattr(P, "YouTubeShortsUploader", lambda *_a: pytest.fail("no upload for a past time"))
    assert P.main(["--public", "--at", "06:00", "--date", "2026-12-23", "--now", "2026-12-23T08:00:00+05:30"]) == 1
    assert "too close or already past" in capsys.readouterr().err


def test_already_posted_is_skipped(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(P, "get_settings", lambda: SimpleNamespace(timezone="Asia/Kolkata", output_dir=tmp_path, youtube_token_file=tmp_path / "t.json"))
    monkeypatch.setattr(P, "YouTubeShortsUploader", lambda _s: SimpleNamespace(_build_service=lambda: object()))
    monkeypatch.setattr(P, "recent_titles", lambda _yt: [brand_title(T.TITLE)])
    assert P.main(["--public"]) == 0
    assert "already on the channel" in capsys.readouterr().out and not list(tmp_path.glob("*.mp4"))


def test_workflow_is_dispatch_only():
    d = yaml.safe_load(open(".github/workflows/post-rashi-2027-table.yml", encoding="utf-8"))
    assert set(d[True]["workflow_dispatch"]["inputs"]) == {"public", "at", "date", "dry_run", "sync", "check"}
    assert set(d[True]) == {"workflow_dispatch"}
