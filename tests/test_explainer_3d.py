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


def test_offline_build_times_acts_to_words_and_renders(tmp_path):
    pw = pytest.importorskip("playwright.sync_api")
    try:
        with pw.sync_playwright() as p:
            p.chromium.launch().close()
    except Exception:  # noqa: BLE001
        pytest.skip("no browser on this machine")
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
