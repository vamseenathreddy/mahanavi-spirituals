"""Render one Mahanavi Short and put it on the Facebook Page and Instagram (manual runs).

    python scripts/ci/meta_post_short.py --short rashi-table-2027 --dry-run     render and print the caption, post nothing
    python scripts/ci/meta_post_short.py --short rashi-table-2027               post to both

The Short is rendered by its own posting script in --dry-run mode, so YouTube is
not touched.
"""
from __future__ import annotations

import argparse
import importlib
import os
import sys

from channels.engine import meta
from mahanavi.config import get_settings

# name: (posting script, content module with build_seo(), video it renders, hashtags)
SHORTS = {
    "rashi-table-2027": (
        "mahanavi.scripts.post_rashi_2027_table_short",
        "mahanavi.content.rashi_2027_table",
        "rashi_2027_table.mp4",
        ("#RasiPhalalu2027", "#RasiPhalalu", "#Telugu", "#MahanaviSpirituals"),
    ),
}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--short", required=True, choices=sorted(SHORTS))
    ap.add_argument("--to", default="both", choices=("both", "facebook", "instagram"))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    script, content, filename, tags = SHORTS[a.short]
    if importlib.import_module(script).main(["--dry-run"]):
        return 1
    seo = importlib.import_module(content).build_seo()
    caption = meta.social_caption(seo.title, seo.description, tags=tags)
    video = get_settings().output_dir / filename
    print(f"--- caption ({len(caption)} characters) ---\n{caption}\n--- end of caption ---")
    if a.dry_run:
        print("Dry run: nothing was posted.")
        return 0
    token = os.environ.get(meta.TOKEN_ENV, "").strip()
    if not token:
        print(f"::error::{meta.TOKEN_ENV} is not set")
        return 1
    to = ("facebook", "instagram") if a.to == "both" else (a.to,)
    return 1 if meta.post(video, caption, token, to=to) else 0


if __name__ == "__main__":
    sys.exit(main())
