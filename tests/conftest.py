from __future__ import annotations

from pathlib import Path

import pytest

from mahanavi.database.db import DatabaseManager
from mahanavi.database.repositories import ImageHistoryRepository


@pytest.fixture
def tmp_db(tmp_path: Path) -> DatabaseManager:
    return DatabaseManager(tmp_path / "test.db")


@pytest.fixture
def image_history_repo(tmp_db: DatabaseManager) -> ImageHistoryRepository:
    return ImageHistoryRepository(tmp_db)


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _isolated_post_ledger(tmp_path, monkeypatch):
    """Tests must never read or write the real duplicate ledger under data/."""
    from mahanavi.publishers import post_ledger
    monkeypatch.setattr(post_ledger, "DATA_DIR", tmp_path / "ledger")

import os

os.environ.setdefault("POST_JITTER", "off")   # no random pause before uploads in tests


@pytest.fixture(autouse=True)
def no_facebook_pause(monkeypatch, tmp_path):
    """The owner's pause file is about the real Page, not about the tests."""
    from channels.engine import meta

    monkeypatch.setattr(meta, "PAUSE_FILE", tmp_path / "no_pause.txt")
