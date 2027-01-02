"""Remove one Facebook video and one Instagram post of the Page (owner asked, 2 Jan 2027).

    python3 scripts/ci/remove_meta_post.py --facebook VIDEO_ID --instagram SHORTCODE
Prints results only; never a token.
"""
from __future__ import annotations

import argparse
import os
import sys

from channels.engine import meta


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--facebook", default="")
    ap.add_argument("--instagram", default="", help="the code in instagram.com/reel/CODE/")
    a = ap.parse_args()
    where = meta.targets(os.environ[meta.TOKEN_ENV].strip())
    token, failed = where["token"], 0
    if a.facebook:
        try:
            meta.call("DELETE", f"{meta.GRAPH}/{a.facebook}", token)
            print("facebook: removed")
        except meta.MetaError as err:
            failed += 1
            print(f"::error::facebook not removed: {err}")
    if a.instagram:
        try:
            rows = meta.get(f"{where['instagram']}/media", token, fields="id,permalink", limit=50).get("data", [])
            ids = [r["id"] for r in rows if f"/{a.instagram}/" in r.get("permalink", "")]
            if not ids:
                print("instagram: not among the newest posts (already gone?)")
            else:
                meta.call("DELETE", f"{meta.GRAPH}/{ids[0]}", token)
                print("instagram: removed")
        except meta.MetaError as err:
            failed += 1
            print(f"::error::instagram not removed: {err}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
