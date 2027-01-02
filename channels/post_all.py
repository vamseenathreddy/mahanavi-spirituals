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
# Optional: a shorter cut for Facebook, whose Reels upload stops at 90 seconds. Without it Facebook gets META_FILE.
# With "facebook_full" in the spec Facebook gets the whole META_FILE as a Page video, and the cut only if refused.
FACEBOOK_FILE = "facebook.mp4"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_seo(spec: dict) -> LuckSeo:
    return LuckSeo(title=spec["title"], description="\n".join(spec["description"]),
                   hashtags=list(spec["hashtags"]), extra_tags=list(spec["tags"]))


def caption_for(spec: dict, app: str = "") -> str:
    """The Facebook and Instagram caption. A spec may carry "facebook_description" when its cut shows less, and
    "facebook_title" or "instagram_title" when each app gets its own first line."""
    seo = build_seo(spec)
    words = spec.get(f"{app}_description")
    return meta.social_caption(spec.get(f"{app}_title") or seo.title, "\n".join(words) if words else seo.description, tags=tuple(spec["meta_tags"]))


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
    ap.add_argument("--to", default="all", choices=("all", "youtube", "meta", "instagram", "facebook"))
    ap.add_argument("--meta-url", default="", help="public address of meta.mp4, for Instagram if the upload is refused")
    ap.add_argument("--cover-url", default="", help="public address of a JPEG to use as the Instagram cover")
    ap.add_argument("--dry-run", action="store_true", help="print what would be posted, post nothing")
    a = ap.parse_args(argv)

    spec = load(a.spec)
    seo, caption, ai = build_seo(spec), caption_for(spec, "instagram"), bool(spec.get("ai_voice"))
    split = (a.dir / FACEBOOK_FILE).is_file()  # Facebook has its own, shorter file
    needs = {"all": (YOUTUBE_FILE, META_FILE), "youtube": (YOUTUBE_FILE,)}.get(a.to, (META_FILE,))
    missing = [n for n in needs if not (a.dir / n).is_file()]
    if a.dry_run:
        print(f"--- YouTube title ---\n{seo.title}\n--- YouTube description ---\n{seo.full_caption()}\n"
              f"--- Facebook and Instagram caption ({len(caption)}) ---\n{caption}\n"
              + (f"--- Facebook caption ({len(caption_for(spec, 'facebook'))}) ---\n{caption_for(spec, 'facebook')}\n"
                 f"Facebook gets {FACEBOOK_FILE}, Instagram {META_FILE}.\n" if split else "") +
              f"--- YouTube first comment ---\n{spec.get('comment') or '(none)'}\n"
              f"Meta AI label: {'on' if ai else 'off'}. Missing files: {', '.join(missing) or 'none'}.\n"
              "Dry run: nothing was posted.")
        return 0
    if missing:
        print(f"::error::missing files: {', '.join(missing)}")
        return 1
    ok = True
    if a.to in ("all", "youtube"):
        try:
            ok = youtube(spec, a.dir / YOUTUBE_FILE, a.dir / THUMB_FILE)
        except Exception as exc:  # noqa: BLE001  Facebook and Instagram must still get their turn
            print(f"::error::youtube failed: {type(exc).__name__}: {str(exc)[:200]}")
            ok = False
    if a.to != "youtube":
        token = os.environ.get(meta.TOKEN_ENV, "").strip()
        extra = {"cover": a.cover_url} if a.cover_url else {}
        only = {"to": (a.to,)} if a.to in ("instagram", "facebook") else {}
        # Set by the queues while Facebook is refusing posts: Instagram goes, Facebook waits.
        skip_fb = bool(os.environ.get("SKIP_FACEBOOK")) and a.to != "facebook"
        if skip_fb:
            only = {"to": ("instagram",)}
        # A spec with its own cover picture: Facebook is given the file, Instagram the address in --cover-url.
        pic = {"thumb": a.dir / THUMB_FILE} if spec.get("cover") and (a.dir / THUMB_FILE).is_file() else {}
        if not token:
            print(f"::error::{meta.TOKEN_ENV} is not set")
            ok = False
        elif split:
            failed = 0
            if a.to != "instagram" and not skip_fb:
                words = caption_for(spec, "facebook")
                # The whole video first where the spec allows it: the shorter cut is for when that is refused.
                whole = bool(spec.get("facebook_full") and a.meta_url) and meta.post_full(a.meta_url, words, token, ai=ai, **pic)
                if not whole:
                    failed = meta.post(a.dir / FACEBOOK_FILE, words, token, to=("facebook",), ai=ai, stories=True, **pic)
            if a.to != "facebook":
                failed += meta.post(a.dir / META_FILE, caption, token, to=("instagram",), ai=ai, url=a.meta_url, stories=True, **extra)
            ok = ok and not failed
        elif meta.post(a.dir / META_FILE, caption, token, ai=ai, url=a.meta_url, stories=True, **only, **extra, **pic):
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
