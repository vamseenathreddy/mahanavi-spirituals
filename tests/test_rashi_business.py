from mahanavi.content import rashi_business as rb

BAD = ("వద్దు", "కూడదు", "మానండి")


def test_all_rashis():
    for r in range(12):
        d = rb.build(r)
        assert d["business"] and d["good"].count(",") >= 1 and d["care"] and d["tip"]
        assert not any(b in d["tip"] for b in BAD)


def test_card_renders(tmp_path):
    from mahanavi.video import rashi_business_short as V
    V.render(tmp_path / "a.mp4", still=tmp_path / "a.png")
    assert (tmp_path / "a.png").exists()


def test_one_card_mesha(tmp_path):
    from mahanavi.video import rashi_business_one as V
    c = rb.one(0)
    assert len(c["months"]) == 12 and len(c["business"]) >= 3 and len(c["tips"]) >= 2
    assert not any(b in m["phrase"] for m in c["months"] for b in BAD)
    V.render(0, tmp_path / "a.mp4", still=tmp_path / "a.png")
    assert (tmp_path / "a.png").exists()


def test_animation_frames(tmp_path):
    from mahanavi.video import rashi_business_anim as A
    sc = A.Scene(0)
    early, late = sc.frame(1.0), sc.frame(12.0)
    assert early.size == late.size and early.tobytes() != late.tobytes()
    assert len(sc.stars) == sum(m["stars"] for m in sc.c["months"])


def test_lord_and_people():
    c = rb.one(0)
    assert c["lord"] == "కుజుడు" and len(c["people"]) >= 2
    assert all(rb.one(r)["lord"] and rb.one(r)["people"] for r in range(12))


def test_animation_order_text_static_and_sound():
    import numpy as np
    from mahanavi.video import rashi_business_anim as A
    sc = A.Scene(0)
    months = sc.c["months"]
    # countdown: the weakest month lands first, the best month lands last
    assert sc.order[0] == min(range(12), key=lambda i: (months[i]["score"], i))
    assert sc.best == max(range(12), key=lambda i: (months[i]["score"], -i)) or sc.order[-1] == sc.best
    assert sc.row_land[sc.best] == max(sc.row_land.values())
    # text is static: effects only ever add light, so text pixels never get darker (checked where no star is passing over text)
    st = sc.static.astype(int)
    for t in (1.0, sc.t_final + 1.0, sc.seconds - 0.1):
        f = sc.frame_arr(t).astype(int)
        assert (f[:, :110] >= st[:, :110] - 1).all() and (f[:, 372:] >= st[:, 372:] - 1).all()
    # one ding per star, sound cues sorted, mix is finite and under the ceiling
    assert sum(1 for e in sc.sfx if e[1] == "ding") == len(sc.stars)
    assert [e[0] for e in sc.sfx] == sorted(e[0] for e in sc.sfx)
    y = A._sfx(sc.sfx, sc.seconds)
    assert len(y) == int(A.SR * sc.seconds) and np.isfinite(y).all() and np.abs(y).max() > 0.05


def test_reverse_version_loops_seamlessly():
    """the opt-in reverse version (the owner dropped it on 2026-12-18): the stars drift back into the symbol and the last frame equals the first"""
    import numpy as np
    from mahanavi.video import rashi_business_anim as A
    from mahanavi.video.lakshmi_name_short import FPS
    sc = A.Scene(0, reverse=True)
    assert abs(sc.seconds * FPS - round(sc.seconds * FPS)) < 1e-6                 # whole frames
    d = np.abs(sc.frame_arr(0.0).astype(int) - sc.frame_arr(sc.seconds).astype(int)).max(axis=2)
    assert d.mean() < 0.1 and d.max() < 60
    # reverse mirrors the reveal: the best month sets off first, the weakest arrives last, every star is home again before the end
    assert sc.row_rs[sc.best] == min(sc.row_rs.values()) and sc.row_ra[sc.order[0]] == max(sc.row_ra.values())
    assert all(st["tra"] < sc.seconds - A.SETTLE + 1e-6 for st in sc.stars)
    assert sc.t_r0 > sc.t_final


def test_sound_is_the_mahanavi_music_only():
    """owner 2026-12-18: only the Mahanavi music, no sound effects; it loops without a click"""
    import shutil

    import numpy as np
    import pytest

    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg missing")
    from mahanavi.config import get_settings
    from mahanavi.video import rashi_business_anim as A
    sc = A.Scene(0)
    music = get_settings().alert_short_music_path
    mix = A._mix(sc.sfx, music, sc.seconds)
    bed = A._music(music, sc.seconds)
    assert mix.shape == bed.shape and np.allclose(mix, bed * 0.9, atol=1e-6)            # nothing but the music
    step = np.abs(np.diff(bed[:, 0]))
    assert abs(bed[0, 0] - bed[-1, 0]) < 3 * np.percentile(step, 99)                     # the loop seam is as smooth as the music itself
    assert not np.allclose(A._mix(sc.sfx, music, sc.seconds, sfx=True), mix)             # the cue track is still available on request


def test_business_short_has_its_own_background():
    """owner 2026-12-18: the purple starry sky was already used for the 2027 yearly rashi cards, so this Short must not reuse it"""
    import numpy as np
    from mahanavi.video import rashi_business_anim as A
    from mahanavi.video import rashi_business_one as one
    from mahanavi.video import rashi_business_short as all12
    from mahanavi.video import rashi_year_short as yearly

    def mean(img):
        return np.asarray(img.convert("RGB")).reshape(-1, 3).mean(0)

    sky_like = [mean(all12.card()), mean(yearly.card(0))]              # unchanged: still the purple sky (blue is the strongest channel)
    assert all(m[2] > m[1] and m[2] > m[0] for m in sky_like)
    assert set(one.THEMES) >= {"emerald", "maroon"} and one.THEME in one.THEMES
    for name in one.THEMES:
        m = mean(one.card(0, theme=name))
        if name == "blue":                                            # the Sade Sati Short: the owner asked for rich blue on 2026-12-19; a true blue, not the violet sky
            assert m[2] > m[0] * 2.5 and m[1] > m[0], name
            continue
        assert m[2] < max(m[0], m[1]), name                           # the business Shorts never go blue-purple again
        assert (np.abs(np.asarray(one.background(name), int) - np.asarray(one.background(name), int)) == 0).all()   # deterministic
    a, b = A.Scene(0, "emerald"), A.Scene(0, "maroon")
    assert a.frame(0.0).tobytes() != b.frame(0.0).tobytes() and a.seconds == b.seconds


def test_stars_stay_put_once_placed():
    """owner 2026-12-18: once a star is placed as a rating it stays stable (upright, no spin, no breathing) until the video ends"""
    import numpy as np
    from mahanavi.video import rashi_business_anim as A
    sc = A.Scene(0)
    assert not sc.reverse and abs(sc.seconds - (sc.t_final + A.END_HOLD)) <= 1 / 24 + 1e-9
    assert sc.t_calm < sc.seconds - 1.0                                              # a good stretch of pure stillness at the end

    def upright(rot):
        r = rot % A.STEP
        return min(r, A.STEP - r) < 1e-6

    for st in sc.stars:
        land = st["t0"] + st["fly"]
        ref = sc._state(st, sc.t_calm)
        for t in (land + 1e-3, land + 0.5, sc.t_calm, sc.t_calm + 0.7, sc.seconds - 0.05):
            x, y, size, alpha, rot, mode = sc._state(st, t)
            assert mode == "land" and (x, y) == st["p1"] and upright(rot)         # never leaves its slot, always upright
        for t in (sc.t_calm + 0.7, sc.seconds - 0.05):
            assert all(abs(u - v) < 1e-6 for u, v in zip(sc._state(st, t)[2:5], ref[2:5]))     # same size, alpha and angle: no breathing, no spin
        assert abs(sc._state(st, land - 1e-6)[4] - sc._state(st, land + 1e-6)[4]) < 1e-3     # the flight ends exactly where it lands
    # the picture agrees: nothing but faint dust and twinkles changes over the last stretch
    d = np.abs(sc.frame_arr(sc.t_calm + 0.05).astype(int) - sc.frame_arr(sc.seconds - 0.05).astype(int)).max(axis=2)
    assert d.mean() < 0.2
    # no leftover reverse: every row stays rated, the glow does not fade back out
    assert all(v == float("inf") for v in sc.row_rs.values()) and sc.t_r0 == float("inf")


def test_thumbnail_has_every_star_placed(tmp_path):
    """owner 2026-12-18: a thumbnail with all the stars placed (the opening frame has none: they are still the symbol)"""
    import numpy as np
    from PIL import Image
    from mahanavi.video import rashi_business_anim as A
    from mahanavi.video import rashi_business_one as one
    out = A.thumbnail(0, tmp_path / "t.jpg")
    im = Image.open(out)
    assert im.size == (1080, 1920) and out.stat().st_size < 2_000_000                # YouTube's limit for thumbnails
    assert (A.W, A.H, one.W, one.H) == (720, 1280, 720, 1280) and abs(A.SC - 720 / 1080) < 1e-9     # the video size is restored afterwards
    sc = A.Scene(0)
    end = np.asarray(sc.frame(sc.seconds - 0.05).convert("RGB"), int)
    thumb = np.asarray(im.convert("RGB").resize((720, 1280), Image.LANCZOS), int)
    assert np.abs(thumb - end).mean() < 3.0                                          # it is the finished card
    assert np.abs(thumb - np.asarray(sc.frame(0.0).convert("RGB"), int)).mean() > 3.0     # not the opening frame
    assert all(sc._state(st, sc.seconds - 0.05)[5] == "land" for st in sc.stars)     # every star of the year is in its rating


def test_bottom_line_without_tomorrow(monkeypatch):
    """owner 2026-12-18: the business Short's subscribe line must not say రేపటి (tomorrow's); the daily yearly cards keep theirs"""
    from mahanavi.images.opinion_line import lines_for
    from mahanavi.video import rashi_business_one as one
    l1, l2 = lines_for("rashi_business")
    assert "రేపటి" not in l1 + l2 and l1.startswith("రాశి ఫలితాల కోసం") and l2 == lines_for("rashi_year")[1]
    assert "రేపటి" in lines_for("rashi_year")[0]
    seen = []
    real = one.lines_for
    monkeypatch.setattr(one, "lines_for", lambda topic="default": (seen.append(topic), real(topic))[1])
    one.card(0)
    assert seen == ["rashi_business"]


def test_business_title_and_description_do_not_match_the_yearly_rashi_shorts():
    """owner 2026-12-18: keep 2027, but a completely different, business-minded title and description from the posted yearly rashi Shorts"""
    import re

    from mahanavi.content import rashi_business_seo as S
    from mahanavi.content.branding import BRAND_TITLE_SUFFIX, brand_title
    from mahanavi.content.links import strip_links
    from mahanavi.publishers import post_ledger
    from mahanavi.publishers.recent_titles import is_posted
    from mahanavi.scripts import post_rashi_year_short as Y

    def grams(text, n):
        w = [x.casefold() for x in re.split(r"[\s,.:;!?|()•\-/\"]+", text) if x]
        return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}

    yearly = [Y.build_seo(r) for r in range(12)]
    business = [S.build_seo(r) for r in range(12)]
    for r in range(12):
        y, b = yearly[r], business[r]
        needle_y, needle_b = Y.labels(r)[0], S.labels(r)[0]
        # the duplicate guards can neither confuse the two series nor two rashis
        assert not is_posted([t.title for t in business], needle_y) and not is_posted([t.title for t in yearly], needle_b)
        assert [t.title for t in business if needle_b in t.title] == [b.title]
        # title: a business question, 2027 kept, none of the yearly words, and it fits with the channel name added
        assert "2027" in b.title and "రేపటి" not in b.title
        for word in ("ఫలితాలు", "ఫలాలు", "Horoscope", "Phalalu", "Yearly", "#Shorts"):
            assert word not in b.title, (r, word)
        assert len(b.title) <= 100 - len(BRAND_TITLE_SUFFIX) and brand_title(b.title) == b.title + BRAND_TITLE_SUFFIX
        assert not grams(b.title, 3) & grams(y.title, 3)
        # description: no run of four words in common, no links, nothing about tomorrow, no yearly hashtags
        assert not grams(b.description, 4) & grams(y.description, 4), r
        assert strip_links(b.description) == b.description and "రేపటి" not in b.description and len(b.full_caption()) < 4500
        assert not {"#రాశిఫలాలు", "#2027రాశిఫలాలు"} & set(b.hashtags) and b.hashtags[0] == "#Shorts"
        # the channel's pre-upload ledger sees two different Shorts
        assert post_ledger.fingerprint(brand_title(b.title), b.full_caption()) != post_ledger.fingerprint(brand_title(y.title), y.full_caption())
    assert len({t.title for t in business}) == 12


def test_business_description_matches_the_card_and_the_video():
    """the description repeats what the card shows: the businesses, the ruling planet, the tips, and the same best month the video saves for last"""
    from mahanavi.content import rashi_business_seo as S
    from mahanavi.video import rashi_business_anim as A
    for r in (0, 3, 7, 9):                              # one top month, a flat year, four and five top months
        d = rb.one(r)
        text = S.build_seo(r).description
        assert all(b in text for b in d["business"]) and f"రాశి అధిపతి: {d['lord']}" in text
        assert all(t in text for t in d["tips"] + d["people"])
        for m in d["months"]:                           # every month sits in the line of its own rating, written like "విస్తరణకు అనుకూల కాలం: జూలై"
            line = next(ln for ln in text.splitlines() if ln.startswith(S.TIER_LINE[m["stars"]] + ": "))
            assert m["month_te"] in line.split(": ", 1)[1].split(", ")
        assert "నక్షత్రాలు (" not in text
        best = d["months"][A.Scene(r).best]["month_te"]
        assert f"వ్యాపారానికి బెస్ట్ నెల: {best}" in text

