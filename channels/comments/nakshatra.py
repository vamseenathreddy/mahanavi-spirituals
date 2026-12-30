"""Comments that name a nakshatra under the "which god was born in your nakshatra" video get an answer that
follows that video (the owner, 2026-12-30). Gods as the video says them; adhidevata as the three-part series says.
On any other video a nakshatra name is left to the owner."""
from __future__ import annotations

import re

VIDEOS = ("DhihDniyB00", "6O35URGHCaw")  # this video on Instagram and on YouTube

# (spellings, the god the video names for it or "", adhidevata)
ROWS = (
    ("ashwini aswini ashvini asvini అశ్విని అశ్వని", "", "అశ్వినీ దేవతలు"),
    ("bharani భరణి", "", "యముడు"),
    ("kruthika krithika kritika kruttika కృత్తిక", "", "అగ్నిదేవుడు"),
    ("rohini rohni రోహిణి", "శ్రీకృష్ణుడు పుట్టిన", "ప్రజాపతి"),
    ("mrugasira mrigasira mrigashira mrugashira mrigasheersha మృగశిర", "దత్తాత్రేయుడి", "సోముడు"),
    ("arudra ardra aridra ఆరుద్ర ఆర్ద్ర", "శివుడికి ప్రీతికరమైన", "రుద్రుడు"),
    ("punarvasu punarvasi పునర్వసు", "శ్రీరాముడు పుట్టిన", "అదితి దేవి"),
    ("pushyami pushya pushyam పుష్యమి", "భరతుడు పుట్టిన", "బృహస్పతి"),
    ("ashlesha aslesha ashlesa ఆశ్లేష", "లక్ష్మణ శత్రుఘ్నులు పుట్టిన", "సర్ప దేవతలు"),
    ("makha magha maga మఖ మఘ", "", "పితృదేవతలు"),
    ("pubba purvaphalguni poorvaphalguni పుబ్బ పుబ్బా పూర్వఫల్గుణి పూర్వఫాల్గుణి పూర్వఫల్గుణీ పూర్వఫాల్గుణీ పూర్వపాల్గుణి పూర్వపాల్గుణీ", "గోదాదేవి అవతరించిన", "భగుడు"),
    ("uttara uthara uttaraphalguni ఉత్తర ఉత్తరఫల్గుణి ఉత్తరఫాల్గుణి ఉత్తరఫల్గుణీ ఉత్తరఫాల్గుణీ", "అయ్యప్ప స్వామి", "అర్యముడు"),
    ("hasta hastha హస్త", "", "సూర్యుడు (సవితృ)"),
    ("chitta chitra chiththa చిత్త చిత్తా చిత్ర", "", "త్వష్ట (విశ్వకర్మ)"),
    ("swathi swati స్వాతి", "నరసింహ స్వామి", "వాయుదేవుడు"),
    ("visakha vishakha vishaka visaka విశాఖ", "సుబ్రహ్మణ్య స్వామి", "ఇంద్రాగ్నులు"),
    ("anuradha anooradha అనూరాధ అనురాధ", "", "మిత్రుడు"),
    ("jyeshta jyeshtha jyesta jesta జ్యేష్ఠ జేష్ట", "", "ఇంద్రుడు"),
    ("moola mula moolam మూల", "హనుమంతుడి (కొన్ని సంప్రదాయాల ప్రకారం)", "నిరృతి"),
    ("purvashada poorvashada purvashadha poorvashadha పూర్వాషాఢ పూర్వాషాడ", "", "జలదేవతలు"),
    ("uttarashada utharashada uttarashadha utharashadha ఉత్తరాషాఢ ఉత్తరాషాడ", "", "విశ్వేదేవతలు"),
    ("sravanam sravana shravana shravanam శ్రవణం శ్రవణ", "వేంకటేశ్వర స్వామి", "విష్ణువు"),
    ("dhanishta dhanishtha danista dhanista ధనిష్ఠ ధనిష్ట", "", "అష్ట వసువులు"),
    ("shatabhisha satabhisha shathabhisham satabhisham shatabhisham శతభిషం శతభిష", "", "వరుణుడు"),
    ("purvabhadra poorvabhadra purvabhadrapada పూర్వాభాద్ర", "", "అజైకపాదుడు"),
    ("uttarabhadra utharabhadra uttarabhadrapada ఉత్తరాభాద్ర", "", "అహిర్బుధ్న్యుడు"),
    ("revathi revati రేవతి", "", "పూషుడు"),
)
NAMES = {spelling: row for row in ROWS for spelling in row[0].split()}
SKIP = set("nakshatram nakshatra nakshathram nakshtram nakstram star na naa my mine is in where mam madam sir andi "
           "sri shri sree jai ram rama నక్షత్రం నక్షత్రము నక్షత్రంలో నక్షత్రo నా నాది మాది లో పుట్టిన దేవుడు ఎవరు ఎవరో "
           "తెల తెలుపగలరు చెప్పండి అండి జై శ్రీ శ్రీరామ్ రామ్ mari gurinchi cheppaledu brother bro మరి గురించి చెప్పలేదు".split())


def reply(text: str) -> str:
    """The answer when the comment is only a nakshatra's name (plus greetings), else ''."""
    low = text.lower().replace("\u200c", "")
    if re.search(r"\d", low):
        return ""
    words = [w for w in re.split(r"[^a-z\u0c00-\u0c7f]+", low) if w and w not in SKIP]
    joined = "".join(words)
    if not words or (joined not in NAMES and len(set(words)) != 1):
        return ""
    row = NAMES.get(joined) or NAMES.get(words[0])
    if row is None:
        return ""
    name = row[0].split()
    telugu = next(w for w in name if not w.isascii())
    _, god, devata = row
    if god:
        return f"{telugu} {god} నక్షత్రం అండి. అధిదేవత {devata} 🙏"
    return f"{telugu} గురించి ఈ వీడియోలో చెప్పలేదండి. అధిదేవత {devata} 🙏"
