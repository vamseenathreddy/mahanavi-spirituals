"""The words that go to YouTube, Facebook and Instagram for a finished Short."""
from __future__ import annotations

import json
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
    monkeypatch.setattr(meta, "post", lambda video, caption, token, ai=False, url="", stories=False: sent.append((video.name, ai)) or 0)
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


def test_a_shorter_file_and_caption_for_facebook_only(tmp_path, monkeypatch):
    sent = []
    monkeypatch.setenv(meta.TOKEN_ENV, "k")
    monkeypatch.setattr(meta, "post", lambda video, caption, token, **k: sent.append((video.name, caption, k)) or 0)
    for name in ("meta.mp4", "facebook.mp4"):
        (tmp_path / name).write_bytes(b"1")
    spec = SPEC.with_name("rama_vamsha_post.json")
    assert post_all.main(["--spec", str(spec), "--dir", str(tmp_path), "--to", "meta", "--cover-url", "https://c/t.jpg"]) == 0
    (fb, fb_caption, fb_extra), (ig, ig_caption, ig_extra) = sent
    assert (fb, fb_extra["to"], ig, ig_extra["to"]) == ("facebook.mp4", ("facebook",), "meta.mp4", ("instagram",))
    assert ig_extra["cover"] == "https://c/t.jpg" and "cover" not in fb_extra
    assert "త్రిశంకు" in ig_caption and "త్రిశంకు స్వర్గం" not in fb_caption and "Trishanku" not in fb_caption
    for caption in (fb_caption, ig_caption):
        assert ASK in caption and "సబ్\u200cస్క్రైబ్" not in caption and "Subscribe" not in caption and not meta.BAIT.search(caption)
        assert sum(word.startswith("#") for word in caption.split()) <= meta.MAX_HASHTAGS
    assert len(brand_title(post_all.load(spec)["title"])) <= 100


def test_instagram_alone_leaves_youtube_and_facebook_alone(tmp_path, monkeypatch):
    sent = []
    monkeypatch.setenv(meta.TOKEN_ENV, "k")
    monkeypatch.setattr(meta, "post", lambda video, caption, token, **k: sent.append((video.name, k["to"])) or 0)
    monkeypatch.setattr(post_all, "youtube", lambda *a: (_ for _ in ()).throw(AssertionError("youtube")))
    (tmp_path / "meta.mp4").write_bytes(b"1")
    spec = str(SPEC.with_name("rama_vamsha_post.json"))
    assert post_all.main(["--spec", spec, "--dir", str(tmp_path), "--to", "instagram"]) == 0
    (tmp_path / "facebook.mp4").write_bytes(b"1")
    assert post_all.main(["--spec", spec, "--dir", str(tmp_path), "--to", "instagram"]) == 0
    assert sent == [("meta.mp4", ("instagram",))] * 2


def test_facebook_gets_the_whole_video_and_the_cut_only_if_refused(tmp_path, monkeypatch):
    sent, taken = [], [True]
    monkeypatch.setenv(meta.TOKEN_ENV, "k")
    monkeypatch.setattr(meta, "post", lambda video, caption, token, **k: sent.append(video.name) or 0)
    monkeypatch.setattr(meta, "post_full", lambda url, caption, token, ai=False: sent.append(url) or taken[0])
    for name in ("meta.mp4", "facebook.mp4"):
        (tmp_path / name).write_bytes(b"1")
    spec = post_all.load(SPEC.with_name("rama_vamsha_post.json")) | {"facebook_full": True}
    (tmp_path / "s.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    args = ["--spec", str(tmp_path / "s.json"), "--dir", str(tmp_path), "--to", "meta", "--meta-url", "https://c/v.mp4"]
    assert post_all.main(args) == 0 and sent == ["https://c/v.mp4", "meta.mp4"]
    sent.clear()
    taken[0] = False
    assert post_all.main(args) == 0 and sent == ["https://c/v.mp4", "facebook.mp4", "meta.mp4"]
