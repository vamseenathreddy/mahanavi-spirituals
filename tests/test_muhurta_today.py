"""The combined "నేటి ముహూర్తాలు" Short (owner 2026-12-22): words and SEO, panchang rules, posting gate, card layout, poster and workflow wiring."""
import datetime as dt
import importlib
import re
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from channels import muhurta_today_gate as G
from channels.engine import gate
from mahanavi.content import muhurta_today as C
from mahanavi.content.branding import brand_title
from mahanavi.core.models import PanchangData
from mahanavi.scripts import post_muhurta_today_short as P
from mahanavi.video import muhurta_today_card as K

START = dt.date(2026, 12, 23)
DAYS = [START + dt.timedelta(days=i) for i in range(0, 120, 3)]          # 40 days spread over Dec 2026 to Apr 2027
WEEK = [START + dt.timedelta(days=i) for i in range(7)]
DASHES = ("\u2014", "\u2013")
IST = gate.IST
# Standard weekday segments (1 to 8 of the eight equal parts of the daytime), Monday = 0.
RAHU_SEG = {0: 2, 1: 7, 2: 5, 3: 6, 4: 4, 5: 3, 6: 8}
YAMA_SEG = {0: 4, 1: 3, 2: 2, 3: 1, 4: 7, 5: 6, 6: 5}
GULIKA_SEG = {0: 6, 1: 5, 2: 4, 3: 3, 4: 2, 5: 1, 6: 7}


def _clock(text: str) -> list[int]:
    out = []
    for h, m, ap in re.findall(r"(\d{1,2}):(\d{2})\s*(AM|PM)", text):
        out.append(int(h) % 12 * 60 + int(m) + (720 if ap == "PM" else 0))
    return out


def test_title_and_description_limits():
    for day in DAYS:
        s = C.build_seo(day)
        assert len(brand_title(s.title)) <= 100, (day, len(brand_title(s.title)))
        assert C.needle(day) in s.title
        assert len(C.title_en(day)) <= 100, day
        assert len(s.full_caption().encode()) <= 4300, (day, len(s.full_caption().encode()))   # YouTube allows 5000 BYTES (Telugu is 3 a letter); the card text and the hashtags are added on upload
        assert "http" not in s.full_caption() and "www." not in s.full_caption()                 # no links in any description (owner 2026-11-01)
        assert sum(len(t) + 1 for t in s.extra_tags) < 450, day
        assert "#Shorts" in s.full_caption() and "#నేటిముహూర్తాలు" in s.full_caption()


def test_no_dashes_in_any_text():
    for day in DAYS[:12]:
        s = C.build_seo(day)
        texts = [s.title, s.description, s.full_caption(), C.title_en(day), C.english_block(day)] + list(s.extra_tags)
        for loc in C.localizations(day).values():
            texts += list(loc.values())
        for t in texts:
            assert not any(d in t for d in DASHES), (day, t[:80])


def test_description_lists_every_period_with_its_times():
    for day in WEEK:
        f = C.facts(day)
        s = C.build_seo(day)
        for key, rows in C.panels(f):
            assert C.NAMES[key] in s.description, (day, key)
            for _label, line in rows:
                for first in re.findall(r"\d{1,2}:\d{2} [AP]M", line)[:1]:
                    assert first in s.description, (day, key, first)
        assert "హైదరాబాద్" in s.description


def test_the_date_and_weekday_are_in_the_title():
    names = ["సోమవారం", "మంగళవారం", "బుధవారం", "గురువారం", "శుక్రవారం", "శనివారం", "ఆదివారం"]
    for day in WEEK:
        assert names[day.weekday()] in C.build_seo(day).title


def test_rahu_yama_gulika_follow_the_weekday_rule():
    for day in DAYS:
        f = C.facts(day)
        rise, sets = _clock(f["sun"])[:2]
        part = (sets - rise) / 8
        for key, seg in (("rahu", RAHU_SEG), ("yama", YAMA_SEG), ("gulika", GULIKA_SEG)):
            (a, b), = C._mins(f[key])
            n = seg[day.weekday()]
            assert abs(a - (rise + (n - 1) * part)) <= 2 and abs(b - (rise + n * part)) <= 2, (day, key, f[key], f["sun"])


def test_good_times_never_touch_a_bad_period():
    for day in DAYS:
        f = C.facts(day)
        bad = [r for k in ("rahu", "yama", "gulika", "durm") for r in C._mins(f[k])]
        assert 1 <= len(f["good"]) <= 2, day                            # every day has at least one good period to show
        for _label, text in f["good"]:
            for g in C._mins(text):
                assert g[1] - g[0] >= 30, (day, text)
                assert not any(C._overlap(g, b) for b in bad), (day, text)


def test_durmuhurtham_and_varjyam_are_real_ranges():
    for day in DAYS:
        f = C.facts(day)
        for key in ("durm", "varjyam"):
            ranges = C._mins(f[key])
            assert ranges, (day, key)
            for a, b in ranges:
                assert 0 < (b - a) % 1440 <= 200, (day, key, f[key])           # Varjyam can run past midnight


class TestGate:
    def _decide(self, now, state=None):
        return gate.decide(G.CHANNEL_KEY, now, state or {"posted": {}}, *G.WINDOW)

    def test_target_is_a_random_minute_between_five_and_five_fifty_five(self):
        seen = set()
        for i in range(120):
            d = START + dt.timedelta(days=i)
            t = gate.target_time(G.CHANNEL_KEY, d, G.WINDOW[0], G.WINDOW[1])
            assert dt.time(5, 0) <= t.time() <= dt.time(5, 55), t
            seen.add(t.time())
        assert len(seen) > 20                                           # not the same minute every day

    def test_waits_for_the_target_then_posts_once(self, monkeypatch):
        monkeypatch.setenv("POST_SLOT", "muhurta_today")
        d = dt.date(2026, 12, 23)
        t = gate.target_time(G.CHANNEL_KEY, d, G.WINDOW[0], G.WINDOW[1])
        post, msg, iso = self._decide(t - dt.timedelta(minutes=1))
        assert not post and "before target" in msg and iso == "2026-12-23"
        post, _, _ = self._decide(t + dt.timedelta(minutes=7))
        assert post
        done = {"posted": {"2026-12-23#muhurta_today": {"row": "x", "video_id": "abc"}}}
        post, msg, _ = self._decide(t + dt.timedelta(minutes=17), done)
        assert not post and "already done" in msg

    def test_does_nothing_before_five_or_after_nine(self, monkeypatch):
        monkeypatch.setenv("POST_SLOT", "muhurta_today")
        assert not self._decide(dt.datetime(2026, 12, 23, 4, 40, tzinfo=IST))[0]
        assert not self._decide(dt.datetime(2026, 12, 23, 9, 10, tzinfo=IST))[0]
        assert self._decide(dt.datetime(2026, 12, 23, 8, 50, tzinfo=IST))[0]      # a late ping still posts the same morning

    def test_other_slots_do_not_block_it(self, monkeypatch):
        monkeypatch.setenv("POST_SLOT", "muhurta_today")
        other = {"posted": {"2026-12-23#rashi_daily": {"row": "x", "video_id": "abc"}, "2026-12-23": {"row": "y", "video_id": "def"}}}
        assert self._decide(dt.datetime(2026, 12, 23, 6, 30, tzinfo=IST), other)[0]


class TestCard:
    @pytest.mark.parametrize("day", [START + dt.timedelta(days=i) for i in (0, 1, 3, 4, 8, 15, 40, 100)])
    def test_every_panel_fits_the_safe_area_at_a_readable_size(self, day):
        L = K.layers(day)
        assert L["size"] >= 44 and L["note_size"] >= 30, (day, L["size"], L["note_size"])
        boxes = L["boxes"]
        assert len(boxes) == len(C.panels(C.facts(day)))
        assert boxes[-1]["bot"] - 6 <= K.YMAX, (day, boxes[-1]["bot"])
        assert boxes[0]["top"] + 32 >= K.Y0 - 4
        for b in boxes:
            alpha = b["img"][..., 3]
            cols = np.where(alpha.max(axis=0) > 0)[0]
            assert cols.min() >= K.X0 - 3 and cols.max() <= K.X1 + 3, (day, cols.min(), cols.max())
        tops = [b["top"] for b in boxes]
        assert tops == sorted(tops)

    def test_a_frame_renders_at_full_size_and_moves(self):
        L = K.layers(START)
        a, b = K.frame(L, 0.5), K.frame(L, 4.0)
        assert a.shape == (1920, 1080, 3) and a.dtype == np.uint8
        assert np.abs(a.astype(int) - b.astype(int)).mean() > 0.5          # the tower turns, the light travels


def test_poster_and_gate_import_cleanly():
    importlib.import_module("mahanavi.scripts.post_muhurta_today_short")
    assert callable(importlib.import_module("mahanavi.scripts.post_muhurta_today_short").main)


def test_workflow_calls_modules_that_exist_and_uses_its_own_slot():
    text = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "post-muhurta-today.yml").read_text(encoding="utf-8")
    mods = re.findall(r"python3? -m ([\w.]+)", text)
    assert "channels.muhurta_today_gate" in mods and "mahanavi.scripts.post_muhurta_today_short" in mods
    for m in mods:
        assert importlib.util.find_spec(m) is not None, m
    assert text.count("POST_SLOT: muhurta_today") == 2
    assert "MAHANAVI_PLAYLIST_ID_MUHURTAS" in text and "drive_state_sync.py pull" in text and "drive_state_sync.py push" in text
    assert "group: post-muhurta-today-mahanavi" in text


def test_the_retire_switch_of_the_three_shorts_is_off_or_starts_no_earlier_than_23_dec():
    sg = importlib.util.spec_from_file_location("scheduler_gate_for_muhurta", Path(__file__).resolve().parents[1] / "scripts" / "ci" / "scheduler_gate.py")
    mod = importlib.util.module_from_spec(sg)
    sg.loader.exec_module(mod)
    assert mod.RETIRED_FROM is None or mod.RETIRED_FROM >= dt.date(2026, 12, 23)


def test_the_workflow_takes_the_same_prokerala_keys_as_the_three_shorts():
    root = Path(__file__).resolve().parents[1] / ".github" / "workflows"
    mine = (root / "post-muhurta-today.yml").read_text(encoding="utf-8")
    old = (root / "daily-shorts.yml").read_text(encoding="utf-8")
    for name in ("MAHANAVI_PANCHANG_PROVIDER: prokerala", "MAHANAVI_PROKERALA_CLIENT_ID:", "MAHANAVI_PROKERALA_CLIENT_SECRET:",
                 "MAHANAVI_PROKERALA_CLIENT_ID_2:", "MAHANAVI_PROKERALA_CLIENT_SECRET_2:"):
        assert name in mine and name in old, name


def _prokerala(day, **over):
    """The Prokerala numbers of Wed 23 Dec 2026 (read on 23 Dec), with any field replaced."""
    base = {"date_": day, "tithi": "చతుర్దశి, పౌర్ణమి", "nakshatram": "రోహిణి", "varjyam": "12:49 PM - 02:13 PM", "rahu_kalam": "12:14 PM - 01:37 PM",
            "yamagandam": "08:08 AM - 09:30 AM", "gulika_kalam": "10:52 AM - 12:14 PM", "durmuhurtham": "11:53 AM - 12:36 PM", "abhijit_muhurtham": "",
            "sunrise": dt.time(6, 46), "sunset": dt.time(17, 43), "amrit_kaal": "09:11 PM - 10:35 PM", "source": "prokerala"}
    base.update(over)
    return PanchangData(**base)


@pytest.fixture
def with_prokerala(monkeypatch):
    """Loads Prokerala data for a day and leaves no cached facts or card layers behind."""
    def load(day, **over):
        monkeypatch.setitem(C._PROKERALA, day, _prokerala(day, **over))
        C.facts.cache_clear()
        K.layers.cache_clear()

    C.facts.cache_clear()
    yield load
    C.facts.cache_clear()
    K.layers.cache_clear()


class TestProkeralaTimes:
    def test_card_and_words_use_the_numbers_of_the_three_shorts(self, with_prokerala):
        with_prokerala(START)
        f = C.facts(START)
        assert f["source"] == "prokerala"
        assert (f["rahu"], f["yama"], f["gulika"]) == ("12:14 PM - 01:37 PM", "08:08 AM - 09:30 AM", "10:52 AM - 12:14 PM")
        assert f["good"] == [("అమృత కాలం", "09:11 PM - 10:35 PM")]                       # Wednesday: no Abhijit, exactly the old Shubha card
        assert "6:46 AM" in f["sun"] and "5:43 PM" in f["sun"]
        s = C.build_seo(START)
        assert "రాహు కాలం 12:14 PM-1:37 PM" in s.title and len(brand_title(s.title)) <= 100
        assert "అమృత కాలం" in s.description and "9:11 PM" in s.description and "లాభ ఘడియ" not in s.description
        assert len(s.full_caption().encode()) <= 4300
        en = C.english_block(START)
        assert "Auspicious times (Amrit Kaal): 9:11 PM to 10:35 PM" in en and "chaughadiya" not in en
        assert not any(d in s.full_caption() + en for d in DASHES)

    def test_abhijit_then_amrit_in_the_order_of_the_shubha_short(self, with_prokerala):
        day = dt.date(2026, 12, 24)
        with_prokerala(day, abhijit_muhurtham="11:52 AM - 12:36 PM", amrit_kaal="03:00 AM - 04:30 AM")
        assert C.facts(day)["good"] == [("అభిజిత్ ముహూర్తం", "11:52 AM - 12:36 PM"), ("అమృత కాలం", "03:00 AM - 04:30 AM")]

    def test_the_tithi_stays_the_local_sunrise_tithi(self, with_prokerala):
        local = C.facts(START)["tithi"]
        with_prokerala(START)
        assert C.facts(START)["tithi"] == local == "Shukla Chaturdashi"

    def test_the_busiest_day_still_fits_the_card(self, with_prokerala):
        day = dt.date(2026, 12, 25)
        with_prokerala(day, abhijit_muhurtham="11:52 AM - 12:36 PM", amrit_kaal="01:10 AM - 02:40 AM, 11:30 PM - 12:58 AM",
                       durmuhurtham="08:55 AM - 09:39 AM, 12:36 PM - 01:20 PM", varjyam="04:04 AM - 05:39 AM, 10:40 PM - 12:12 AM")
        L = K.layers(day)
        assert L["size"] >= 36 and L["boxes"][-1]["bot"] - 6 <= K.YMAX, (L["size"], L["boxes"][-1]["bot"])
        assert len(L["boxes"]) == len(C.panels(C.facts(day))) == 6

    def test_a_day_without_a_good_window_still_renders(self, with_prokerala):
        with_prokerala(START, amrit_kaal="")
        assert C.facts(START)["good"] == []
        assert len(K.layers(START)["boxes"]) == 5 and C.build_seo(START).title

    def test_data_without_a_needed_time_is_refused(self):
        C.facts.cache_clear()
        with pytest.raises(ValueError, match="rahu_kalam"):
            C.use_prokerala(START, _prokerala(START, rahu_kalam=""))
        assert C.facts(START)["source"] == "local"


class TestLoadPanchang:
    @pytest.fixture(autouse=True)
    def _clean(self, monkeypatch):
        monkeypatch.setattr(C, "_PROKERALA", {})
        C.facts.cache_clear()
        self.sent = []
        monkeypatch.setattr(P, "send_telegram_alert", lambda msg, settings: self.sent.append(msg))
        yield
        C.facts.cache_clear()

    def _provider(self, monkeypatch, result):
        def fetch(day):
            if isinstance(result, Exception):
                raise result
            return result
        monkeypatch.setattr(P, "get_panchang_provider", lambda settings: SimpleNamespace(fetch=fetch))

    def test_prokerala_is_used_when_it_is_the_configured_provider(self, monkeypatch):
        self._provider(monkeypatch, _prokerala(START))
        assert P.load_panchang(SimpleNamespace(panchang_provider="prokerala"), START) == "prokerala"
        assert C.facts(START)["rahu"] == "12:14 PM - 01:37 PM" and not self.sent

    def test_other_providers_leave_the_local_calculation(self, monkeypatch):
        self._provider(monkeypatch, AssertionError("must not be asked"))
        assert P.load_panchang(SimpleNamespace(panchang_provider="dummy"), START) == "local"
        assert C.facts(START)["source"] == "local" and not self.sent

    @pytest.mark.parametrize("result", [RuntimeError("insufficient credits"), _prokerala(START, gulika_kalam="")])
    def test_a_refusal_or_a_hole_falls_back_to_local_and_says_so(self, monkeypatch, result):
        self._provider(monkeypatch, result)
        assert P.load_panchang(SimpleNamespace(panchang_provider="prokerala"), START) == "local"
        assert C.facts(START)["source"] == "local"
        assert len(self.sent) == 1 and "local calculation" in self.sent[0]
