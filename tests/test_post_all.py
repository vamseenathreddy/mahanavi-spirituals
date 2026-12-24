"""The words that go to YouTube, Facebook and Instagram for a finished Short."""
from __future__ import annotations

from pathlib import Path

from channels import post_all
from channels.engine import meta
from channels.engine.reels import ASK
from mahanavi.content.branding import brand_title

SPEC = Path(__file__).resolve().parents[1] / "channels" / "stories" / "mesha_2027_post.json"


def test_youtube_asks_to_subscribe_and_meta_only_to_follow():
    spec = post_all.load(SPEC)
    seo, caption = post_all.build_seo(spec), post_all.caption_for(spec)
    assert "సబ్\u200cస్క్రైబ్ చేయండి" in seo.description
    assert "సబ్\u200cస్క్రైబ్" not in caption and "Subscribe" not in caption
    assert ASK in caption and caption.split("\n")[0] == spec["title"]
    assert "మార్చి, ఏప్రిల్, మే, డిసెంబర్" in caption
    assert not meta.BAIT.search(caption)
    assert sum(word.startswith("#") for word in caption.split()) <= meta.MAX_HASHTAGS
    assert len(spec["title"]) + len(" | Mahanavi Spirituals") <= 100 and spec["needle"] in spec["title"]


def test_dry_run_posts_nothing(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(meta, "post", lambda *a, **k: (_ for _ in ()).throw(AssertionError("posted")))
    assert post_all.main(["--spec", str(SPEC), "--dir", str(tmp_path), "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "Meta AI label: on" in out and "youtube.mp4, meta.mp4" in out


def test_meta_gets_the_label_and_its_own_file(tmp_path, monkeypatch):
    sent = []
    monkeypatch.setenv(meta.TOKEN_ENV, "k")
    monkeypatch.setattr(meta, "post", lambda video, caption, token, ai=False, url="": sent.append((video.name, ai)) or 0)
    (tmp_path / "meta.mp4").write_bytes(b"1")
    assert post_all.main(["--spec", str(SPEC), "--dir", str(tmp_path), "--to", "meta"]) == 0
    assert sent == [("meta.mp4", True)]


def test_the_squirrel_story_words_fit_each_app():
    spec = post_all.load(SPEC.with_name("squirrel_rama_post.json"))
    caption = post_all.caption_for(spec)
    assert "సబ్\u200cస్క్రైబ్" not in caption and "subscribe" not in caption.lower()
    assert ASK in caption and not meta.BAIT.search(caption)
    assert sum(word.startswith("#") for word in caption.split()) <= meta.MAX_HASHTAGS
    assert len(brand_title(spec["title"])) <= 100 and spec["needle"] in spec["title"]
