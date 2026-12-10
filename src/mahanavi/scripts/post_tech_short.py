"""Post one tech Short (Reddy Linux channel): card chosen by date and slot (channels/tech_series.py), rendered by video/tech_short.py.

    python -m mahanavi.scripts.post_tech_short --slot am|pm [--public] [--dry-run] [--date YYYY-MM-DD]
Skips quietly (exit 0) while the channel's OAuth token has not been added yet."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

from channels import tech_series as ts
from channels.engine import state as state_mod
from mahanavi.config import get_settings
from mahanavi.content import tech_bank
from mahanavi.exceptions import MahanaviError, YouTubeUploadError
from mahanavi.publishers import jitter, post_ledger
from mahanavi.video import tech_short

PLAYLIST = ("DevOps, Cloud and LLM Quick Tips | Reddy Linux",
            "Short daily tips on DevOps, Kubernetes, Docker, Terraform, Git, CI/CD, Linux, Azure, AWS, Google Cloud, LLMs, tokens and Vertex AI. "
            "devops tips, kubernetes tutorial, terraform tips, azure devops, aws tutorial, gcp tutorial, llm explained, tokenization explained.")
HASH = {"Kubernetes": "#Kubernetes #K8s", "Docker": "#Docker #Containers", "Terraform": "#Terraform #IaC", "Git": "#Git #GitHub",
        "CI/CD": "#CICD #GitHubActions", "DevSecOps": "#DevSecOps #Security", "Linux": "#Linux #SysAdmin", "Azure": "#Azure #Microsoft",
        "AWS": "#AWS #AmazonWebServices", "GCP": "#GCP #GoogleCloud", "LLM": "#LLM #GenAI", "Vertex AI": "#VertexAI #GoogleCloud #Gemini",
        "MLOps": "#MLOps #MachineLearning", "Observability": "#Observability #SRE", "DevOps": "#DevOps #SRE"}


_WORDS = {"Kubernetes": "Kubernetes tutorial", "Docker": "Docker tutorial", "Terraform": "Terraform tutorial", "Git": "Git tutorial",
          "CI/CD": "CI CD pipeline tutorial", "DevSecOps": "DevSecOps tutorial", "Linux": "Linux commands tutorial", "Azure": "Azure tutorial",
          "AWS": "AWS tutorial", "GCP": "Google Cloud tutorial", "LLM": "LLM explained", "Vertex AI": "Vertex AI tutorial",
          "MLOps": "MLOps explained", "Observability": "Observability explained", "DevOps": "DevOps explained"}
_ASK = {"Kubernetes": "Which Kubernetes error costs you the most time?", "Docker": "What is the Docker problem you hit most?",
        "Terraform": "Which Terraform mistake have you made?", "Git": "What is your worst Git moment? Tell us below.",
        "CI/CD": "How does your team ship to production? Tell us below.", "DevSecOps": "What is the first security check in your pipeline?",
        "Linux": "Which Linux command do you use every day?", "Azure": "Do you work on Azure? Tell us what you build.",
        "AWS": "Do you work on AWS? Tell us what you build.", "GCP": "Do you work on Google Cloud? Tell us what you build.",
        "LLM": "What do you use LLMs for at work?", "Vertex AI": "Have you tried Vertex AI yet?",
        "MLOps": "How do you monitor models in production?", "Observability": "Which tool do you use for monitoring?",
        "DevOps": "What is the one DevOps habit that changed your work?"}


def metadata(idx, source: str = "") -> tuple[str, str, list[str]]:
    """Search-first metadata: the keyword phrase leads the title and the first line of the description (the part search results show),
    a subscribe ask comes before the details, one question invites comments, three hashtags at the end, tags cover the long tail. No links."""
    cat, hook, code, points, take = tech_bank.CARDS[idx] if isinstance(idx, int) else idx
    kw = _WORDS.get(cat, "DevOps tutorial")
    title = f"{hook} | {cat} Tutorial #Shorts"
    if len(title) > 100:
        title = f"{hook[:66].rstrip()} | {cat} #Shorts"
    body = [f"{hook}. A quick {kw.lower()} for engineers, in under 20 seconds.", "",
            "Subscribe to Reddy Linux for a new DevOps, Cloud and LLM tip every day, and tap the bell so you do not miss one.", ""]
    if code:
        body += ["Commands:", *code, ""]
    body += [f"{i + 1}. {p}" for i, p in enumerate(points)]
    if take:
        body += ["", f"Takeaway: {take}"]
    if source:
        body += ["", f"Source: {source}"]
    body += ["", _ASK.get(cat, "What would you like us to explain next? Comment below."),
             "Like and share this with a teammate who needs it.", "",
             f"{HASH.get(cat, '#DevOps').split()[0]} #DevOps #Shorts", "",
             "More: devops for beginners, cloud engineer, sre, kubernetes, docker, terraform, git, ci cd, aws, azure, gcp, llm, generative ai."]
    words = [w for w in hook.replace(":", " ").replace(",", " ").split() if len(w) > 3]
    cand = [hook.lower()[:60], kw.lower(), f"{cat.lower()} tips", f"learn {cat.lower()}", f"{cat.lower()} for beginners", "devops tutorial",
            "devops for beginners", "cloud engineer", "reddy linux", "tech tips", "shorts", "interview questions devops",
            "sre", "learn devops", " ".join(words[:3]).lower()]
    tags, used = [], 0
    for t in dict.fromkeys(c.strip() for c in cand if c.strip()):
        cost = len(t) + (2 if " " in t else 0) + 1
        if used + cost <= 420:
            tags.append(t)
            used += cost
    return title, "\n".join(body), tags


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--slot", choices=sorted(ts.SLOTS), required=True)
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--date", default="")
    ap.add_argument("--hook", default="", help="Post this exact card (its hook text) instead of the one picked by date.")
    a = ap.parse_args(argv)
    settings = get_settings()
    today = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(ts.IST).date()
    idx = ts.card_index(today, a.slot, tech_bank.count())
    if a.hook:
        found = [i for i, c in enumerate(tech_bank.CARDS) if c[1] == a.hook]
        if not found:
            print(f"No card with hook: {a.hook}")
            return 1
        idx = found[0]
    news = tech_bank.news_card(today.isoformat()) if (a.slot == "pm" and not a.hook) else None   # a researched news card takes the evening slot
    if news is not None:
        card, source = news
        card_id = f"tech_news_{today.isoformat()}"
    else:
        card, source, card_id = idx, "", (f"tech_{idx + 1}" if idx is not None else "")
    if card is None:
        print(f"Nothing to post on {today} ({a.slot}).")
        return 0
    try:
        title, desc, tags = metadata(card, source)
        print(f"{today} {a.slot} {card_id}\nTITLE: {title}\n{desc}\n")
        video = tech_short.render(card, settings.output_dir / "tech" / f"{card_id}.mp4")
        print(f"Rendered: {video}")
        if a.dry_run:
            return 0
        tok = settings.youtube_token_file
        try:
            has_token = bool(json.loads(tok.read_text(encoding="utf-8")).get("refresh_token"))
        except Exception:  # noqa: BLE001
            has_token = False
        if not has_token:
            print("SKIP: the Reddy Linux channel has no OAuth token yet (see docs/tech_channel_setup.md).")
            return 0
        from googleapiclient.http import MediaFileUpload

        from mahanavi.publishers.youtube_shorts_uploader import DEFAULT_CATEGORY_ID, YouTubeShortsUploader

        youtube = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
        got = youtube.channels().list(part="snippet", mine=True).execute()["items"][0]["snippet"]["title"]
        print(f"Token acts as channel: {got}")
        post_ledger.check(tok, title, desc)
        jitter.pause("tech short")
        body = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "28", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                "status": {"privacyStatus": "public" if a.public else "unlisted", "selfDeclaredMadeForKids": False}}
        media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
        video_id = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
        print(f"Uploaded: https://www.youtube.com/watch?v={video_id}")
        post_ledger.record(tok, title, desc, video_id)
        state = state_mod.load()
        state_mod.mark_posted(state, today.isoformat(), card_id, video_id, True, dt.datetime.now(ts.IST).isoformat())
        state_mod.save(state)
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
