"""post_truth.py: the life-truth Short (content/life_truths.py), a 12 s looping card. Telugu -> Mahanavi Spirituals, Hindi -> Devotional Trance Beats.
Stateless plan (channels/truth_plan.py, nothing posts until APPROVED_TRUTHS is raised); the "already posted" marker is the channel's beej state under
POST_SLOT truth / truth_hi.

    python -m mahanavi.scripts.post_truth --lang te --dry-run --idx 0
    python -m mahanavi.scripts.post_truth --lang hi --public
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from zoneinfo import ZoneInfo

from channels.engine import state as state_mod
from channels.truth_plan import plan_for
from mahanavi.config import get_settings
from mahanavi.content import life_truths as lt
from mahanavi.content.branding import brand_tags, brand_title
from mahanavi.content.links import strip_links
from mahanavi.exceptions import MahanaviError, YouTubeUploadError
from mahanavi.publishers import jitter, post_ledger

IST = ZoneInfo("Asia/Kolkata")
CHANNEL_WORD = {"te": "mahanavi", "hi": "trance"}
HEAD = {"te": "జీవిత సత్యాలు", "hi": "जीवन के सच"}
SHARE = {"te": "నచ్చితే మీకు ఇష్టమైనవారికి WhatsApp లో పంపండి.", "hi": "पसंद आए तो अपनों को WhatsApp पर भेजिए।"}
HASH = {"te": "#జీవితసత్యాలు #Telugu #Motivation #Shorts", "hi": "#जीवनकेसच #Hindi #Motivation #Shorts"}
PLAYLISTS = {"te": ("జీవిత సత్యాలు | Life Truths in Telugu", "మనసుకు తాకే జీవిత సత్యాలు చిన్న వీడియోల్లో.\nShort life truths in Telugu."),
             "hi": ("जीवन के सच | Life Truths in Hindi", "दिल को छूने वाले जीवन के सच, छोटे वीडियो में।\nShort life truths in Hindi.")}


def metadata(lang: str, idx: int) -> tuple[str, str, list[str], str, str]:
    it = lt.item(lang, idx)
    base = lt.title_line(lang, idx)
    title = f"{HEAD[lang]} | {base}"[:98]
    body = "\n".join(it["hook"] + it["mid"] + it["punch"]) + f"\n\n{SHARE[lang]}\n\n{HASH[lang]}"
    tags = ["life lessons", "life truths", "motivation", "relatable", "Shorts", "telugu motivation" if lang == "te" else "hindi motivation"]
    return title, body, tags, "Life truths: a short thought worth sharing", f"A short life truth.\n\n{HASH[lang]}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lang", choices=["te", "hi"], required=True)
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--date", default="")
    ap.add_argument("--idx", type=int, default=-1, help="Force a line index (testing); default = the plan for the date.")
    args = ap.parse_args(argv)
    settings = get_settings()
    today = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(IST).date()
    idx = args.idx if args.idx >= 0 else plan_for(args.lang, today)
    if idx is None:
        print(f"Nothing to post on {today} (no approved life-truth line).")
        return 0
    try:
        title, desc, tags, title_en, desc_en = metadata(args.lang, idx)
        if args.lang == "te":
            title = brand_title(title)
        desc, desc_en = strip_links(desc), strip_links(desc_en)
        print(f"{today} {args.lang} line {idx + 1}\nTITLE: {title}\n{desc}\n")
        from mahanavi.video import truth_short

        video = truth_short.render(args.lang, idx, settings.output_dir / "truth" / f"truth_{args.lang}_{idx + 1:03d}.mp4")
        print(f"Rendered: {video}")
        if args.dry_run:
            return 0

        from googleapiclient.http import MediaFileUpload

        from mahanavi.publishers.youtube_shorts_uploader import DEFAULT_CATEGORY_ID, YouTubeShortsUploader

        youtube = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
        got = youtube.channels().list(part="snippet", mine=True).execute()["items"][0]["snippet"]["title"]
        if CHANNEL_WORD[args.lang] not in got.lower():
            raise MahanaviError(f"NOT posting: the token acts as channel '{got}', expected the {CHANNEL_WORD[args.lang]} channel.")
        post_ledger.check(settings.youtube_token_file, title, desc)
        jitter.pause("series short")
        body = {
            "snippet": {"title": title, "description": desc, "tags": [t for t in brand_tags(tags) if t.isascii()],
                        "categoryId": DEFAULT_CATEGORY_ID, "defaultLanguage": args.lang, "defaultAudioLanguage": args.lang},
            "status": {"privacyStatus": "public" if args.public else "unlisted", "selfDeclaredMadeForKids": False},
            "localizations": {"en": {"title": title_en[:100], "description": desc_en}},
        }
        media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
        video_id = str(youtube.videos().insert(part="snippet,status,localizations", body=body, media_body=media).execute()["id"])
        print(f"Channel: {got}\nUploaded: https://www.youtube.com/watch?v={video_id}")
        post_ledger.record(settings.youtube_token_file, title, desc, video_id)
        state = state_mod.load()
        state_mod.mark_posted(state, today.isoformat(), f"truth_{args.lang}_{idx + 1}", video_id, True, dt.datetime.now(IST).isoformat())
        state_mod.save(state)
        try:
            from channels.beej import playlists as pl
            from channels.engine import upload

            ptitle, pdesc = PLAYLISTS[args.lang]
            pid = upload.find_or_create_playlist(youtube, ptitle, pdesc, args.lang)
            print(f"Playlist: {'added' if pl.add_once(youtube, video_id, pid) else 'already listed'}")
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: could not add to the playlist: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 0
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        return 0
    except (MahanaviError, YouTubeUploadError) as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
