"""The backup (Live) voice is only used when what it said matches the script, and every clock time exactly."""
from channels.stories import live_voice as lv
from channels.stories.daily.words import clock


def test_every_time_of_day_is_read_back_from_the_script():
    for m in range(1440):
        hour, minute = (m // 60) % 12 or 12, m % 60
        assert lv.parts(clock(m))[0] == ([hour, minute] if minute else [hour]), clock(m)


LINE = f"{clock(319)} నుంచి {clock(408)} వరకు వర్జ్యం. శుభ పనులు మొదలుపెట్టకండి."  # 5:19 to 6:48


def test_digits_and_words_for_the_same_times_pass():
    for heard in (LINE, "5:19 నుంచి 6:48 వరకు వర్జ్యం. శుభ పనులు మొదలుపెట్టకండి.",
                  "ఐదు 19 నుంచి 6.48 వరకు వర్జ్యం శుభ పనులు మొదలుపెట్టకండి"):
        assert lv.check(LINE, heard)[0], heard


def test_one_wrong_number_is_refused():
    for heard in ("5:29 నుంచి 6:48 వరకు వర్జ్యం. శుభ పనులు మొదలుపెట్టకండి.",
                  "5:19 నుంచి 7:48 వరకు వర్జ్యం. శుభ పనులు మొదలుపెట్టకండి.",
                  "ఐదు పంతొమ్మిది నుంచి ఆరు నలభై వరకు వర్జ్యం. శుభ పనులు మొదలుపెట్టకండి.",
                  "5:19 నుంచి వర్జ్యం. శుభ పనులు మొదలుపెట్టకండి."):
        assert not lv.check(LINE, heard)[0], heard


def test_full_hour_and_one_oclock():
    line = f"{clock(780 - 60)} నుంచి {clock(13 * 60 + 40)} వరకు యమగండం."  # 12:00 to 1:40
    assert lv.check(line, "12:00 నుంచి 1:40 వరకు యమగండం")[0]
    assert lv.check(line, "పన్నెండు గంటలు నుంచి ఒంటి గంట నలభై వరకు యమగండం")[0]
    assert not lv.check(line, "12:00 నుంచి 2:40 వరకు యమగండం")[0]


def test_date_in_the_opening_line():
    line = "శుభమస్తు! ఆదివారం, డిసెంబర్ ఇరవై ఏడు. ఉదయం నుంచి సాయంత్రం వరకు చూద్దాం."
    assert lv.check(line, "శుభమస్తు ఆదివారం డిసెంబర్ 27 ఉదయం నుంచి సాయంత్రం వరకు చూద్దాం")[0]
    assert not lv.check(line, "శుభమస్తు ఆదివారం డిసెంబర్ 26 ఉదయం నుంచి సాయంత్రం వరకు చూద్దాం")[0]


def test_lines_without_numbers_still_need_the_words():
    line = "ఇంట్లో అందరితో ప్రేమగా మాట్లాడండి. కోపంలో ఏ నిర్ణయం తీసుకోకండి."
    assert lv.check(line, "ఇంట్లో అందరితో ప్రేమగా మాట్లాడండి కోపంలో ఏ నిర్ణయం తీసుకోకండి")[0]
    assert not lv.check(line, "ఇంట్లో అందరితో ప్రేమగా మాట్లాడండి")[0]


def test_sanskrit_written_back_in_devanagari():
    assert lv.check("కర్మణ్యేవాధికారస్తే మా ఫలేషు కదాచన", "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन")[0]


def test_a_slurred_opening_is_refused():
    line = "మేష రాశి. ఉద్యోగంలో మంచి గుర్తింపు, ఖర్చులు కాస్త జాగ్రత్తగా చూసుకోండి, ఆరోగ్యం బాగుంటుంది."
    assert lv.check(line, line)[0]
    assert not lv.check(line, line.replace("మేష", "ఏష", 1))[0]
