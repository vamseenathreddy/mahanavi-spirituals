"""An own title for each live business Short (owner, 18 Dec 2026, 15:46 IST: "You kept all title adrustam gattiga only ?") and the tool that
puts them on YouTube. Nothing here talks to YouTube: a small fake channel stands in for it."""
from __future__ import annotations

import copy
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml

from mahanavi.content import rashi_business as rb
from mahanavi.content import rashi_business_seo as seo
from mahanavi.content.branding import brand_title
from mahanavi.publishers.recent_titles import is_posted
from mahanavi.scripts import retitle_rashi_business as rt

PROPOSED = {      # the 11 titles shown to the owner at 15:46 IST on 18 Dec 2026
    1: "2027లో వృషభ రాశికి అదృష్టం గట్టిగా కొడుతుంది! లక్ష్మీదేవి తలుపు తట్టినట్లే",
    2: "మిథున రాశి వారికి లక్ష్మీదేవి తలుపు తట్టినట్లే! 2027 వ్యాపారంలో అదృష్టం",
    3: "2027లో కర్కాటక రాశికి లక్ష్మీదేవి తలుపు తట్టే నెల ఏది?",
    4: "2027లో సింహ రాశి వారికి అదృష్టం కలిసొచ్చే నెల ఏది?",
    5: "2027లో కన్య రాశికి లక్ష్మీదేవి తలుపు తట్టే నెల ఏది?",
    6: "మీ తుల రాశికి 2027లో అదృష్టం గట్టిగా కొడుతుంది! వ్యాపారంలో లాభాల నెల ఇదే",
    7: "లక్ష్మీదేవి తలుపు తట్టినట్లే! 2027లో వృశ్చిక రాశి వారికి వ్యాపారంలో అదృష్టం",
    8: "2027లో ధనుస్సు రాశి వారికి అదృష్టం కలిసొచ్చే నెల ఏది?",
    9: "మీ మకర రాశికి 2027లో అదృష్టం గట్టిగా కొడుతుంది! వ్యాపారంలో లాభాల నెల ఇదే",
    10: "కుంభ రాశి వారికి లక్ష్మీదేవి తలుపు తట్టినట్లే! 2027 వ్యాపారంలో అదృష్టం",
    11: "మీన రాశి వారికి 2027లో అదృష్టం గట్టిగా కొడుతుంది! ఏ నెలలో లాభాలు?",
}


# ---------------------------------------------------------------- the titles


def test_every_rashi_from_vrushabha_has_the_title_the_owner_was_shown_and_mesha_has_none() -> None:
    assert {r: seo.variant_title(r) for r in range(1, 12)} == PROPOSED
    assert seo.variant_title(0) is None                                                   # Mesha keeps its question title


def test_the_eleven_titles_differ_fit_and_use_the_owners_lines() -> None:
    titles = [seo.variant_title(r) for r in range(1, 12)]
    assert len(set(titles)) == 11
    for r, t in zip(range(1, 12), titles):
        assert rb.one(r)["disp"] in t and "2027" in t
        assert len(t) <= 78 and len(brand_title(t)) <= 100 and brand_title(t).endswith("Mahanavi Spirituals")
        assert "అదృష్టం" in t or "లక్ష్మీదేవి తలుపు" in t                                      # still the owner's kind of title
        assert "\u2014" not in t and "\u2013" not in t
        assert not any(w in t for w in ("ఫలితాలు", "ఫలాలు", "Horoscope", "Phalalu"))        # never the yearly rashi Shorts' wording
    assert len({t.split()[0] for t in titles}) >= 5                                       # the openings differ, which is what Studio and the feed show


def test_a_rashi_whose_best_month_is_below_five_stars_is_not_promised_that_luck_hits_hard() -> None:
    modest = [r for r in range(1, 12) if max(m["stars"] for m in rb.one(r)["months"]) < 5]
    assert modest == [3, 4, 5, 8]                                                          # Karkataka, Simha, Kanya, Dhanussu
    for r in modest:
        t = seo.variant_title(r)
        assert seo.HOOK_LUCK[:-1] not in t and t.endswith("నెల ఏది?")


def test_title_for_vrushabha_is_the_one_already_live() -> None:
    assert seo.variant_title(1) == seo.labels(1)[1]


# ---------------------------------------------------------------- the duplicate guards


def test_guards_know_the_first_luck_title_and_the_own_title_of_every_rashi() -> None:
    for r in range(1, 12):
        needles = seo.needles(r)
        assert seo.labels(r)[0] in needles and seo.variant_title(r) in needles and seo.question_needle(r) in needles
        assert is_posted([brand_title(seo.labels(r)[1])], *needles)                         # posted with the first luck title
        assert is_posted([brand_title(seo.variant_title(r))], *needles)                     # posted with its own title
    assert seo.needles(0) == [seo.question_needle(0)]                                      # Mesha is unchanged


def test_no_needle_of_one_rashi_matches_the_live_title_of_another() -> None:
    for a in range(12):
        for b in range(12):
            if a == b:
                continue
            for title in ([seo.labels(b)[1]] + ([seo.variant_title(b)] if seo.variant_title(b) else [])):
                assert not is_posted([brand_title(title)], *seo.needles(a)), (a, b, title)


# ---------------------------------------------------------------- the tool, against a fake channel


class _Req:
    def __init__(self, fn):
        self.fn = fn

    def execute(self):
        return self.fn()


class FakeYT:
    """A tiny YouTube channel: an uploads list (newest first) and videos with a snippet, localizations and status. update() behaves like YouTube:
    a part that is sent REPLACES what was stored, so a field left out of the body is lost."""

    def __init__(self, videos: dict[str, dict], fail: dict[int, Exception] | None = None, ignore_updates: bool = False):
        self.videos_, self.updates, self.fail, self.ignore = videos, [], fail or {}, ignore_updates

    def channels(self):
        return self

    def playlistItems(self):
        return self

    def videos(self):
        return self

    def list(self, **kw):
        if kw.get("mine"):
            return _Req(lambda: {"items": [{"contentDetails": {"relatedPlaylists": {"uploads": "UP"}}}]})
        if "playlistId" in kw:
            items = [{"snippet": {"title": v["snippet"]["title"], "resourceId": {"videoId": i}}, "status": v["status"]} for i, v in self.videos_.items()]
            return _Req(lambda: {"items": items})
        return _Req(lambda: {"items": [{"id": kw["id"], **copy.deepcopy(self.videos_[kw["id"]])}]})            # a fresh copy, as YouTube sends it

    def update(self, part, body):
        def go():
            n = len(self.updates)
            self.updates.append((part, body))
            if n in self.fail:
                raise self.fail[n]
            if not self.ignore:
                v = self.videos_[body["id"]]
                v["snippet"] = dict(body["snippet"])
                if "localizations" in part:
                    v["localizations"] = body["localizations"]
            return {}
        return _Req(go)


def _channel(**kw) -> FakeYT:
    """The channel as it is on 18 Dec 2026: Mesha with the question title, rashis 1 to 11 with the first luck title, and an unrelated Short."""
    vids: dict[str, dict] = {"other": {"snippet": {"title": "ఈరోజు రాహు కాలం | Mahanavi Spirituals"}, "status": {"privacyStatus": "public"}}}
    for r in range(11, 0, -1):
        title = brand_title(seo.labels(r)[1])
        vids[f"vid{r}"] = {
            "snippet": {"title": title, "description": f"description {r}", "tags": ["a", "b"], "categoryId": "22", "defaultLanguage": "te",
                        "defaultAudioLanguage": "te", "publishedAt": "2026-12-18T09:41:07Z", "thumbnails": {"high": {}}, "channelId": "UC"},
            "localizations": {"en": {"title": seo.english_title(r), "description": f"english {r}"}, "te": {"title": title, "description": f"description {r}"}},
            "status": {"privacyStatus": "public"}}
    vids["mesha"] = {"snippet": {"title": brand_title(seo.labels(0)[1])}, "status": {"privacyStatus": "public"}}
    return FakeYT(vids, **kw)


def _run(yt, apply: bool, rashis: list[int] | None = None):
    out: list[str] = []
    code = rt.run(yt, rashis or rt.ALL_RASHIS, apply, say=out.append)
    return code, "\n".join(out)


def test_dry_run_reads_and_prints_but_changes_nothing() -> None:
    yt = _channel()
    code, out = _run(yt, apply=False)
    assert code == 0 and yt.updates == []
    assert "Mode: DRY RUN" in out and "Summary: 10 to change, 1 already set, 0 problem(s)." in out
    assert "Rashi 2 (Mithuna) vid2 [public]" in out and f"now: {brand_title(seo.labels(2)[1])}" in out
    assert f"new: {brand_title(PROPOSED[2])} (" in out


def test_apply_changes_only_the_title_and_the_telugu_localization_title() -> None:
    yt = _channel()
    before = copy.deepcopy(yt.videos_)
    code, out = _run(yt, apply=True)
    assert code == 0 and "Summary: 10 changed, 1 already set, 0 problem(s)." in out and len(yt.updates) == 10
    for r in range(2, 12):
        v, b = yt.videos_[f"vid{r}"], before[f"vid{r}"]
        new = brand_title(PROPOSED[r])
        assert v["snippet"]["title"] == new and v["localizations"]["te"]["title"] == new
        for k in ("description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage"):
            assert v["snippet"][k] == b["snippet"][k], (r, k)                              # nothing but the title is touched
        assert v["localizations"]["en"] == b["localizations"]["en"]                        # the English version is left as it is
        assert v["localizations"]["te"]["description"] == b["localizations"]["te"]["description"]
        assert v["status"] == {"privacyStatus": "public"}
    assert yt.videos_["vid1"] == before["vid1"] and yt.videos_["mesha"] == before["mesha"]  # Vrushabha already has it, Mesha is never touched
    assert yt.videos_["other"] == before["other"]
    part, body = yt.updates[0]
    assert part == "snippet,localizations" and set(body) == {"id", "snippet", "localizations"}
    assert set(body["snippet"]) <= set(rt.WRITABLE_SNIPPET)                                # only writable fields go back to YouTube


def test_running_it_twice_changes_nothing_the_second_time() -> None:
    yt = _channel()
    assert _run(yt, apply=True)[0] == 0
    code, out = _run(yt, apply=True)
    assert code == 0 and len(yt.updates) == 10 and "Summary: 0 changed, 11 already set, 0 problem(s)." in out


def test_a_missing_or_doubled_video_is_reported_and_skipped_not_guessed() -> None:
    yt = _channel()
    del yt.videos_["vid4"]
    yt.videos_["vid6b"] = {**yt.videos_["vid6"], "snippet": dict(yt.videos_["vid6"]["snippet"])}       # a second Tula Short
    code, out = _run(yt, apply=True)
    assert code == 1
    assert "Rashi 4 (Simha): PROBLEM, 0 matching videos" in out and "Rashi 6 (Tula): PROBLEM, 2 matching videos" in out
    assert yt.videos_["vid6"]["snippet"]["title"] == brand_title(seo.labels(6)[1])
    assert yt.videos_["vid5"]["snippet"]["title"] == brand_title(PROPOSED[5])               # the others still went through
    assert "2 problem(s)" in out


def test_the_quota_running_out_stops_the_run_with_code_2_and_leaves_the_rest_alone() -> None:
    yt = _channel(fail={2: RuntimeError("HttpError 403 quotaExceeded")})
    code, out = _run(yt, apply=True)
    assert code == 2 and len(yt.updates) == 3 and "Stopped: YouTube's quota" in out
    assert yt.videos_["vid2"]["snippet"]["title"] == brand_title(PROPOSED[2]) and yt.videos_["vid3"]["snippet"]["title"] == brand_title(PROPOSED[3])
    assert yt.videos_["vid4"]["snippet"]["title"] == brand_title(seo.labels(4)[1])         # the third update failed, nothing after it was tried
    assert yt.videos_["vid5"]["snippet"]["title"] == brand_title(seo.labels(5)[1])


def test_another_failure_is_reported_and_the_rest_continue() -> None:
    yt = _channel(fail={1: ValueError("boom")})
    code, out = _run(yt, apply=True)
    assert code == 1 and len(yt.updates) == 10 and "FAILED: ValueError: boom" in out and "1 problem(s)" in out
    assert yt.videos_["vid11"]["snippet"]["title"] == brand_title(PROPOSED[11])


def test_a_title_that_did_not_stick_is_reported() -> None:
    yt = _channel(ignore_updates=True)
    code, out = _run(yt, apply=True, rashis=[2])
    assert code == 1 and "CHECK FAILED" in out


def test_only_the_asked_rashis_are_touched() -> None:
    yt = _channel()
    code, _ = _run(yt, apply=True, rashis=[2, 3])
    assert code == 0 and len(yt.updates) == 2 and yt.videos_["vid4"]["snippet"]["title"] == brand_title(seo.labels(4)[1])


@pytest.mark.parametrize("arg", ["0", "12", "x", "2,,13"])
def test_main_refuses_rashis_it_must_not_touch(arg: str, capsys) -> None:
    with patch.object(rt, "YouTubeShortsUploader") as up:
        assert rt.main(["--rashi", arg]) == 1
    assert "--rashi" in capsys.readouterr().err
    up.assert_not_called()


# ---------------------------------------------------------------- the workflow


def test_the_workflow_is_a_dry_run_unless_apply_is_ticked() -> None:
    wf = yaml.safe_load(Path(".github/workflows/retitle-rashi-business.yml").read_text(encoding="utf-8"))
    ins = wf[True]["workflow_dispatch"]["inputs"]
    assert ins["apply"]["type"] == "boolean" and ins["apply"]["default"] is False
    assert wf["concurrency"]["group"] != "post-rashi-business"                                # a morning ping must never replace a waiting retitle
    step = next(s for s in wf["jobs"]["retitle-rashi-business"]["steps"] if s.get("name") == "Show or change the titles")
    assert "inputs." not in step["run"] and step["env"]["APPLY"] == "${{ inputs.apply }}"       # inputs reach the script through env, not pasted into it
    assert "--apply" in step["run"] and 'if [ "$APPLY" = "true" ]' in step["run"]
