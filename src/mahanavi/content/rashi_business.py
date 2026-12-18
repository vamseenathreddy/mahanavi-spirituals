"""2027 business outlook per rashi (Telugu, one card for all 12): which businesses suit the rashi, which months look good,
which months need care, and one friendly tip. Months come from the same real transit scores as the yearly rashi Short
(content.rashi_year). General results by Moon sign, never a personal horoscope. Wording is positive and addressed to the reader."""
from __future__ import annotations

from mahanavi.content import rashi_year as ry

BUSINESS = [
    "ఇంజినీరింగ్, నిర్మాణం, రియల్ ఎస్టేట్",
    "బంగారం, వస్త్రాలు, ఆహార వ్యాపారం",
    "ఆన్‌లైన్ వ్యాపారం, మీడియా, ట్రేడింగ్",
    "హోటల్, పాల ఉత్పత్తులు, క్యాటరింగ్",
    "కన్సల్టింగ్, ఈవెంట్స్, ప్రభుత్వ కాంట్రాక్టులు",
    "మెడికల్, అకౌంటింగ్, సేవా రంగం",
    "ఫ్యాషన్, బ్యూటీ, ఇంటీరియర్",
    "ఫార్మసీ, పరిశోధన, బీమా",
    "విద్య, ట్రావెల్, ఆర్థిక సలహా",
    "తయారీ, వ్యవసాయం, రవాణా",
    "ఐటీ, ఎలక్ట్రానిక్స్, టెక్ సేవలు",
    "ఆధ్యాత్మికం, ఆరోగ్యం, ఆహార ఉత్పత్తులు",
]
TIPS = [
    "పెట్టుబడికి ముందు లెక్కలు చూసుకోండి",
    "ఖర్చులను ప్లాన్ ప్రకారం ఉంచండి",
    "ఒప్పందాలను రాతపూర్వకంగా చేసుకోండి",
    "చేతిలో కొంత నగదు నిల్వ ఉంచుకోండి",
    "భాగస్వాములతో స్పష్టంగా మాట్లాడండి",
    "చిన్న వివరాలను రెండుసార్లు చూడండి",
    "పెద్ద నిర్ణయాలకు సలహా తీసుకోండి",
    "అప్పు తీసుకునే ముందు బాగా ఆలోచించండి",
    "ఒక్కో పని పూర్తి చేస్తూ ముందుకు సాగండి",
    "ఆరోగ్యాన్ని, విశ్రాంతిని చూసుకోండి",
    "కొత్త సాంకేతికతను ముందు పరీక్షించండి",
    "లాభాలను సురక్షితంగా దాచుకోండి",
]


def build(rashi: int) -> dict:
    c = ry.build(rashi)
    ms = c["months"]
    order = sorted(range(12), key=lambda i: (-ms[i]["score"], i))
    good = [i for i in order if ms[i]["stars"] >= 4][:3]
    good = good + [i for i in order if i not in good][: max(0, 2 - len(good))]   # at least two good months on the card
    low = sorted(range(12), key=lambda i: (ms[i]["score"], i))
    care = [i for i in low if ms[i]["stars"] <= 2][:2] or low[:1]
    names = lambda ix: ", ".join(ms[i]["month_te"] for i in sorted(ix))
    return {"rashi": rashi, "disp": c["disp"], "name_en": c["name_en"], "business": BUSINESS[rashi], "good": names(good),
            "care": names(care), "tip": TIPS[rashi]}


# ---- single-rashi business card (owner 2026-12-18: one rashi per card, Mesha first, shown for approval before posting) ----
BIZ_LIST = {0: ["ఇంజినీరింగ్, ఫ్యాబ్రికేషన్", "నిర్మాణ రంగం", "రియల్ ఎస్టేట్", "వాహనాలు, మెషినరీ", "ఫిట్‌నెస్, స్పోర్ట్స్"]}
TIPS3 = {0: ["పెట్టుబడికి ముందు లెక్కలు చూసుకోండి"]}
# ruling planet (rashi adhipati) of Mesha..Meena, and whom to be careful with (owner 2026-12-18; Telugu to be proofread by the owner)
LORD = ["కుజుడు", "శుక్రుడు", "బుధుడు", "చంద్రుడు", "సూర్యుడు", "బుధుడు", "శుక్రుడు", "కుజుడు", "గురుడు", "శని", "శని", "గురుడు"]
PEOPLE = {0: ["తొందరపెట్టి వెంటనే సంతకం కోరే వారితో జాగ్రత్తగా ఉండండి",
              "తక్కువ సమయంలో ఎక్కువ లాభం అని ఆశ చూపే వారితో జాగ్రత్తగా ఉండండి"]}
PEOPLE_DEFAULT = ["తొందరపెట్టి నిర్ణయాలు తీసుకోమనే వారితో జాగ్రత్తగా ఉండండి", "ఒప్పందాలను రాతపూర్వకంగా చేయని వారితో జాగ్రత్తగా ఉండండి"]
BIZ_PHRASE = {          # two wordings per level, alternated by month so a card does not repeat one line
    5: ["విస్తరణకు, కొత్త ప్రారంభాలకు అనుకూలం", "కొత్త ప్రణాళికలకు ఇదే మంచి సమయం"],
    4: ["లాభాలు పెరిగే నెల", "కొత్త ఒప్పందాలకు మంచి సమయం"],
    3: ["స్థిరంగా సాగే నెల", "పనులు క్రమంగా ముందుకు సాగుతాయి"],
    2: ["ఖర్చులపై కొంచెం దృష్టి పెట్టండి", "ఆచితూచి అడుగులు వేయండి"],
    1: ["పెద్ద నిర్ణయాలను కొంచెం ఆలస్యం చేయండి", "ఓపికతో ఎదురుచూసే నెల"],
}


def one(rashi: int) -> dict:
    c = ry.build(rashi)
    ms = c["months"]
    low = sorted(range(12), key=lambda i: (ms[i]["score"], i))
    care = [i for i in low if ms[i]["stars"] <= 2][:2] or low[:1]
    tips = list(TIPS3.get(rashi, [TIPS[rashi]]))
    # one month reads "జూన్ నెలలో", two or more read "ఏప్రిల్, డిసెంబర్ నెలల్లో" (Tula and Vrishchika have a single care month)
    tips.append(f"{', '.join(ms[i]['month_te'] for i in sorted(care))} {'నెలలో' if len(care) == 1 else 'నెలల్లో'} పెద్ద ఖర్చులను ఆలోచించి చేయండి")
    return {"rashi": rashi, "disp": c["disp"], "name_en": c["name_en"], "care_months": [ms[i]["month_te"] for i in sorted(care)],
            "business": BIZ_LIST.get(rashi) or [b.strip() for b in BUSINESS[rashi].split(",")],
            "months": [{"month_te": m["month_te"], "stars": m["stars"], "score": m["score"], "phrase": BIZ_PHRASE[m["stars"]][i % 2]} for i, m in enumerate(ms)],
            "tips": tips, "lord": LORD[rashi], "people": PEOPLE.get(rashi, PEOPLE_DEFAULT)}
