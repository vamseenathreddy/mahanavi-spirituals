"""The daily covers: every kind draws, and Facebook is given the picture without ever failing a post."""
from __future__ import annotations

import datetime as dt

from PIL import Image

from channels.engine import meta
from channels.stories.daily import cover


def test_every_kind_draws_a_full_size_cover(tmp_path):
    still = tmp_path / "still.png"
    Image.new("RGB", (1080, 1920), (90, 60, 30)).save(still)
    for kind in cover.WORDS:
        out = cover.make(kind, dt.date(2026, 12, 28), tmp_path / f"{kind}.jpg", frame=still if kind == "gita" else None)
        assert Image.open(out).size == (1080, 1920) and out.stat().st_size < 2_000_000


def test_a_refused_facebook_cover_is_only_reported(tmp_path):
    picture = tmp_path / "c.jpg"
    picture.write_bytes(b"jpg")
    said, sent = [], {}

    def refused(method, url, token, params=None, body=None, headers=None, timeout=60):
        sent.update(url=url, body=body)
        raise meta.MetaError("HTTP 400 no")

    meta.facebook_cover("v9", picture, "p", refused, said.append)
    assert sent["url"].endswith("/v9/thumbnails") and b"jpg" in sent["body"] and "::warning::" in said[0]
