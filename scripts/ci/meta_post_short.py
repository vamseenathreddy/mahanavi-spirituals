"""Render one Mahanavi Short for Reels and put it on the Facebook Page and Instagram (manual runs).

    python scripts/ci/meta_post_short.py --short rashi-table-2027 --dry-run     render and print the caption, post nothing
    python scripts/ci/meta_post_short.py --short rashi-table-2027               post to both

The video uses the card's Reels layout (nothing under Instagram's and Facebook's
buttons or caption, nothing lost in the feed crop). YouTube is not touched.
"""
from __future__ import annotations

import argparse
import importlib
import os
import sys

from channels.engine import meta, reels
from mahanavi.config import get_settings

# name: (content module with build_seo(), card module with reels_words() and render(out, reels=True), hashtags)
SHORTS = {
    "rashi-table-2027": (
        "mahanavi.content.rashi_2027_table",
        "mahanavi.video.rashi_2027_table",
        ("#RasiPhalalu2027", "#RasiPhalalu", "#రాశిఫలాలు", "#Telugu", "#MahanaviSpirituals"),
    ),
}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--short", required=True, choices=sorted(SHORTS))
    ap.add_argument("--to", default="both", choices=("both", "facebook", "instagram"))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    content, card, tags = SHORTS[a.short]
    seo = importlib.import_module(content).build_seo()
    caption = meta.social_caption(seo.title, seo.description, tags=tags)
    screen = importlib.import_module(card)
    hidden = reels.covered(screen.reels_words())
    if hidden:
        print("::error::nothing posted, Instagram or Facebook would hide words: " + "; ".join(hidden))
        return 1
    video = get_settings().output_dir / f"{a.short}_reels.mp4"
    screen.render(video, reels=True)
    print(f"Rendered {video} ({video.stat().st_size} bytes)")
    print(f"--- caption ({len(caption)} characters) ---\n{caption}\n--- end of caption ---")
    if a.dry_run:
        print("Dry run: nothing was posted.")
        return 0
    token = os.environ.get(meta.TOKEN_ENV, "").strip()
    if not token:
        print(f"::error::{meta.TOKEN_ENV} is not set")
        return 1
    to = ("facebook", "instagram") if a.to == "both" else (a.to,)
    return 1 if meta.post(video, caption, token, to=to, stories=True) else 0


if __name__ == "__main__":
    sys.exit(main())
