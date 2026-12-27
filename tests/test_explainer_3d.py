import json
from datetime import datetime, timezone

import pytest

from mahanavi.scripts import post_explainer_3d as P
from mahanavi.video import explainer_3d as E
from mahanavi.video import explainer_3d_assets as A

SAMPLE = E.DIR / "sample-dns.json"


def test_every_3d_file_is_valid():
    files = list(E.DIR.glob("*.json"))
    assert SAMPLE in files
    for path in files:
        assert E.check(json.loads(path.read_text(encoding="utf-8"))) == [], path.name


@pytest.mark.parametrize(("change", "word"), [
    (lambda g: g["scenes"][1].update(set="spiral"), "unknown set"),
    (lambda g: g["scenes"][1]["beats"][0]["do"].append({"act": "key", "text": "x", "at": "words nobody says"}), "not spoken"),
    (lambda g: g["scenes"][1]["beats"][0]["do"].append({"act": "wobble"}), "unknown act"),
    (lambda g: g.update(sources=[]), "sources"),
    (lambda g: g["scenes"][0]["beats"][0].update(say="Too short " * 200), "words"),
    (lambda g: g["scenes"][2]["data"].update(image="nothing"), "not in assets"),
])
def test_check_finds_mistakes(change, word):
    g = json.loads(SAMPLE.read_text(encoding="utf-8"))
    change(g)
    assert any(word in b for b in E.check(g))


def _meta(code, name, limits=""):
    return {"License": {"value": code}, "LicenseShortName": {"value": name}, "Restrictions": {"value": limits}}


def test_only_free_photo_licences_pass():
    assert A.licence_ok(_meta("cc-by-4.0", "CC BY 4.0"))[0] and A.licence_ok(_meta("cc0", "CC0"))[0] and A.licence_ok(_meta("pd", "Public domain"))[0]
    for m in (_meta("cc-by-sa-4.0", "CC BY-SA 4.0"), _meta("cc-by-nc-2.0", "CC BY-NC 2.0"), _meta("cc-by-nd-2.0", "CC BY-ND 2.0"), _meta("gfdl", "GFDL"), _meta("cc-by-4.0", "CC BY 4.0", "personality"), {}):
        assert not A.licence_ok(m)[0]


def test_terminal_refuses_anything_but_plain_commands():
    for cmd in ("rm -rf /", "dig x; rm y", "curl a | sh", "echo $HOME"):
        with pytest.raises(RuntimeError):
            A.terminal("t", {"run": cmd})


def test_visibility():
    now = datetime(2026, 12, 23, 6, 0, tzinfo=timezone.utc)
    assert P.visibility(False, "2026-12-23T09:00:00Z", now)["privacyStatus"] == "unlisted"
    later = P.visibility(True, "2026-12-23T09:00:00Z", now)
    assert later["privacyStatus"] == "private" and later["publishAt"] == "2026-12-23T09:00:00Z"
    assert P.visibility(True, "2026-12-23T06:05:00Z", now) == {"privacyStatus": "public", "selfDeclaredMadeForKids": False}


def test_review_catches_a_broken_video(tmp_path):
    import subprocess
    (tmp_path / "timeline.json").write_text(json.dumps({"total": 16.0}), encoding="utf-8")
    for name, v, a, broken in (("good.mp4", "testsrc=s=320x180:r=10:d=16", "sine=440:d=16,volume=2.2", False), ("bad.mp4", "testsrc=s=320x180:r=10:d=6,tpad=stop=100:stop_mode=add:color=black", "sine=440:d=6,volume=2.2,apad=pad_dur=10", True)):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", v, "-f", "lavfi", "-i", a, "-pix_fmt", "yuv420p", str(tmp_path / name)], check=True)
        found = E.review(tmp_path, tmp_path / name, tmp_path / ("rv_" + name))
        assert any("black" in x for x in found) == broken and any("silence" in x for x in found) == broken, found


def test_parts_cover_every_frame_once():
    js = {"total": 100.0, "scenes": [{"set": "earth", "start": 0, "end": 60}, {"set": "datacenter", "start": 60, "end": 100}]}
    n = E.machines(js)
    cuts = [E.bounds(js, k, n) for k in range(n)]
    assert cuts[0][0] == 0 and cuts[-1][1] == 3000 and all(a[1] == b[0] and a[1] > a[0] for a, b in zip(cuts, cuts[1:]))
    assert cuts[0][1] - cuts[0][0] > 2 * (cuts[-1][1] - cuts[-1][0])


def _browser_or_skip():
    pw = pytest.importorskip("playwright.sync_api")
    try:
        with pw.sync_playwright() as p:
            p.chromium.launch().close()
    except Exception:  # noqa: BLE001
        pytest.skip("no browser on this machine")


def test_every_scene_type_draws_a_picture(tmp_path):
    _browser_or_skip()
    from PIL import Image, ImageStat
    say = "First look at the whole thing, then watch what happens to this one part."
    B = lambda shot, *do: {"say": say, "shot": shot, "do": list(do)}  # noqa: E731
    g = json.loads(SAMPLE.read_text(encoding="utf-8"))
    g["scenes"] = [
        {"set": "earth", "data": {"sun": [10, 60], "points": [{"id": "a", "lat": 17, "lon": 78}], "sats": [{"id": "s", "lat": 10, "lon": 62, "alt": .4}], "swarm": {"n": 200}}, "beats": [B({"sat": "s"}, {"act": "label", "on": "s", "label": "Satellite", "at": "First"}, {"act": "arc", "from": "s", "to": "a", "at": "watch"})]},
        {"set": "chip", "data": {"memory": 4}, "beats": [B("whole", {"act": "light", "on": "die", "at": "First"}, {"act": "flow", "from": "memory", "to": "die", "at": "then"}, {"act": "open", "at": "watch"})]},
        {"set": "layers", "data": {"layers": [{"id": x, "look": x} for x in ("metal", "glass", "carbon", "crystal", "copper", "circuit", "pixels")]}, "beats": [B("whole", {"act": "open", "at": "First"}, {"act": "light", "on": "carbon", "at": "watch"})]},
        {"set": "compare", "data": {"items": [{"id": "a", "label": "Old", "value": 3}, {"id": "b", "label": "New", "value": 9}]}, "beats": [B("front", {"act": "grow", "at": "First"}, {"act": "label", "on": "b", "label": "3 times", "at": "watch"})]},
        {"set": "cards", "data": {"items": [{"id": "a", "icon": "server", "title": "One"}, {"id": "b", "icon": "lock", "title": "Two", "sub": "words"}]}, "beats": [B("front", {"act": "show", "on": ["a", "b"], "at": "First"}, {"act": "tick", "on": "b", "at": "watch"})]},
        *[s for s in g["scenes"] if s["set"] in ("keys", "photo")][:2], *[s for s in g["scenes"] if s["data"].get("device") in ("paper", "monitor", "laptop", "phone")][:4], *[s for s in g["scenes"] if s["set"] == "datacenter"][:1]]
    bad = [x for x in E.check(g) if "narration" not in x and "aha" not in x and "title" not in x and "in a row" not in x]
    assert bad == []
    g["length"] = "short"
    (tmp_path / "x.json").write_text(json.dumps(g), encoding="utf-8")
    m = E._stand_ins(g, tmp_path)  # noqa: SLF001
    js = E.timeline(E.voice(g, tmp_path, True), m)
    (tmp_path / "timeline.json").write_text(json.dumps(js), encoding="utf-8")
    b = E.Browser(tmp_path, .25)
    for i, s in enumerate(js["scenes"]):
        p = tmp_path / f"s{i}.jpg"
        b.shot(s["start"] + (s["end"] - s["start"]) * .7, p)
        assert ImageStat.Stat(Image.open(p).convert("L")).stddev[0] > 12, (i, s["set"])
    b.close()


def test_the_voice_is_given_its_own_spelling_and_timings_stay_on_the_script():
    script = "Subscribe to Reddy Linux. Reddy Linux again."
    said, back = E._spoken(script)  # noqa: SLF001
    assert said == "Subscribe to Red-dee Linux. Red-dee Linux again."
    for word in ("Subscribe", "Linux", "again"):
        assert back(said.rindex(word)) == script.rindex(word)
    assert back(said.index("Red-dee")) == script.index("Reddy") and back(said.index("Red-dee") + 5) == script.index("Reddy")


def test_offline_build_times_acts_to_words_and_renders(tmp_path):
    _browser_or_skip()
    js = E.make(SAMPLE, tmp_path / "w", fake=True)
    assert abs(js["total"] - E.duration(tmp_path / "w/sound.wav")) < .1 and 200 < js["total"] < 340
    ends = 0.0
    for s in js["scenes"]:
        assert s["start"] == pytest.approx(ends, abs=.01)
        ends = s["end"]
        for a in s["acts"]:
            assert s["start"] <= a["t"] < a["until"] and a["t"] < s["end"]
    marks = [t for t, _ in js["chapters"]]
    assert marks[0] == 0 and all(b - a >= 10 for a, b in zip(marks, marks[1:]))
    g = json.loads(SAMPLE.read_text(encoding="utf-8"))
    m = json.loads((tmp_path / "w/assets.json").read_text(encoding="utf-8"))
    for k, p in m["photos"].items():
        p["file"] = g["assets"]["photos"][k]["commons"]
    title, desc, tags = P.metadata(g, js["chapters"], m["photos"], m["pages"])
    assert len(title) <= 100 and len(desc) < 5000 and "http" not in desc and "Photos, cropped and animated" in desc and tags
    b = E.Browser(tmp_path / "w", .25)
    b.shot(3.0, tmp_path / "a.jpg")
    b.shot(js["scenes"][6]["start"] + 6, tmp_path / "b.jpg")
    for s in js["scenes"]:      # the owner's rule: nothing sways. In each beat the camera may glide once and then only keep going
        for q in s["beats"]:
            ts = [q["start"] + .1 * k for k in range(int((q["end"] - q["start"]) / .1))]
            r = [sum((p[i + 1] - p[i + 4]) ** 2 for i in range(3)) ** .5 for p in b.pg.evaluate("t => window.path(t)", ts)]
            up = [y > x for x, y in zip(r, r[1:]) if abs(y - x) / x > 2e-4]
            assert sum(1 for x, y in zip(up, up[1:]) if x != y) <= 1, (s["set"], q)
    b.close()
    assert (tmp_path / "a.jpg").stat().st_size > 5000 and (tmp_path / "b.jpg").stat().st_size > 5000


def test_music_survives_a_first_note_timed_just_before_zero():
    from mahanavi.video import explainer_3d_sound as S

    y = S.music(12.0, lambda t: .8, 880, (.3, .12))      # with this seed the first note's timing jitter is negative: it used to crash
    assert y.shape == (12 * S.SR, 2)
