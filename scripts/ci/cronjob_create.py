#!/usr/bin/env python3
"""Create (or re-point) cron-job.org jobs that dispatch this repo's posting workflows.

New jobs are CLONED from an existing job (the Rashi Mantra one): same GitHub dispatch URL pattern, headers
(including the GitHub token) and body, only the workflow file name and schedule change. The token is copied
server-side inside this script and never printed.

Static schedules (every 10 minutes through the window) are used for the Ramana Shorts, whose windows are
12-1 AM, 10-11 AM and 5-6 PM IST.
(cronjob_reschedule.py) narrows it to the day's target minute from then on.

Usage: CRONJOB_ORG_API_KEY=... python3 scripts/ci/cronjob_create.py [--dry-run]
"""
from __future__ import annotations

import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from cronjob_reschedule import _api_request, _find_job_id  # noqa: E402

TEMPLATE_FRAGMENT = "post-rashi-mantra.yml"


def _every_10(start_h, start_m, count):
    """hours/minutes lists covering `count` pings every 10 minutes from start_h:start_m."""
    t = start_h * 60 + start_m
    pts = [(t + 10 * i) for i in range(count)]
    hours = sorted({(p // 60) % 24 for p in pts})
    minutes = sorted({p % 60 for p in pts})
    return hours, minutes


# (workflow file, job title, hours, minutes)
TARGETS = [
    ("post-pelli-yogam-queue.yml", "Mahanavi - Pelli Yogam 2027 Short queue (6-9 AM, 28 Dec-8 Jan)", *_every_10(6, 0, 24)),
    ("post-shanti-queue.yml", "Mahanavi - Rasi shanti 2027 queue (1 Jan, 4-8 AM)", *_every_10(3, 50, 40)),
    ("post-y2027-queue.yml", "Mahanavi - 2027 by-rasi queue (28-31 Dec, 6 AM-3 PM)", list(range(6, 15)), [3, 13, 23, 33, 43, 53]),
    ("post-talasnanam.yml", "Mahanavi - talasnanam Short, 8:01 AM 28 Dec (once)", [7], [50, 56]),
    ("daily-shorts.yml", "Mahanavi - Timing Shorts Rahu/Shubh/Durm (12-3 AM)", *_every_10(0, 0, 18)),
    # Daily voiced animations (2026-12-26): one workflow; its gate makes whichever is due (3:48 AM to 8 PM IST).
    ("daily-animation.yml", "Daily animations", [3, 4, 5, 6, 7, 8, 9, 10, 14, 15, 17, 18, 19, 20, 21], [0, 10, 20, 30, 40, 50]),
    ("post-ramana-qa.yml", "Ramana Maharshi TV - Q&A Short (10 AM-12)", *_every_10(10, 0, 15)),
    # Channel B (from Sat 10 Oct 2026) and Channel C (2026-10-09): static 10-minute pings.
    ("post-mantra-sangam-rahu.yml", "Mantra Sangam - Rahu Kaal Short (12 AM)", *_every_10(0, 5, 6)),
    ("post-mantra-sangam-shubh.yml", "Mantra Sangam - Shubh Muhurat Short (1 AM)", *_every_10(1, 5, 6)),
    ("post-mantra-sangam-durm.yml", "Mantra Sangam - Durmuhurat Short (2 AM)", *_every_10(2, 5, 6)),
    ("post-mantra-sangam-purana.yml", "Mantra Sangam - Purana Story Short (5-7 PM)", *_every_10(17, 0, 13)),
    # Jesus posts ONE public Short a day (owner request 2026-10-14: no quiz, no second quote): a static
    # 10-minute ping through the 12-1 AM window; the gate picks the day's random minute inside it.
    ("post-jesus-worship-waves.yml", "Jesus - Bible Quote Short (1 AM)", *_every_10(1, 0, 12)),
    # PAUSED 2026-10-14 (one Jesus Short a day): ("post-jesus-bible-quiz.yml", "Jesus - Bible Quiz Short (9-10 AM)", *_every_10(9, 0, 6)),
    # Telugu reflection video (from Wed 18 Nov 2026): the gate only acts on Wednesday and Sunday, 19:00-19:40 IST.
    ("god-live-daily.yml", "Mahanavi - Day-wise God Live (3:50 AM, streams 4 AM to 9:45 AM)", [3], [50, 55]),
    ("post-jesus-reflect.yml", "Jesus - Telugu Reflection Video (Wed + Sun 7 PM)", *_every_10(19, 0, 7)),
    ("post-jesus-bible-quote-pm.yml", "Jesus - Bible Quote Short 2 (9 AM)", *_every_10(9, 0, 12)),  # 2026-11-03: owner wants a Bible quote every 8 hours (1 AM, 9 AM, 5 PM), no quiz
    ("post-jesus-bible-quote-eve.yml", "Jesus - Bible Quote Short 3 (5 PM)", *_every_10(17, 0, 12)),
    # PAUSED by the owner 2026-10-13: ("post-motivation-mahanavi.yml", "Mahanavi - Purana Motivation Word Short (9 PM)", *_every_10(21, 0, 6)),
    # (job 8633677 is disabled on cron-job.org; move this line back into TARGETS and re-run to resume)
    # Trending news channel (one channel, six languages): a PUBLIC Short every 2 hours from midnight; the gate picks a
    # random minute in the first 40 minutes of each window, pings continue through the 2 hours as a safety net.
    ("post-trending-t1.yml", "Trending - Slot 1 (00:00)", *_every_10(0, 0, 12)),
    ("post-trending-t2.yml", "Trending - Slot 2 (02:00)", *_every_10(2, 0, 12)),
    ("post-trending-t3.yml", "Trending - Slot 3 (04:00)", *_every_10(4, 0, 12)),
    ("post-trending-t4.yml", "Trending - Slot 4 (06:00)", *_every_10(6, 0, 12)),
    ("post-trending-t5.yml", "Trending - Slot 5 (08:00)", *_every_10(8, 0, 12)),
    ("post-trending-t6.yml", "Trending - Slot 6 (10:00)", *_every_10(10, 0, 12)),
    ("post-trending-t7.yml", "Trending - Slot 7 (12:00)", *_every_10(12, 0, 12)),
    ("post-trending-t8.yml", "Trending - Slot 8 (14:00)", *_every_10(14, 0, 12)),
    ("post-trending-t9.yml", "Trending - Slot 9 (16:00)", *_every_10(16, 0, 12)),
    ("post-trending-t10.yml", "Trending - Slot 10 (18:00)", *_every_10(18, 0, 12)),
    ("post-trending-t11.yml", "Trending - Slot 11 (20:00)", *_every_10(20, 0, 12)),
    ("post-trending-t12.yml", "Trending - Slot 12 (22:00)", *_every_10(22, 0, 12)),
    # Friday AP development video (Pulse Boosting): the gate only acts on Fridays, 19:00-19:40 IST.
    # PAUSED 2026-10-24: the long video is English only; back once there is a Telugu version. ("post-jesus-long.yml", "Jesus - Daily Bible Verses long video (5:30 PM IST)", *_every_10(17, 30, 12)),
    ("post-weekly-dev.yml", "Trending - Friday AP Development Video (19:00)", *_every_10(19, 0, 12)),
    ("post-beej-mahanavi.yml", "Mahanavi - Beej Mantra Short (6-8 AM)", *_every_10(6, 0, 13)),
    ("post-beej-mantra-sangam.yml", "Mantra Sangam - Beej Mantra Short (6-8 AM)", *_every_10(6, 0, 13)),
    ("post-beej-trance-beats.yml", "Trance Beats - Beej Mantra Short (6-8 AM)", *_every_10(6, 0, 13)),
    ("post-calendar-today.yml", "Mahanavi - Special Day Morning Short (5-6 AM)", *_every_10(5, 0, 7)),
    ("post-calendar-mantra-today.yml", "Mantra Sangam - Hindi Special Day Morning (5-6 AM)", *_every_10(5, 0, 7)),
    ("post-calendar-trance-today.yml", "Trance Beats - Hindi Special Day Morning (5-6 AM)", *_every_10(5, 0, 7)),
    # PAUSED 2026-11-05 (owner): one post per special day, in the morning. ("post-calendar-tomorrow.yml", "Mahanavi - Tomorrow Special Short (7:30-9:30 PM)", *_every_10(19, 30, 13)),
    ("post-calendar-tips.yml", "Mahanavi - Pooja Rules Short (8:30-10:10 PM; 9-10 AM once Ramayana is complete)", [9, 20, 21, 22], list(range(0, 60, 10))),
    ("schedule-calendar-ahead.yml", "Mahanavi - Schedule festival and vrata lists ahead (2:30 PM)", *_every_10(14, 30, 1)),
    ("post-calendar-festivals.yml", "Mahanavi - Monthly Festival List (7-9 PM)", *_every_10(19, 0, 13)),
    ("post-calendar-vratas.yml", "Mahanavi - Monthly Vrata Calendar (7-9 PM)", *_every_10(19, 0, 13)),
    # PAUSED 2026-11-05 (owner): one post per special day, in the morning. ("post-calendar-trance-tomorrow.yml", "Trance Beats - Hindi Tomorrow Special (7:30-9:30 PM)", *_every_10(19, 30, 13)),
    ("post-calendar-trance-festivals.yml", "Trance Beats - Hindi Festival List (7-9 PM)", *_every_10(19, 0, 13)),
    ("post-calendar-mantra-festivals.yml", "Mantra Sangam - Hindi Festival List (7-9 PM)", *_every_10(19, 0, 13)),
    ("post-temple-secrets.yml", "Mahanavi - Temple Secrets weekly Short (Fri 5-7 PM)", *_every_10(17, 0, 12)),
    ("post-ramayana-daily.yml", "Mahanavi - Ramayana daily story (9-10 AM from 10 Nov; 3 PM pings kept for 9 Nov)", [9, 15], list(range(0, 60, 10))),
    ("post-calendar-trance-vratas.yml", "Trance Beats - Hindi Vrat Calendar (7-9 PM)", *_every_10(19, 0, 13)),
    ("post-trance-bhagavatam.yml", "Trance Beats - Bhagavatam Short (7-9 AM)", *_every_10(7, 0, 13)),
    ("post-trance-mantra.yml", "Trance Beats - Mantra Short (2:30-4:30 AM)", *_every_10(2, 30, 13)),
    ("post-devotional-trance-beats.yml", "Trance Beats - Gita Short (12:30-2:30 AM)", *_every_10(0, 30, 13)),
    # Lakshmi Devi 108 names series (from Fri 6 Nov 2026): the gate only acts on series days, at a day-seeded random minute.
    ("post-lakshmi-name.yml", "Mahanavi - Lakshmi 108 Names Short (2-3 PM from 9 Nov; 6-8 PM pings kept for 8 Nov)", [14, 18, 19], list(range(0, 60, 10))),
    ("post-lakshmi-recap.yml", "Mahanavi - Lakshmi 108 Friday Recap (9-11 AM)", *_every_10(9, 0, 13)),
    ("post-concept-short.yml", "Mahanavi - Purana Concept Short (12-2 AM, alternate days)", *_every_10(0, 0, 13)),
    ("post-purana-hindi-sangam.yml", "Mantra Sangam - Purana Concept Short (12-2 AM, alternate days)", *_every_10(0, 20, 12)),
    ("post-purana-hindi-trance.yml", "Trance Beats - Purana Concept Short (11 AM-1 PM, alternate days)", *_every_10(11, 0, 12)),
    ("post-chanakya-telugu.yml", "Mahanavi - Chanakya Neeti Short (3-4 PM)", *_every_10(15, 0, 6)),
    ("post-chanakya-hindi.yml", "Mantra Sangam - Chanakya Neeti Short (12-2 AM)", *_every_10(0, 0, 13)),
    ("post-shiv-tandav-hindi.yml", "Mantra Sangam - Shiv Tandav Stotram Short (9-10 AM, 10-24 Nov)", *_every_10(9, 0, 6)),
    ("post-shiv-tandav-trance.yml", "Trance Beats - Shiv Tandav Trance Short (8-9 AM, 10-24 Nov)", *_every_10(8, 0, 6)),
    # 4 Vedas mantra series (10 days from Thu 26 Nov 2026): the gate only acts on series days, at a day-seeded random minute.
    ("post-vedas-telugu.yml", "Mahanavi - Vedas Short (11 AM-12 noon, 26 Nov-5 Dec)", *_every_10(11, 0, 6)),
    ("post-vedas-hindi.yml", "Mantra Sangam - Vedas Short (9-10 AM, 26 Nov-5 Dec)", *_every_10(9, 0, 6)),
    # Vishnu Sahasranamam daily verse (10 days from Sat 28 Nov 2026), 10:00-10:55 IST on both channels.
    ("post-vishnu-telugu.yml", "Mahanavi - Vishnu Sahasranamam Short (10-11 AM, from 28 Nov)", *_every_10(10, 0, 6)),
    ("post-mlakshmi-telugu.yml", "Mahanavi - Mahalakshmi Ashtakam Short (alternate days, 10-11 AM, from 29 Nov)", *_every_10(10, 0, 6)),
    ("post-mlakshmi-hindi.yml", "Mantra Sangam - Mahalakshmi Ashtakam Short (alternate days, 10-11 AM, from 29 Nov)", *_every_10(10, 0, 6)),
    ("post-vishnu-hindi.yml", "Mantra Sangam - Vishnu Sahasranamam Short (10-11 AM, from 28 Nov)", *_every_10(10, 0, 6)),
    ("post-shiva-telugu.yml", "Mahanavi - Shiva Slokam Short (12-1 PM, 29 Nov-13 Dec)", *_every_10(12, 0, 6)),
    # PAUSED by the owner 2026-12-25 (text cards stop, an animated version is being made): ("post-jeevitha-telugu.yml", "Mahanavi - Jeevitha Satyalu Short (8-9 PM, 29 Nov-28 Dec)", *_every_10(20, 0, 6)),
    ("blog-daily-sites.yml", "Blogs (English and Hindi) - schedule next 3 days of posts (6 AM)", *_every_10(6, 0, 1)),
    ("post-tech-am.yml", "Reddy Linux - Tech Short morning (9-10 AM)", *_every_10(9, 0, 6)),
    ("post-tech-pm.yml", "Reddy Linux - Tech Short evening (6:30-7:30 PM)", *_every_10(18, 30, 6)),
    ("sync-extra-playlists.yml", "Extra playlists daily top-up (after quota reset)", *_every_10(15, 30, 1)),
    ("post-lakshmi-name-hindi.yml", "Trance Beats - Lakshmi 108 Names Short (4:30-6:30 PM)", *_every_10(16, 30, 13)),
    ("post-lakshmi-recap-hindi.yml", "Trance Beats - Lakshmi 108 Friday Recap (10 AM-12)", *_every_10(10, 0, 13)),
    # 2027 Rashi Business Shorts (12 days from Fri 18 Dec 2026): the first ping of the day builds and schedules the Short inside that day's
    # Abhijit/Amrit window, the later pings are backups and do nothing once it is on the channel. The workflow stops itself after 29 Dec.
    ("post-rashi-business.yml", "Mahanavi - 2027 Rashi Business Short (hourly 6:10-10:10 AM, 18-29 Dec)", [6, 7, 8, 9, 10], [10]),
    # Combined "Today's muhurtalu" Short (from 23 Dec 2026, replaces the three midnight Rahu / Shubh / Durm Shorts): the gate picks a random minute between 5:00 and 5:55.
    ("post-muhurta-today.yml", "Mahanavi - Today Muhurtalu Short (5-7:50 AM)", *_every_10(5, 0, 18)),
    # Daily "నేటి రాశి ఫలాలు" Short: GitHub's own schedule never fired on the night of 22 to 23 Dec 2026 (no run at all), so the Short was missing at 7 AM. The gate picks a random minute between 4:00 and 4:55.
    ("post-rashi-daily.yml", "Mahanavi - Daily Rashi Phalalu Short (3:30-5:50 AM)", *_every_10(3, 30, 14)),
    # Sangam Top-search mantra Short (23-29 Dec 2026): GitHub's own schedule did not fire on the first day, 23 Dec. The gate picks a random minute between 8:00 and 8:50.
    ("post-mantra-anim.yml", "Mantra Sangam - Animated mantra (every 6 hours)", [0, 5, 6, 7, 11, 12, 13, 17, 18, 19, 23], [2, 12, 22, 32, 42, 52]),
    ("post-sangam-top-hindi.yml", "Mantra Sangam - Top Search Mantra Short (8 AM)", *_every_10(8, 0, 6)),
    # Queued 2027 rashi Shorts (owner 2026-12-25): one a day at a random minute from 8:00 to 8:22 IST, 26 Dec to 3 Jan.
    # The workflow turns this job off after the last one.
    ("post-rashi-2027-queue.yml", "Mahanavi - 2027 Rashi Short queue (8-8:30 AM, 26 Dec-3 Jan)", *_every_10(8, 0, 6)),
    # Instagram comment replies, every 10 minutes all day (owner 2026-12-30): GitHub's own timer runs late.
    ("insta-comments.yml", "Mahanavi - Instagram comment replies (every 10 minutes)", list(range(24)), [4, 14, 24, 34, 44, 54]),
    # Sri Krishna family line, once, 26 Dec 9:01 AM IST. The workflow checks the date and turns this job off.
    ("post-krishna-vamsha.yml", "Mahanavi - Sri Krishna family line (26 Dec 9:01 AM)", [8, 9], [52, 57]),
]

# ONLY_TARGETS="frag1,frag2" limits a run to matching workflows (cron-job.org caps API calls per day).
_only = [x.strip() for x in os.environ.get("ONLY_TARGETS", "").split(",") if x.strip()]
if _only:
    TARGETS[:] = [t for t in TARGETS if any(o in t[0] for o in _only)]


_raw_request = _api_request


def _api_request(method, path, api_key, body=None):  # noqa: F811
    """Rate-limit aware wrapper: back off and retry on HTTP 429."""
    for wait in (15, 30, 60, 90, 120, 0):
        try:
            return _raw_request(method, path, api_key, body)
        except RuntimeError as exc:
            if "HTTP 429" not in str(exc) or not wait:
                raise
            print(f"::notice::429 on {method} {path}, waiting {wait}s")
            time.sleep(wait)


def main() -> int:
    dry = "--dry-run" in sys.argv
    key = os.environ.get("CRONJOB_ORG_API_KEY", "").strip()
    if not key:
        print("CRONJOB_ORG_API_KEY is not set", file=sys.stderr)
        return 1
    rc = 0
    jobs = _api_request("GET", "/jobs", key).get("jobs", [])
    print(f"cron-job.org lists {len(jobs)} jobs")
    for j in jobs:
        print(f"job {j.get('jobId')}: {j.get('title')!r} -> ...{j.get('url', '')[-60:]} enabled={j.get('enabled')}")
    # Keep every ping job pointed at THIS repo, whatever it is called now (GITHUB_REPOSITORY): a rename or a
    # rename-back otherwise leaves jobs calling a name that no longer exists.
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    for j in jobs:
        url = j.get("url", "")
        m = re.search(r"api\.github\.com/repos/([^/]+/[^/]+)/actions", url)
        if repo and m and m.group(1).lower() != repo.lower():
            print(f"::notice::re-pointing job {j.get('jobId')} {j.get('title')!r}: {m.group(1)} -> {repo}")
            if not dry:
                time.sleep(1.2)
                try:
                    _api_request("PATCH", f"/jobs/{j['jobId']}", key, {"job": {"url": url.replace(m.group(1), repo)}})
                except RuntimeError as exc:
                    print(f"::error::FAILED {str(exc)[:300]}")
                    rc = 1
    jobs = _api_request("GET", "/jobs", key).get("jobs", []) if not dry else jobs
    by_repo: dict[str, int] = {}
    for j in jobs:
        mm = re.search(r"api\.github\.com/repos/([^/]+/[^/]+)/actions", j.get("url", ""))
        by_repo[mm.group(1) if mm else "other"] = by_repo.get(mm.group(1) if mm else "other", 0) + 1
    print(f"::notice::SUMMARY jobs per target repo after re-point: {by_repo}")
    tmpl_id = _find_job_id(jobs, TEMPLATE_FRAGMENT)
    if tmpl_id is None:
        print(f"no template job matching {TEMPLATE_FRAGMENT}", file=sys.stderr)
        return 1
    tmpl = _api_request("GET", f"/jobs/{tmpl_id}", key).get("jobDetails", {})
    for fragment, title, hours, minutes in TARGETS:
        schedule = {"timezone": "Asia/Kolkata", "hours": hours, "minutes": minutes,
                    "mdays": [-1], "months": [-1], "wdays": [-1]}
        existing = _find_job_id(jobs, fragment)
        print(f"{fragment}: {'update job %s' % existing if existing else 'create'} hours={hours} minutes={minutes}")
        if dry:
            continue
        time.sleep(3)
        try:
            if existing and "post-trending" in fragment:
                continue  # already created with the right schedule; avoid extra API calls
            if existing:
                _api_request("PATCH", f"/jobs/{existing}", key, {"job": {"schedule": schedule, "enabled": True}})
            else:
                job = {
                    "url": tmpl["url"].replace(TEMPLATE_FRAGMENT, fragment),
                    "enabled": True,
                    "title": title,
                    "saveResponses": False,
                    "requestMethod": tmpl.get("requestMethod", 1),
                    "schedule": schedule,
                    "extendedData": tmpl.get("extendedData", {}),
                }
                res = _api_request("PUT", "/jobs", key, {"job": job})
                print(f"  created: {json.dumps(res)}")
        except RuntimeError as exc:
            print(f"::error::FAILED {str(exc)[:300]}")
            rc = 1
    if not dry:
        rc = max(rc, _verify(key, repo))
    return rc


def _verify(key: str, repo: str) -> int:
    """One summary annotation: for every target workflow, each matching cron-job.org job's enabled flag,
    repo match, and first/last ping time -- so a mis-pointed or mis-scheduled job shows up immediately."""
    jobs = _api_request("GET", "/jobs", key).get("jobs", [])
    parts, bad = [], 0
    any_ok: dict[str, bool] = {}
    for fragment, _title, hours, minutes in TARGETS:
        want_h = hours
        for j in jobs:
            if fragment not in j.get("url", ""):
                continue
            time.sleep(0.6)
            d = _api_request("GET", f"/jobs/{j['jobId']}", key).get("jobDetails", {})
            sch = d.get("schedule", {})
            ok = (d.get("enabled") and repo.lower() in d.get("url", "").lower()
                  and sorted(sch.get("hours", [])) == sorted(want_h))
            any_ok[fragment] = any_ok.get(fragment, False) or bool(ok)
            any_ok.setdefault(fragment, False)
            parts.append(f"{fragment}#{j['jobId']}:{'OK' if ok else 'BAD'} en={d.get('enabled')} "
                         f"h={sch.get('hours')} m={sch.get('minutes')}")
    bad = sum(1 for v in any_ok.values() if not v)  # a stray extra job is fine if one correct job exists
    print("::notice::VERIFY " + " ; ".join(parts))
    return 1 if bad else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # surface the reason as a run annotation (logs are not readable from the API)
        import traceback
        print("::error::" + traceback.format_exc().replace("\n", " | ")[-900:])
        sys.exit(1)
