"""Narrated tech Short: the spec is valid, every scene kind draws, and the layout keeps to the safe area."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image

from mahanavi.video import tech_voice_short as V

SPEC = Path("content/tech_shorts/container-vs-vm.json")


def test_spec_has_no_dashes_and_known_scene_kinds() -> None:
    raw = SPEC.read_text(encoding="utf-8")
    assert "\u2014" not in raw and "\u2013" not in raw
    spec = json.loads(raw)
    assert {s["kind"] for s in spec["scenes"]} <= set(V.SCENES) | {"cta"}
    assert spec["scenes"][-1]["kind"] == "cta"
    assert 90 <= sum(len(s["say"].split()) for s in spec["scenes"]) <= 150


def test_fake_voice_render_of_stills(tmp_path: Path) -> None:
    for t in (3.0, 20.0, 50.0):
        out = V.build(SPEC, tmp_path / "x.mp4", fake=True, still=(t, tmp_path / f"s{int(t)}.jpg"), flat=True)
        im = np.asarray(Image.open(out).convert("L"))
        assert im.shape == (1920, 1080)
        assert im[1700:, :].max() < 40                 # nothing drawn under the app area (y 1700 and below)
        assert im[1000:1700, 945:].max() < 90          # nothing readable at the right edge where the Shorts buttons sit


def test_3d_layer_renders_when_the_browser_is_available(tmp_path: Path) -> None:
    import os

    import pytest

    if not (V.TOOLS / "node_modules").exists() or not os.environ.get("CHROME_BIN"):
        pytest.skip("three.js or a Chrome binary is not installed here")
    out = V.build(SPEC, tmp_path / "x.mp4", fake=True, still=(20.0, tmp_path / "s.jpg"))
    im = np.asarray(Image.open(out).convert("L"))
    assert im[380:1400, :].std() > 15                  # the 3D scene is drawn, not an empty background
    assert im[1700:, :].max() < 40
