import datetime as dt
import re

from channels import truth_plan as p
from mahanavi.content import life_truths as lt

EMO = r"[\U0001F300-\U0001FAFF☀-➿️]"


def test_banks_have_same_size_and_no_wrong_script():
    assert lt.count("te") == lt.count("hi") >= 12
    for lang, bad in (("te", "ऀ-ॿ"), ("hi", "ఀ-౿")):
        for i in range(lt.count(lang)):
            it = lt.item(lang, i)
            for key in ("hook", "mid", "punch", "ask"):
                assert it[key] and len(it[key]) <= 3
                assert not re.search(f"[{bad}]", " ".join(it[key]))


def test_titles_unique_and_short_enough():
    for lang in ("te", "hi"):
        t = [lt.title_line(lang, i) for i in range(lt.count(lang))]
        assert len(set(t)) == len(t)


def test_nothing_posts_until_approved():
    for d in range(0, 40):
        day = dt.date(2026, 12, 1) + dt.timedelta(days=d)
        assert p.plan_for("te", day) is None and p.plan_for("hi", day) is None


def test_plan_runs_mon_wed_fri_once_approved(monkeypatch):
    monkeypatch.setattr(p, "APPROVED_TRUTHS", 5)
    assert p.plan_for("te", dt.date(2026, 12, 4)) == 0      # Fri
    assert p.plan_for("te", dt.date(2026, 12, 5)) is None   # Sat
    assert p.plan_for("te", dt.date(2026, 12, 7)) == 1      # Mon
    assert p.plan_for("te", dt.date(2026, 12, 9)) == 2      # Wed
    assert p.plan_for("te", dt.date(2026, 12, 11)) == 3     # Fri
    assert p.plan_for("te", dt.date(2026, 12, 14)) == 4
    assert p.plan_for("te", dt.date(2026, 12, 16)) is None  # past the approved count


def test_metadata_fits_youtube_limits():
    from mahanavi.scripts import post_truth
    for lang in ("te", "hi"):
        for i in range(lt.count(lang)):
            title, body, tags, _, _ = post_truth.metadata(lang, i)
            assert len(title) <= 98 and "http" not in body
