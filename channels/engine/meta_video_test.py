"""A check that shows nothing to anyone: can the Page take a video longer than 90 seconds, with the AI label?

It uploads one video UNPUBLISHED, tries to switch on the label on its post, then deletes it again.

    python3 -m channels.engine.meta_video_test <public address of an mp4>
"""
from __future__ import annotations

import json
import os
import sys
import time

from channels.engine import meta


def main(argv: list[str] | None = None) -> int:
    url = (argv or sys.argv[1:])[0]
    where = meta.targets(os.environ[meta.TOKEN_ENV].strip())
    page, token = where["page"], where["token"]
    made = meta.call("POST", f"https://graph-video.facebook.com/{meta.VERSION}/{page}/videos", token,
                     {"file_url": url, "description": "test upload, not published", "published": "false"},
                     timeout=600)
    video = made.get("id")
    print("uploaded unpublished video:", bool(video))
    info: dict = {}
    try:
        for _ in range(20):
            info = meta.get(video, token, fields="status,published,post_id,length")
            state = (info.get("status") or {}).get("video_status")
            print("state:", state, "published:", info.get("published"), "length:", info.get("length"),
                  "post id:", bool(info.get("post_id")))
            if state in ("ready", "error"):
                break
            time.sleep(15)
        post = info.get("post_id")
        tries = [("page_post", f"{page}_{post}"), ("post", post)] if post else []
        for name, target in [*tries, ("video", video)]:
            try:
                answer = meta.call("POST", f"https://graph.facebook.com/v27.0/{target}", token,
                                   {"is_ai_generated": "true"})
                print(f"AI label through the {name}:", json.dumps(answer)[:200])
                if answer.get("success"):
                    break
            except meta.MetaError as err:
                print(f"AI label through the {name} failed: {err}")
    finally:
        try:
            print("test video deleted:", meta.call("DELETE", f"{meta.GRAPH}/{video}", token).get("success"))
        except meta.MetaError as err:
            print(f"::warning::the test video (unpublished) could not be deleted: {err}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
