"""Posts the Mukkoti Ekadashi Short "ఉత్తర ద్వార దర్శనం ఎందుకు చేసుకోవాలి?" PUBLIC, right away (owner 2026-12-20 06:31: "Perfect now post this immediately").

Card and texts: video/vaikuntha_story_short.py (the owner's picture with Lord Venkateswara in the gateway, slow comets, music bed only) and content/vaikuntha_short.py
(title without the channel name, description with the title line, the stories, an English part and search words). The duplicate guards (post ledger and the channel's
recent titles) stop a second run from posting it twice.

    python -m mahanavi.scripts.post_vaikuntha_short            render, upload as public, thumbnail, playlist, blog post
    python -m mahanavi.scripts.post_vaikuntha_short --check ID read-only look at an uploaded Short
"""
from __future__ import annotations

import argparse
import sys

from mahanavi.config import get_settings
from mahanavi.content import vaikuntha_short as vk
from mahanavi.publishers import post_ledger
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import STOP_REASONS, check, set_thumbnail


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how an uploaded Short is set up on YouTube")
    ap.add_argument("--unlisted", action="store_true", help="a test upload (unlisted) instead of public")
    a = ap.parse_args(argv)
    settings = get_settings()
    if a.check:
        return check(settings, a.check)

    from mahanavi.video import vaikuntha_story_short as card

    seo = vk.build_seo()
    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    try:
        post_ledger.check(settings.youtube_token_file, seo.title, seo.description)
        posted = is_posted(recent_titles(yt), vk.NEEDLE)
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        posted = True
    if posted:
        print("SKIP: this Short is already on the channel.")
        return 0
    out = settings.output_dir / "vaikuntha_uttara_dwara.mp4"
    thumb = out.with_suffix(".jpg")
    card.render(out)
    card.thumbnail(thumb)
    print(f"Rendered {out} and {thumb}")
    res = uploader.upload(out, seo, privacy_status="unlisted" if a.unlisted else "public", language="te", localizations=vk.localizations(), brand=False)
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 2 if any(x in (res.error_message or "") for x in STOP_REASONS) else 1
    print(f"Uploaded: {res.post_url}")
    vid = res.video_id
    if vid:
        set_thumbnail(yt, vid, thumb)
        try:
            from channels.engine import upload

            pid = upload.find_or_create_playlist(yt, *vk.PLAYLIST, "te")
            print("Added to the playlist." if uploader.add_to_playlist(vid, pid) else "Could not add to the playlist.")
        except Exception as exc:  # noqa: BLE001  a playlist problem never undoes the upload
            print(f"Note: playlist step skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        blogged = post_to_blogger(settings, vid, seo.title, seo.full_caption())
        print("Blog post " + ("published." if blogged else "skipped (Blogger not configured or it failed)."))
        print(f"VIDEO_ID={vid}")
        try:
            from mahanavi.notifications.telegram_alert import send_telegram_alert

            send_telegram_alert("Mukkoti Ekadashi Short is live (public).", settings)
        except Exception as exc:  # noqa: BLE001
            print(f"Note: telegram alert skipped ({type(exc).__name__}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
