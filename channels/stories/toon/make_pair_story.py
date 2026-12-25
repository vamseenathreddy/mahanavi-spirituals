"""Story for "ఈ రెండు రాశులు కలిస్తే" (owner, 26 Dec 2026): six pairs that cover all twelve signs once. Each pair is three
and eleven signs apart (a good bhakoot) with elements that suit each other (fire with air, earth with water)."""
import json
from pathlib import Path

PAIRS = (  # first sign, second sign (0 = Mesha), strengths, promise, spoken line
    (0, 2, "ఉత్సాహం\n+ మాటకారితనం", "విసుగే ఉండదు", "మేషం, మిథునం. ఉత్సాహం, మాటకారితనం కలిసే జంట. వీళ్ల మధ్య విసుగు అనేదే ఉండదు!"),
    (1, 3, "ప్రేమ\n+ భద్రత", "ఇల్లే స్వర్గం", "వృషభం, కర్కాటకం. ప్రేమ, భద్రత కలిసే జంట. వీళ్ల ఇల్లే ఒక స్వర్గం!"),
    (4, 6, "గౌరవం\n+ సమతుల్యం", "ఒకరికొకరు వన్నె", "సింహం, తుల. గౌరవం, సమతుల్యం కలిసే జంట. ఒకరికొకరు వన్నె తెస్తారు!"),
    (5, 7, "శ్రద్ధ\n+ పట్టుదల", "అనుకున్నది సాధిస్తారు", "కన్య, వృశ్చికం. శ్రద్ధ, పట్టుదల కలిసే జంట. అనుకున్నది సాధించి చూపిస్తారు!"),
    (8, 10, "స్వేచ్ఛ\n+ కొత్త ఆలోచన", "ప్రాణ స్నేహితులు", "ధనుస్సు, కుంభం. స్వేచ్ఛ, కొత్త ఆలోచన కలిసే జంట. ప్రాణ స్నేహితుల్లా ఉంటారు!"),
    (9, 11, "బాధ్యత\n+ దయ", "చేయి వదలరు", "మకరం, మీనం. బాధ్యత, దయ కలిసే జంట. కష్టంలోనూ ఒకరి చేయి ఒకరు వదలరు!"),
)
STYLE = "a lively, warm young Telugu woman telling something delightful, full of energy and curiosity, clear, natural pace, not rushed"


def scene(key, say, head, big, small):
    mark = say.split()[0].strip(".,!?")
    return {"voice": "Aoede", "take": "pair", "key": key, "style": STYLE, "say": say,
            "show": [{"mark": mark, "head": head, "big": big, "small": small}], "marks": [mark]}


scenes = [scene("hook", "ఈ రెండు రాశులు కలిస్తే ఏమవుతుందో తెలుసా? <short pause> మీ రాశికి సరిజోడి ఏదో చూడండి!",
                "మీ సరిజోడి ఏది?", "ఈ రెండు రాశులు\nకలిస్తే?", "")]
for n, (a, b, big, small, say) in enumerate(PAIRS, 1):
    scenes.append(scene(f"p{n}", say, f"జంట {n} / 6", big, small))
scenes.append(scene("close", "ఇది రాశుల స్వభావం ప్రకారం మాత్రమే. పెళ్లికి నక్షత్రాలు, జాతకం తప్పక చూడండి. <short pause> ప్రేమ, గౌరవం ఉంటే ప్రతి జంటా మంచి జంటే!",
                    "గుర్తుంచుకోండి", "ప్రేమ, గౌరవం\nఉంటే చాలు", "పెళ్లికి జాతకం చూడాలి"))
Path("channels/stories/rashi_pairs.json").write_text(json.dumps({"title": "rashi pairs", "scenes": scenes}, ensure_ascii=False, indent=1), encoding="utf-8")
