"""Titles and descriptions for the daily voiced animations: a different first line on YouTube, Facebook and Instagram.

YouTube asks to subscribe; Facebook and Instagram only ask to follow (owner). The wording rotates with the date so a title
is not used two days running. Writes the JSON that post_all reads.

    python3 -m channels.stories.daily_spec --kind rasi --date 2026-12-27 --out spec.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

from mahanavi.content import rashi_daily as rd

FOLLOW = "మరిన్ని వీడియోల కోసం ఫాలో అవ్వండి 🙏"
SUBSCRIBE = "ప్రతి రోజూ వీడియోల కోసం సబ్‌స్క్రైబ్ చేయండి 🔔"
COMMENT = "🙏 ఇలాంటి వీడియోల కోసం సబ్‌స్క్రైబ్ చేసి, బెల్ నొక్కి ALL ఎంచుకోండి 🔔"  # the channel's first comment on YouTube
FOOT = "© Mahanavi Spirituals. All Rights Reserved. | mahanavispirituals@gmail.com"
GITA_PLAYLIST = ["భగవద్గీత రోజుకో శ్లోకం | Bhagavad Gita in Telugu", "రోజుకో భగవద్గీత శ్లోకం, తెలుగు అర్థంతో."]


def pick(options, day: dt.date, shift: int = 0) -> str:
    return options[(day.toordinal() + shift) % len(options)]


def spec(title: str, needle: str, body: list[str], tags: list[str], meta: list[str], facebook: str, instagram: str, playlist=None) -> dict:
    def words(ask):
        return body + ["", ask, "", FOOT]

    out = {"title": title, "needle": needle, "description": words(SUBSCRIBE), "facebook_description": words(FOLLOW),
           "instagram_description": words(FOLLOW), "facebook_title": facebook, "instagram_title": instagram,
           "hashtags": ["#Shorts"] + meta, "meta_tags": meta, "tags": tags, "ai_voice": True, "comment": COMMENT}
    if playlist:
        out["playlist"] = playlist
    return out


def rasi(day: dt.date) -> dict:
    date, week = f"{day.day} {rd.TE_MONTHS[day.month]} {day.year}", rd.weekday(day)
    needle = f"నేటి రాశి ఫలాలు {date}"
    title = f"{needle} ⭐ " + pick(("మీ రాశికి ఎన్ని స్టార్లు?", "ధన లాభం ఏ రాశికి?", "మీ శుభ రంగు ఏది?", "ఈ రోజు ఎవరికి విజయం?"), day)
    facebook = pick((f"ఈ {week} మీ రాశి ఏం చెబుతోంది? 12 రాశుల ఫలితాలు ✨", f"{date}: ఈ రోజు అదృష్టం ఏ రాశి వైపు? ✨",
                     f"ఉద్యోగం, ధనం, ఆరోగ్యం: ఈ {week} రాశి ఫలాలు ✨"), day, 1)
    instagram = pick((f"మీ రాశికి ఈ రోజు శుభ రంగు ఇదే 🎨 {date}", f"ఈ {week} మీ రాశి స్టార్ రేటింగ్ చూడండి ⭐",
                      f"నక్షత్రాల సాక్షిగా నేటి మీ రాశి ఫలం 🌌 {date}"), day, 2)
    body = [f"{date} {week} నేటి రాశి ఫలాలు. {rd.moon_line(day)}."] + [f"• {name}: {text}" for _, name, text in rd.rows(day)]
    body += ["", rd.NOTE, f"Today rasi phalalu in Telugu, {day:%d %B %Y}: daily horoscope for all 12 rashis."]
    return spec(title, needle, body,
                ["నేటి రాశి ఫలాలు", "today rasi phalalu", "rasi phalalu telugu", "daily horoscope telugu", f"{date} రాశి ఫలాలు"],
                ["#నేటిరాశిఫలాలు", "#రాశిఫలాలు", "#TodayRasiPhalalu", "#TeluguAstrology", "#MahanaviSpirituals"], facebook, instagram)


def muhurta(day: dt.date, story: dict) -> dict:
    date, week = f"{day.day} {rd.TE_MONTHS[day.month]} {day.year}", rd.weekday(day)
    parts = {s["key"]: s["show"][0] for s in story["scenes"]}
    rows = [f"• {p['head']}: {p['big']}" for p in parts.values() if "from" in p]
    needle = f"నేటి ముహూర్తాలు {date}"
    title = f"{needle}: " + pick(("రాహు కాలం ఎప్పుడు?", "శుభ సమయం ఏది?", "ఏ సమయంలో ఏం చేయాలి?"), day)
    rahu = parts["rahu"]["big"]
    facebook = pick((f"ఈ {week} రాహు కాలం {rahu} ⏰ ఏం చేయాలి, ఏం చేయకూడదు?", f"{date}: కొత్త పని మొదలుపెట్టే ముందు ఈ సమయాలు చూడండి ⏰",
                     f"ఉద్యోగులు, వ్యాపారులు: ఈ {week} శుభ సమయాలు ⏰"), day, 1)
    instagram = pick((f"సూర్యుడి గడియారంలో నేటి ముహూర్తాలు ☀️ {date}", f"ఈ {week} అభిజిత్, అమృత కాలం ఎప్పుడో తెలుసా? ☀️",
                      f"మంచి సమయం మిస్ అవ్వకండి 🕉️ {date}"), day, 2)
    body = [f"{date} {week} నేటి ముహూర్తాలు (హైదరాబాద్, IST):"] + rows
    body += ["", "సంప్రదాయ పంచాంగ నమ్మకాల ఆధారంగా సాధారణ సమాచారం. పెట్టుబడి నిర్ణయాలు మీ పరిశీలనతోనే.",
             f"Today muhurtham in Telugu, {day:%d %B %Y}: Rahu Kalam, Yamagandam, Gulika, Durmuhurtham, Varjyam, Abhijit, Brahma Muhurtham."]
    return spec(title, needle, body,
                ["నేటి ముహూర్తాలు", "today muhurtham telugu", "rahu kalam today", "rahu kalam telugu", "brahma muhurtham telugu", "బ్రహ్మ ముహూర్తం", f"{date} ముహూర్తాలు"],
                ["#నేటిముహూర్తాలు", "#రాహుకాలం", "#TodayMuhurtham", "#Panchangam", "#MahanaviSpirituals"], facebook, instagram)


def gita(chapter: int, verse: int, sanskrit: str, meaning: str, lesson: str, hook: str) -> dict:
    where = f"{chapter}వ అధ్యాయం {verse}వ శ్లోకం"
    needle = f"భగవద్గీత {where}"
    title = f"{needle}: {hook}"
    body = [f"భగవద్గీత {where}, తెలుగు అర్థంతో.", "", sanskrit, "", f"అర్థం: {meaning}", f"నేటి పాఠం: {lesson}", "",
            f"Bhagavad Gita chapter {chapter} verse {verse} with meaning in Telugu, one sloka a day.", "",
            "జై శ్రీకృష్ణ! ఓం నమో భగవతే వాసుదేవాయ 🙏"]
    return spec(title, needle, body,
                ["భగవద్గీత", "bhagavad gita telugu", "gita sloka telugu", "bhagavad gita with meaning", needle],
                ["#భగవద్గీత", "#BhagavadGita", "#GitaSloka", "#SriKrishna", "#MahanaviSpirituals"],
                f"కురుక్షేత్రంలో అడిగిన ప్రశ్న, మన జీవితానికి పాఠం 🏹 {where}", f"రోజుకో గీతా శ్లోకం 🦚 {where}: {hook}", GITA_PLAYLIST)


def maata(topic: dict) -> dict:
    name = topic["title"]
    needle = f"మంచి మాట: {name}"
    body = [f"{needle}. ఇల్లు ప్రేమగా ఉండాలంటే నాలుగు మాటలు.", ""] + [f"• {p}" for p in topic["points"]] + ["", topic["end"], "",
            "Manchi Maata in Telugu: life advice for family and relationships."]
    return spec(f"{needle} 🏡 ఇల్లు ప్రేమగా ఉండాలంటే", needle, body,
                ["మంచి మాట", "manchi maata", "family relationships telugu", "jeevitha satyalu", "telugu life quotes"],
                ["#మంచిమాట", "#ManchiMaata", "#TeluguQuotes", "#కుటుంబం", "#MahanaviSpirituals"],
                f"{name}: ఇంట్లో శాంతి కోసం ఈ నాలుగు పనులు 🪔", f"ఈ మాటలు ప్రతి ఇంటికీ అవసరం 💛 {name}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kind", required=True, choices=("rasi", "muhurta"))
    ap.add_argument("--date", required=True)
    ap.add_argument("--story", type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    day = dt.date.fromisoformat(a.date)
    data = rasi(day) if a.kind == "rasi" else muhurta(day, json.loads(a.story.read_text(encoding="utf-8")))
    a.out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
