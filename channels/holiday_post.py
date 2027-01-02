"""Posts the approved January 2027 holidays Short: YouTube first, then the same 9:16 file to the Facebook Page
and Instagram (owner 2026-12-24). Dispatch only.

The file was made by channels.holiday_short and seen by the owner; the workflow takes that exact file from the
holiday-media branch, so nothing is rendered again. It already keeps every word clear of the Shorts, Reels and
Facebook buttons and inside Instagram's feed crop.

    python3 -m channels.holiday_post --video v.mp4 --dry-run          print the title, description and caption
    python3 -m channels.holiday_post --video v.mp4 --thumb t.jpg      post to YouTube, Facebook and Instagram
    python3 -m channels.holiday_post --video v.mp4 --to meta          only Facebook and Instagram (after a partial run)
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from channels.engine import meta
from mahanavi.content.rashi_luck import LuckSeo

TITLE = "January 2027 Holidays 🪁 జనవరి 2027 సెలవులు | సంక్రాంతికి 9 రోజులు!"
NEEDLE = "January 2027 Holidays"  # what the duplicate guard looks for among the channel's titles
GREETING = "సంక్రాంతి శుభాకాంక్షలు 🪁🌾"

DESCRIPTION = f"""{GREETING}

January 2027 Holidays | జనవరి 2027 సెలవులు: శని, ఆది సెలవు ఉన్నవారికి లీవ్ ప్లాన్.

✅ 1 - 3: లీవ్ లేకుండా 3 రోజులు
✅ 14 - 17: 15న ఆప్షనల్‌తో 4 రోజులు
✅ 13 - 17: 13న లీవ్, 15న ఆప్షనల్‌తో 5 రోజులు
✅ 9 - 17: 11-13 లీవ్, 15న ఆప్షనల్‌తో 9 రోజులు
✅ 23 - 26: 25న లీవ్‌తో 4 రోజులు

సెలవులు: 1 న్యూ ఇయర్, 14 భోగి, 16 కనుమ, 26 రిపబ్లిక్ డే
ఆప్షనల్: 15 సంక్రాంతి

Sankranti 2027 long weekend and Republic Day 2027 long weekend plan for Hyderabad employees with Saturday and Sunday off.

మరిన్ని వీడియోల కోసం సబ్\u200cస్క్రైబ్ చేయండి 🙏

జనవరి 2027 సెలవులు, సంక్రాంతి సెలవులు 2027, January 2027 holidays, Sankranti holidays 2027, 2027 holiday list Hyderabad, long weekend January 2027, leave plan 2027"""
HASHTAGS = ["#Shorts", "#January2027", "#Sankranti2027", "#Holidays2027", "#సంక్రాంతి", "#LongWeekend", "#MahanaviSpirituals"]
TAGS = ["january 2027 holidays", "2027 holidays", "january 2027 calendar", "2027 holiday list", "sankranti 2027",
        "sankranti holidays 2027", "bhogi 2027", "republic day 2027", "long weekend 2027", "leave plan 2027",
        "hyderabad holidays 2027", "telangana holidays 2027", "జనవరి 2027 సెలవులు", "సంక్రాంతి 2027",
        "సంక్రాంతి సెలవులు 2027", "2027 సెలవులు", "సంక్రాంతి శుభాకాంక్షలు"]
META_TAGS = ("#January2027", "#Sankranti2027", "#Holidays2027", "#సంక్రాంతి", "#MahanaviSpirituals")  # five is Instagram's limit
LOCALIZATIONS = {"en": {
    "title": "January 2027 Holidays & Leave Plan 🪁 9 Days Off for Sankranti",
    "description": "Sankranti greetings! January 2027 holidays and leave plan for employees with Saturday and Sunday off: "
                   "3 days at New Year, up to 9 days at Sankranti, 4 days around Republic Day.",
}}


def build_seo() -> LuckSeo:
    return LuckSeo(title=TITLE, description=DESCRIPTION, hashtags=list(HASHTAGS), extra_tags=list(TAGS))


def youtube(video: Path, thumb: Path | None) -> bool:
    from mahanavi.config import get_settings
    from mahanavi.content import card_text
    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.publishers.recent_titles import is_posted, recent_titles
    from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
    from mahanavi.scripts.post_rashi_topics_short import set_thumbnail

    settings, seo = get_settings(), build_seo()
    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()
    try:
        post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
        posted = is_posted(recent_titles(yt), NEEDLE)
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        posted = True
    if posted:
        print("youtube: already on the channel, skipped")
        return True
    card_text.LAST.clear()  # nothing was drawn in this run, so nothing is added to the description
    res = uploader.upload(video, seo, privacy_status="public", language="te", localizations=LOCALIZATIONS)
    if not res.success:
        print(f"::error::youtube failed: {(res.error_message or '')[:300]}")
        return False
    print(f"youtube: posted https://youtube.com/shorts/{res.video_id}")
    if thumb and thumb.is_file():
        set_thumbnail(yt, res.video_id, thumb)
    try:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"January 2027 holidays Short is posted: https://youtube.com/shorts/{res.video_id}", settings)
    except Exception as exc:  # noqa: BLE001
        print(f"Note: Telegram alert skipped ({type(exc).__name__}).")
    return True


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video", required=True, type=Path)
    ap.add_argument("--thumb", type=Path)
    ap.add_argument("--to", default="all", choices=("all", "youtube", "meta"))
    ap.add_argument("--dry-run", action="store_true", help="print what would be posted, post nothing")
    a = ap.parse_args(argv)

    seo = build_seo()
    caption = meta.social_caption(seo.title, seo.description, tags=META_TAGS)
    if a.dry_run:
        print(f"--- YouTube title ({len(seo.title)}) ---\n{seo.title}\n--- YouTube description ---\n{seo.full_caption()}\n"
              f"--- Facebook and Instagram caption ({len(caption)}) ---\n{caption}\nDry run: nothing was posted.")
        return 0
    if not a.video.is_file():
        print(f"::error::no video at {a.video}")
        return 1
    ok = True
    if a.to != "meta":
        try:
            ok = youtube(a.video, a.thumb)
        except Exception as exc:  # noqa: BLE001  Facebook and Instagram must still get their turn
            print(f"::error::youtube failed: {type(exc).__name__}: {str(exc)[:200]}")
            ok = False
    if a.to != "youtube":
        token = os.environ.get(meta.TOKEN_ENV, "").strip()
        if not token:
            print(f"::error::{meta.TOKEN_ENV} is not set")
            ok = False
        elif meta.post(a.video, caption, token, stories=True):
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
