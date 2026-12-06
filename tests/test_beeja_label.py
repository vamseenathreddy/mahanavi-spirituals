from mahanavi.content.data import DEITY_CONTENT
from mahanavi.scripts.post_alert_shorts import _has_seed_syllable


def test_pools_only_hold_real_beeja_except_venkateswara():
    for d, c in DEITY_CONTENT.items():
        if "వేంకటేశ" in c.telugu_name or "వెంకటేశ" in c.telugu_name or "బాలాజీ" in c.telugu_name:
            continue
        for m in c.beeja_mantrams:
            assert _has_seed_syllable(m), (c.telugu_name, m)


def test_panchakshari_is_not_beeja():
    assert not _has_seed_syllable("ఓం నమః శివాయ")
    assert _has_seed_syllable("ఓం హౌం నమః శివాయ")
