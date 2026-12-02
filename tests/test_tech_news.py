import json

import pytest

from mahanavi.content import tech_bank
from mahanavi.scripts import post_tech_short


def test_news_card_loads_and_builds_metadata(tmp_path, monkeypatch):
    f = tech_bank.Path if hasattr(tech_bank, "Path") else None  # noqa: F841
    from pathlib import Path
    d = Path(tech_bank.__file__).resolve().parents[3] / "content" / "tech_news"
    d.mkdir(parents=True, exist_ok=True)
    p = d / "2099-02-02.json"
    p.write_text(json.dumps({"category": "Docker", "hook": "Hook", "code": ["docker ps"], "points": ["a", "b"], "take": "t", "source": "Outlet"}))
    try:
        card, source = tech_bank.news_card("2099-02-02")
        title, desc, _ = post_tech_short.metadata(card, source)
        assert source == "Outlet" and "Source: Outlet" in desc and title.startswith("Hook |")
    finally:
        p.unlink()
    assert tech_bank.news_card("2099-02-03") is None


def test_news_card_rejects_oversized(tmp_path):
    from pathlib import Path
    d = Path(tech_bank.__file__).resolve().parents[3] / "content" / "tech_news"
    p = d / "2099-02-04.json"
    p.write_text(json.dumps({"category": "Docker", "hook": "x" * 80, "code": [], "points": ["a"], "take": "t"}))
    try:
        with pytest.raises(ValueError):
            tech_bank.news_card("2099-02-04")
    finally:
        p.unlink()
