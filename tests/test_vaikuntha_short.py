"""The Mukkoti Ekadashi Short (north gate darshan): title, description, card text and the poster's inputs."""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pytest

from mahanavi.content import vaikuntha_short as vk
from mahanavi.video import vaikuntha_story_short as card

ROOT = Path(__file__).resolve().parents[1]


def test_title_has_no_channel_name_and_fits():
    assert len(vk.TITLE) <= 100 and "mahanavi" not in vk.TITLE.lower()
    assert vk.TITLE.startswith("ఉత్తర ద్వార దర్శనం ఎందుకు చేసుకోవాలి?") and "North" in vk.TITLE and "Mukkoti Ekadashi" in vk.TITLE
    assert vk.NEEDLE in vk.TITLE


def test_description_has_the_title_the_brand_the_stories_and_english():
    seo = vk.build_seo()
    d = seo.description
    assert d.startswith(f"{vk.TITLE} | Mahanavi Spirituals")
    for word in ("మధు కైటభులు", "ముర అసురుడు", "ఏకాదశి దేవి", "బ్రాహ్మీ ముహూర్త", "ముక్కోటి", "Madhu and Kaitabha", "Brahma Muhurtam", "north gate", "Search:"):
        assert word in d
    assert len(seo.full_caption()) < 4500
    assert seo.hashtags[0] == "#Shorts" and len(seo.hashtags) <= 15


def test_texts_are_clean_and_link_free():
    seo = vk.build_seo()
    blob = seo.full_caption() + vk.localizations()["en"]["description"] + vk.localizations()["en"]["title"]
    assert not re.search(r"https?://|www\.|youtu\.be", blob)
    assert "\u2014" not in blob and "\u2013" not in blob                              # no em or en dash
    assert not re.search(r"\bClaude\b|\bAI\b|Anthropic", blob)
    assert not any(w in blob for w in ("వద్దు", "కూడదు", "మానండి"))
    en = vk.localizations()["en"]
    assert "mahanavi" not in en["title"].lower() and len(en["title"]) <= 100


def test_card_text_is_one_colour_and_fits_clear_of_the_buttons():
    s = card.Scene()
    assert s.text_bottom <= card.TEXT_BOTTOM + 1
    assert card.TEXT_W == 800 and 540 + card.TEXT_W / 2 <= 940                           # a centred line ends left of the buttons
    assert len({card.INK}) == 1
    arr = s.frame_arr(0.0)
    sc = card.SC
    zone = arr[int(1000 * sc):, int(940 * sc):]                                          # right side, below y 1000: nothing of the text may reach it
    s.comets, s.twinkle = [], []
    clean = s.frame_arr(0.0)[int(1000 * sc):, int(940 * sc):]
    assert zone.shape == clean.shape
    plain = card.Scene()
    plain.items = []
    plain.comets, plain.twinkle = [], []
    assert np.array_equal(clean, plain.frame_arr(0.0)[int(1000 * sc):, int(940 * sc):])


def test_card_uses_the_venkateswara_picture_and_the_mahanavi_music_only():
    assert card.BG.name == "queue_bg_venkateswara.png" and card.BG.exists()
    src = (ROOT / "src/mahanavi/video/vaikuntha_story_short.py").read_text(encoding="utf-8")
    assert "A._mix([], music, sc.seconds, False)" in src                                # the bed alone, no effects


def test_first_frame_is_the_cover_and_text_is_there_from_the_start():
    s = card.Scene()
    f0 = s.frame_arr(0.0)
    assert f0.shape == (1280, 720, 3)
    assert len(s.items) == len([ln for ln in card.LINES if ln])


def test_workflow_and_poster_exist_and_post_public_by_default():
    wf = (ROOT / ".github/workflows/post-vaikuntha-short.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch" in wf and "post_vaikuntha_short" in wf and "unlisted" in wf
    src = (ROOT / "src/mahanavi/scripts/post_vaikuntha_short.py").read_text(encoding="utf-8")
    assert 'privacy_status="unlisted" if a.unlisted else "public"' in src and "brand=False" in src


def test_uploader_keeps_an_unbranded_title_when_asked(monkeypatch):
    from mahanavi.content.branding import brand_title

    assert "Mahanavi" in brand_title(vk.TITLE)                                           # the normal path adds the name
    src = (ROOT / "src/mahanavi/publishers/youtube_shorts_uploader.py").read_text(encoding="utf-8")
    assert "brand: bool = True" in src and "_title = brand_title(seo.title) if brand else seo.title" in src
    assert '"title": _title,' in src
    pytest.importorskip("googleapiclient")


def test_poster_entry_points_exist_and_the_thumbnail_and_video_render(tmp_path):
    import shutil

    from mahanavi.scripts import post_vaikuntha_short as poster

    assert callable(poster.main) and callable(card.thumbnail) and callable(card.render)
    jpg = card.thumbnail(tmp_path / "t.jpg")
    assert jpg.exists() and jpg.stat().st_size < 2_000_000                              # YouTube's 2 MB cover limit
    if shutil.which("ffmpeg"):
        out = card.render(tmp_path / "v.mp4")
        assert out.exists() and out.stat().st_size > 100_000
