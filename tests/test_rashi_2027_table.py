"""The 2027 all-rashi table Short: the months, the text, the card and the poster."""
from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pytest
import yaml
from PIL import Image, ImageDraw

from mahanavi.content import card_text
from mahanavi.content import rashi_2027_table as T
from mahanavi.content import rashi_topics as rt
from mahanavi.content.branding import brand_tags, brand_title
from mahanavi.content.links import strip_links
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
    final = strip_links(seo.description + "\n\n" + " ".join(seo.hashtags))          # what the uploader sends
    assert T.NEEDLE in seo.title and len(brand_title(seo.title)) <= 100 and brand_title(seo.title).endswith("Mahanavi Spirituals")
    assert len(final.encode()) <= 4900                                                # YouTube counts bytes, limit 5000
    assert "http" not in final and "\u2014" not in final and "\u2013" not in final
    assert final.startswith("2027 రాశి ఫలాలు (Rasi Phalalu 2027)")
    for r, line in zip(T.table(), T.rows_text()):
        assert line in final and rt.TRANSLIT[r["rashi"]] in line and ", ".join(r["good"]) in line
    assert "రాశి ఫలాలు" in seo.title and "Rasi Phalalu 2027" in seo.title
    tags = brand_tags([h.lstrip("#") for h in seo.hashtags] + seo.extra_tags)
    assert "rasi phalalu 2027" in tags and "2027 రాశి ఫలాలు" in tags
    assert set(T.localizations()) == {"en"} and len(brand_title(T.TITLE_EN)) <= 100


def test_comment_carries_the_card():
    text = T.comment_text()
    assert all(line in text for line in T.rows_text()) and "కామెంట్" in text and "\u2014" not in text


def test_month_cells_are_big_and_stay_clear_of_the_buttons():
    rows = T.table()
    col = V.columns(rows)
    size = col["size"]
    assert size >= 54                                                    # owner 2026-12-23: as big as possible
    for r in rows:
        name_end = V.NAME_X + V.text_width(r["name"], size + 4)
        good = V.text_width(V.cell_text(r["good"]), size, 800)
        care = V.text_width(V.cell_text(r["care"]), size, 800)
        assert name_end < col["good"] - good / 2
        assert col["good"] + good / 2 < col["care"] - care / 2
        assert col["care"] + care / 2 <= V.RIGHT + 0.5
    assert V.RIGHT <= 940 and V.CTA_Y + 56 <= 1650                       # right of this are the Shorts buttons, below it the title bar


def test_short_month_names_are_only_on_the_card():
    assert V.cell_text(["సెప్టెంబర్", "డిసెంబర్"]) == "సెప్టెం, డిసెం"
    assert "సెప్టెంబర్" in T.build_seo().description and "సెప్టెం," not in T.build_seo().description and "మంచి మాట" not in T.build_seo().description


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


def test_the_cards_drawn_text_is_not_added_to_the_description(monkeypatch, tmp_path):
    seen = {}

    class Uploader:
        def __init__(self, _settings):
            pass

        def _build_service(self):
            return object()

        def upload(self, _video, seo, **kw):
            seen["drawn"], seen["kw"] = list(card_text.LAST), kw
            return SimpleNamespace(success=True, video_id="vid1", post_url="u", error_message="")

        def post_comment(self, _vid, text):
            seen["comment"] = text
            return True

    def thumb(out, **_kw):
        card_text.LAST[:] = ["మేషం జూలై, ఆగస్టు"]
        return out

    monkeypatch.setattr(P, "get_settings", lambda: SimpleNamespace(timezone="Asia/Kolkata", output_dir=tmp_path, youtube_token_file=tmp_path / "t.json"))
    monkeypatch.setattr(P, "YouTubeShortsUploader", Uploader)
    monkeypatch.setattr(P, "recent_titles", lambda _yt: [])
    monkeypatch.setattr(P, "set_thumbnail", lambda *a: None)
    monkeypatch.setattr(P, "post_to_blogger", lambda *a, **k: False)
    monkeypatch.setattr(P, "add_to_2027_playlist", lambda *a, **k: True)
    monkeypatch.setattr(V, "render", lambda out, **k: out)
    monkeypatch.setattr(V, "thumbnail", thumb)
    monkeypatch.setattr("mahanavi.notifications.telegram_alert.send_telegram_alert", lambda *a, **k: None)
    assert P.main(["--public"]) == 0
    assert seen["drawn"] == [] and seen["kw"]["privacy_status"] == "public" and seen["comment"] == T.comment_text()


def test_workflow_is_dispatch_only():
    d = yaml.safe_load(open(".github/workflows/post-rashi-2027-table.yml", encoding="utf-8"))
    assert set(d[True]["workflow_dispatch"]["inputs"]) == {"public", "at", "date", "dry_run", "sync", "check"}
    assert set(d[True]) == {"workflow_dispatch"}


def test_reels_layout_keeps_words_clear_of_instagram_and_facebook_buttons():
    import numpy as np

    alpha = np.asarray(V.text_layer(V.REELS))[..., 3]
    ys, xs = np.nonzero(alpha >= 200)                       # the letters; panels and shadows are fainter
    assert ys.min() >= 285 and ys.max() <= 1500             # below the feed crop and header, above the caption
    assert xs.min() >= 34 and xs[ys > 900].max() <= 950     # left of the buttons column
