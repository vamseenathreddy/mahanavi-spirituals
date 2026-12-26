"""Titles and descriptions for the 2027 job Shorts: each app its own, made from the story file so they say
what the video says. python3 -m channels.stories.job_2027_posts"""
import json

from channels.stories.job_2027 import M, OUT, SLUGS

EN = "Mesha Vrishabha Mithuna Karkataka Simha Kanya Tula Vrischika Dhanu Makara Kumbha Meena".split()
SIGN = "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()
EN_M = "January February March April May June July August September October November December".split()
# (YouTube, Facebook, Instagram) titles; {n} Telugu rasi, {e} English rasi
TITLES = [
    ("{n} Job 2027 🔥 కొత్త ఉద్యోగం ఎప్పుడు? | {e}", "2027లో {n} వారి Career ఎలా ఉంటుంది? 💼", "{e} Job Forecast 2027 ✨ ఈ నెలలు miss కావద్దు"),
    ("{n} ఉద్యోగం 2027 💼 Promotion ఎప్పుడు? | {e}", "{n} Career 2027 🔥 మంచి అవకాశాలు ఏ నెలల్లో?", "జీతం పెరిగే Time వచ్చిందా? 💰 {n} 2027"),
    ("{n} Career 2027 🚀 లాభాల కాలం ఎప్పుడు? | {e}", "Promotion, Salary Hike 💼 {n} వారికి 2027", "{e} Career 2027 ⭐ ఆఫర్ వచ్చే నెలలు ఇవే"),
    ("{n} Job Luck 2027 ✨ ఉద్యోగంలో మంచి నెలలు | {e}", "{n} ఉద్యోగ ఫలాలు 2027 💼 ఎప్పుడు ఊరట?", "Work pressure తగ్గేదెప్పుడు? 🤔 {n} 2027"),
    ("{n} ఉద్యోగ యోగం 2027 🔥 New Job Chance? | {e}", "2027 {n} 💼 Job మారాలా? ఆగాలా?", "{e} 2027 Career 🌟 ఓర్పుతో విజయం"),
    ("{n} Job 2027 ⚠️ ఈ నెలల్లో జాగ్రత్త | {e}", "{n} వారూ! Resign చేసే ముందు ఇది వినండి 💼", "{e} Job 2027 🔍 మంచి నెలలు, జాగ్రత్త నెలలు"),
    ("{n} Promotion యోగం 2027 🏆 | {e} Career", "{n} 2027 💼 గురుబలంతో ఉద్యోగంలో ఎదుగుదల?", "Promotion కోసం wait చేస్తున్నారా? ✨ {n} 2027"),
    ("{n} Career 2027 💪 పోటీలో విజయం ఎప్పుడు? | {e}", "Interview, Exams 2027 🎯 {n} వారికి ఇలా", "{e} 2027 Job Luck 🔥 పోటీలో మీరే"),
    ("{n} ఉద్యోగం 2027 🌟 భాగ్యం ఎప్పుడు? | {e}", "{n} Job 2027 💼 ఆగిన పనులు కదిలేదెప్పుడు?", "{e} Career 2027 ✨ భాగ్యం తోడయ్యే నెలలు"),
    ("{n} Job 2027 💼 Transfer, Promotion ఎప్పుడు? | {e}", "2027లో {n} Career: నిలకడే గెలుపు 🏆", "Transfer అవుతుందా? 🏡 {n} ఉద్యోగం 2027"),
    ("{n} Career 2027 🔥 పెద్ద ఊరట! New Job? | {e}", "{n} వారికి 2027లో Job Good News? 💼", "{e} 2027 🚀 ధైర్యంగా అడుగు వేసే నెలలు"),
    ("{n} ఉద్యోగం 2027 🙏 Job నిలుస్తుందా? | {e}", "{n} Job 2027 💼 క్రమశిక్షణే రక్ష", "{e} Career 2027 🌊 ఏ నెలల్లో కొత్త పిలుపు?"),
]


def posts(i: int, slug: str) -> dict:
    d = json.loads((OUT / f"{slug}.json").read_text(encoding="utf-8"))
    sc = d["screen"]
    name = d["title"].replace(" ఉద్యోగం 2027", "")
    e, sign = EN[i], SIGN[i]
    good = ", ".join(M[m - 1] for m in sc["lucky_months"])
    care = ", ".join(M[m - 1] for m in sc["care_months"])
    good_en = ", ".join(EN_M[m - 1] for m in sc["lucky_months"])
    care_en = ", ".join(EN_M[m - 1] for m in sc["care_months"])
    things = ", ".join(c[1] for c in sc["cards"])
    tips = [f"• {r[1]}: {r[2]}" for r in sc["rows"]]
    sky = " | ".join(p[1] for p in sc["planets"])
    remedy = "; ".join(sc["remedy_lines"]) + ", " + " ".join(sc["mantra"])
    yt, fb, ig = (t.format(n=name, e=e) for t in TITLES[i])
    note = "చంద్ర రాశి ఆధారంగా చెప్పే సాధారణ ఫలితం, వ్యక్తిగత జాతకం కాదు."
    tag = f"#{e}Rasi2027"
    return {
        "title": yt, "needle": yt.split(" | ")[0],
        "description": [
            f"{name} ఉద్యోగం 2027 | {e} Rasi Job and Career 2027 in Telugu. కొత్త ఉద్యోగం, Promotion, జీతం ఎప్పుడు? ఒక్క నిమిషంలో వినండి 🔊", "",
            f"✨ ఉద్యోగానికి మంచి నెలలు: {good}", f"💼 అవకాశాలు: {things}", f"🪐 {sky}", f"⚠️ {sc['care_sub']}. ఓపిక పట్టాల్సిన నెలలు: {care}",
            *tips, f"🙏 పరిహారం: {remedy}", "", note, "",
            f"{sign} career horoscope 2027: good months for job are {good_en}. Go slow in {care_en}.", "",
            "మిగతా రాశుల 2027 ఉద్యోగ ఫలితాల కోసం సబ్‌స్క్రైబ్ చేయండి 🔔", "",
            f"{name} ఉద్యోగం 2027, {e} job 2027, {sign} career 2027 Telugu, 2027 rasi phalalu, ఉద్యోగ యోగం 2027, promotion 2027"],
        "hashtags": ["#Shorts", tag, "#Job2027", "#ఉద్యోగం", "#రాశిఫలాలు2027", "#MahanaviSpirituals"],
        "tags": [f"{e.lower()} rasi job 2027", f"{name} ఉద్యోగం 2027", f"{e.lower()} rasi 2027", f"{sign.lower()} career 2027", "job horoscope 2027 telugu",
                 "promotion 2027", "ఉద్యోగ యోగం 2027", "2027 rasi phalalu", "రాశి ఫలాలు 2027", "telugu astrology", "career rashi phalalu"],
        "facebook_title": fb,
        "facebook_description": [
            f"{name} రాశి వారికి 2027లో ఉద్యోగ జీవితం ఎలా ఉండబోతోంది? 💼", "",
            f"👉 కలిసొచ్చే నెలలు: {good}", f"👉 ఎదురుచూసేవి: {things}", f"👉 కాస్త నెమ్మదిగా ఉండాల్సిన నెలలు: {care}", "",
            "ఆఫీసులో గుర్తుంచుకోవాల్సినవి:", *tips, "", f"🙏 {remedy}", "", f"{e} job horoscope 2027 in Telugu.", note, "",
            "ఇలాంటి వీడియోల కోసం Mahanavi Spirituals పేజీని ఫాలో అవ్వండి."],
        "instagram_title": ig,
        "instagram_description": [
            f"{name} • Career 2027", "", f"✅ Good months: {good_en}", f"⏳ Go slow: {care_en}", f"🪐 {sc['care_sub']}", f"🙏 {' '.join(sc['mantra'])}", "",
            f"ఉద్యోగం, promotion, salary గురించి {sign} వారికి simple guidance. పూర్తిగా వినండి 🔊", note, "", "Follow for more 2027 rasi videos."],
        "meta_tags": [tag, "#Job2027", "#CareerHoroscope", "#ఉద్యోగం", "#రాశిఫలాలు", "#TeluguAstrology", "#MahanaviSpirituals"],
        "localizations": {"en": {"title": f"{e} ({sign}) Job and Career 2027 | Telugu",
                                 "description": f"{sign} career 2027 in Telugu: good months {good_en}. Go slow in {care_en}. A general reading by Moon sign."}},
        "playlist": ["ఉద్యోగం 2027 | Job and Career 2027 by Rashi", "2027 ఉద్యోగ ఫలాలు: 12 రాశులు. 2027 job and career forecast for all 12 rashis in Telugu."],
        "comment": "మీరు ఉద్యోగం చేస్తున్నారా, వెతుకుతున్నారా? కామెంట్‌లో చెప్పండి 🙏",
        "ai_voice": True,
    }


if __name__ == "__main__":
    for i, slug in enumerate(SLUGS):
        p = posts(i, slug)
        assert len(p["title"]) <= 78, (slug, len(p["title"]))
        (OUT / f"{slug}_post.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written")
