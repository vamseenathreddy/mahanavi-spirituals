"""Post the day's explainer video (Reddy Linux channel).

    python -m mahanavi.scripts.post_explainer --date YYYY-MM-DD --shots DIR [--public] [--dry-run] [--stills DIR]
Content: content/tech_videos/YYYY-MM-DD.json."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.exceptions import MahanaviError, YouTubeUploadError
from mahanavi.publishers import jitter, post_ledger
from mahanavi.video import explainer_long, tech_long

PLAYLIST = ("Explained: How Technology Really Works | Reddy Linux",
            "Neural networks, AI, cloud and DevOps explained step by step with real websites. technology explained.")


def metadata(g: dict) -> tuple[str, str, list[str]]:
    title = g["title"][:100]
    chapters = [f"{tech_long.stamp(t)} {name}" for t, name in explainer_long.chapters(g)]
    sites = list(dict.fromkeys(s["visual"]["url"].split("/")[2] for s in g["slides"] if s["visual"]["type"] == "shot"))
    lines = [f"{g['title']}. {g['sub']}", "",
             "Subscribe to Reddy Linux for a new technology explainer every day, and tap the bell.", "",
             "Chapters:", *chapters, "",
             *(["Websites shown (all rights with their owners): " + ", ".join(sites), ""] if sites else []),
             g["ask"], "Like the video if you learned something, and share it with a friend.", "",
             f"#{g['category'].replace(' ', '')} #Technology #Explained", "",
             "More: " + ", ".join(g["tags"][:10]) + "."]
    tags, used = [], 0
    for t in dict.fromkeys(g["tags"]):
        cost = len(t) + (2 if " " in t else 0) + 1
        if used + cost <= 450:
            tags.append(t)
            used += cost
    return title, "\n".join(lines), tags


def thumbnail(g: dict, path: Path) -> str:
    acc = tuple(g["accent"])
    im = Image.fromarray(tech_long._base(acc)).resize((1280, 720))
    d = ImageDraw.Draw(im)
    for i, line in enumerate(g["headline"]):
        d.text((60, 90 + i * 140), line.upper(), font=tech_long.font(tech_long.BOLD, 100), fill=(255, 255, 255) if i == 0 else acc)
    tech_long._subscribe(d, 60, 590, 44)
    d.text((1000, 640), "Reddy Linux", font=tech_long.font(tech_long.BOLD, 40), fill=(200, 212, 235))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "JPEG", quality=92)
    return str(path)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", required=True)
    ap.add_argument("--shots", type=Path, default=Path("data/generated/shots"))
    ap.add_argument("--stills", type=Path, help="save one frame per slide here and stop")
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    settings = get_settings()
    try:
        g = explainer_long.load(a.date)
        title, desc, tags = metadata(g)
        print(f"TITLE: {title}\n{desc}\nTAGS: {tags}\n")
        out_dir = settings.output_dir / "tech"
        if a.stills:
            explainer_long.render(g, a.shots, out_dir / "unused.mp4", stills=a.stills)
            thumbnail(g, a.stills / "thumbnail.jpg")
            return 0
        video = explainer_long.render(g, a.shots, out_dir / f"explainer_{a.date}.mp4")
        thumb = thumbnail(g, out_dir / f"explainer_{a.date}.jpg")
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
        jitter.pause("tech explainer")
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
