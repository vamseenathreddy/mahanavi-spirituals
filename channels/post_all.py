"""Posts one finished Short that the owner has seen: YouTube first, then the Facebook Page and Instagram
(owner 2026-12-24). Dispatch only; nothing is rendered here.

The words come from a JSON spec and the video files are the exact ones on a media branch. YouTube gets its own
file (it may ask to subscribe); Facebook and Instagram get theirs (follow only). With "ai_voice" in the spec,
Meta's "AI info" label is switched on, which its rules require for a realistic AI voice.

    python3 -m channels.post_all --spec s.json --dir files --dry-run     print the title, description and caption
    python3 -m channels.post_all --spec s.json --dir files               post to all three
    python3 -m channels.post_all --spec s.json --dir files --to meta     only Facebook and Instagram (partial run)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from channels.engine import meta
from mahanavi.content.rashi_luck import LuckSeo

YOUTUBE_FILE, META_FILE, THUMB_FILE = "youtube.mp4", "meta.mp4", "thumb.jpg"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_seo(spec: dict) -> LuckSeo:
    return LuckSeo(title=spec["title"], description="\n".join(spec["description"]),
                   hashtags=list(spec["hashtags"]), extra_tags=list(spec["tags"]))


def caption_for(spec: dict) -> str:
    seo = build_seo(spec)
    return meta.social_caption(seo.title, seo.description, tags=tuple(spec["meta_tags"]))


def youtube(spec: dict, video: Path, thumb: Path) -> bool:
    from channels.engine import upload
    from mahanavi.config import get_settings
    from mahanavi.content import card_text
    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.publishers.recent_titles import is_posted, recent_titles
    from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
    from mahanavi.scripts.post_rashi_topics_short import set_thumbnail

    settings, seo = get_settings(), build_seo(spec)
    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()
    try:
        post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
        posted = is_posted(recent_titles(yt), spec["needle"])
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        posted = True
    if posted:
        print("youtube: already on the channel, skipped")
        return True
    card_text.LAST.clear()  # nothing was drawn in this run, so nothing is added to the description
    res = uploader.upload(video, seo, privacy_status="public", language="te", localizations=spec.get("localizations"))
    if not res.success:
        print(f"::error::youtube failed: {(res.error_message or '')[:300]}")
        return False
    print(f"youtube: posted https://youtube.com/shorts/{res.video_id}")
    if thumb.is_file():
        set_thumbnail(yt, res.video_id, thumb)
    if spec.get("playlist"):
        try:
            pid = upload.find_or_create_playlist(yt, *spec["playlist"], "te")
            print(f"playlist: {'added' if uploader.add_to_playlist(res.video_id, pid) else 'not added'}")
        except Exception as exc:  # noqa: BLE001  the Short is already up
            print(f"Note: playlist skipped ({type(exc).__name__}).")
    if spec.get("comment"):  # a first comment from the channel, to start the talk
        print(f"comment: {'posted' if uploader.post_comment(res.video_id, spec['comment']) else 'not posted'}")
    try:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Short is posted: https://youtube.com/shorts/{res.video_id}", settings)
    except Exception as exc:  # noqa: BLE001
        print(f"Note: Telegram alert skipped ({type(exc).__name__}).")
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True, type=Path)
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--to", default="all", choices=("all", "youtube", "meta"))
    ap.add_argument("--meta-url", default="", help="public address of meta.mp4, for Instagram if the upload is refused")
    ap.add_argument("--dry-run", action="store_true", help="print what would be posted, post nothing")
    a = ap.parse_args(argv)

    spec = load(a.spec)
    seo, caption, ai = build_seo(spec), caption_for(spec), bool(spec.get("ai_voice"))
    missing = [n for n, to in ((YOUTUBE_FILE, "youtube"), (META_FILE, "meta")) if a.to in ("all", to) and not (a.dir / n).is_file()]
    if a.dry_run:
        print(f"--- YouTube title ---\n{seo.title}\n--- YouTube description ---\n{seo.full_caption()}\n"
              f"--- Facebook and Instagram caption ({len(caption)}) ---\n{caption}\n"
              f"--- YouTube first comment ---\n{spec.get('comment') or '(none)'}\n"
              f"Meta AI label: {'on' if ai else 'off'}. Missing files: {', '.join(missing) or 'none'}.\n"
              "Dry run: nothing was posted.")
        return 0
    if missing:
        print(f"::error::missing files: {', '.join(missing)}")
        return 1
    ok = True
    if a.to != "meta":
        try:
            ok = youtube(spec, a.dir / YOUTUBE_FILE, a.dir / THUMB_FILE)
        except Exception as exc:  # noqa: BLE001  Facebook and Instagram must still get their turn
            print(f"::error::youtube failed: {type(exc).__name__}: {str(exc)[:200]}")
            ok = False
    if a.to != "youtube":
        token = os.environ.get(meta.TOKEN_ENV, "").strip()
        if not token:
            print(f"::error::{meta.TOKEN_ENV} is not set")
            ok = False
        elif meta.post(a.dir / META_FILE, caption, token, ai=ai, url=a.meta_url):
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
