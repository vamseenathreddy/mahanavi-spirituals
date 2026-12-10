"""Post one long troubleshooting video (Reddy Linux channel, up to 8 minutes, no voice).

    python -m mahanavi.scripts.post_tech_long --guide kubernetes-pod-errors [--public] [--dry-run]
Title, chapters (real timestamps from the timeline), a subscribe ask, a comment question and search tags come from content/tech_guides.py."""
from __future__ import annotations

import argparse
import json
import sys

from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import tech_guides
from mahanavi.exceptions import MahanaviError, YouTubeUploadError
from mahanavi.publishers import jitter, post_ledger
from mahanavi.video import tech_long

PLAYLIST = ("Fix It: DevOps Troubleshooting Guides | Reddy Linux",
            "Step by step fixes for the errors that block you in Kubernetes, Docker, Terraform, Git, CI/CD, Linux and the cloud. "
            "kubernetes troubleshooting, devops errors, fix devops problems.")


def metadata(key: str) -> tuple[str, str, list[str]]:
    g = tech_guides.GUIDES[key]
    title = g["title"][:100]
    chapters = [f"{tech_long.stamp(t)} {name}" for t, name in tech_long.chapter_starts(g)]
    lines = [f"{g['title']}. Real commands, the real cause and the fix, one step at a time, in about {round(tech_long.total_seconds(g) / 60)} minutes.", "",
             "Subscribe to Reddy Linux so the next fix is there when you get stuck, and tap the bell to hear about new videos.", "",
             "Chapters:", *chapters, "", "Commands used:", *g["commands"], "",
             g["ask"], "Like the video if it saved you time, and share it with the teammate who is stuck right now.", "",
             f"#{g['category'].replace(' ', '')} #DevOps #Troubleshooting", "",
             "More: " + ", ".join(g["tags"][:10]) + "."]
    tags, used = [], 0
    for t in dict.fromkeys(g["tags"]):
        cost = len(t) + (2 if " " in t else 0) + 1
        if used + cost <= 450:
            tags.append(t)
            used += cost
    return title, "\n".join(lines), tags


def thumbnail(key: str, path) -> str:
    g = tech_guides.GUIDES[key]
    acc = tuple(g["accent"])
    im = Image.new("RGB", (1280, 720), (8, 12, 26))
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(0, 720, 8):
        d.line([0, i, 1280, i], fill=acc + (int(40 * (1 - i / 720)),), width=8)
    fb = tech_long.font(tech_long.BOLD, 120)
    for i, line in enumerate(g["headline"]):
        d.text((60, 70 + i * 135), line.upper(), font=fb, fill=(255, 255, 255))
    x = 60
    for ch in g["chapters"][1:]:
        f = tech_long.font(tech_long.BOLD, 42)
        w = int(d.textlength(ch["short"], font=f)) + 44
        if x + w > 1230:
            break
        d.rounded_rectangle([x, 450, x + w, 520], radius=35, fill=acc + (255,))
        d.text((x + 22, 458), ch["short"], font=f, fill=(255, 255, 255))
        x += w + 18
    tech_long._subscribe(d, 60, 590, 44)
    d.text((1000, 640), "Reddy Linux", font=tech_long.font(tech_long.BOLD, 40), fill=(200, 212, 235))
    im.save(path, "JPEG", quality=92)
    return str(path)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--guide", required=True, choices=sorted(tech_guides.GUIDES))
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    settings = get_settings()
    try:
        title, desc, tags = metadata(a.guide)
        print(f"TITLE: {title}\n{desc}\nTAGS: {tags}\n")
        out_dir = settings.output_dir / "tech"
        video = tech_long.render(a.guide, out_dir / f"long_{a.guide}.mp4")
        thumb = thumbnail(a.guide, out_dir / f"long_{a.guide}.jpg")
        print(f"Rendered: {video}")
        if a.dry_run:
            return 0
        tok = settings.youtube_token_file
        try:
            has_token = bool(json.loads(tok.read_text(encoding="utf-8")).get("refresh_token"))
        except Exception:  # noqa: BLE001
            has_token = False
        if not has_token:
            print("SKIP: the Reddy Linux channel has no OAuth token yet.")
            return 0
        from googleapiclient.http import MediaFileUpload

        from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

        youtube = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
        print(f"Token acts as channel: {youtube.channels().list(part='snippet', mine=True).execute()['items'][0]['snippet']['title']}")
        post_ledger.check(tok, title, desc)
        jitter.pause("tech long")
        body = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "28", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                "status": {"privacyStatus": "public" if a.public else "unlisted", "selfDeclaredMadeForKids": False}}
        media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
        video_id = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
        print(f"Uploaded: https://www.youtube.com/watch?v={video_id}")
        post_ledger.record(tok, title, desc, video_id)
        try:
            youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(thumb, mimetype="image/jpeg")).execute()
            print("Thumbnail: set")
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: thumbnail not set: {type(exc).__name__}: {exc}", file=sys.stderr)
        try:
            from channels.beej import playlists as pl
            from channels.engine import upload

            pid = upload.find_or_create_playlist(youtube, PLAYLIST[0], PLAYLIST[1], "en")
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
