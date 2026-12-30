from mahanavi.publishers.desc_clean import INSTAGRAM_LINE, clean_body


def body(text):
    return {"snippet": {"description": text}}


def test_mahanavi_gets_the_line_above_the_hashtags_once():
    out = clean_body(body("మాట\n\n#Shorts #2027"), mahanavi=True)["snippet"]["description"]
    assert out == f"మాట\n\n{INSTAGRAM_LINE}\n\n#Shorts #2027"
    assert clean_body(body(out), mahanavi=True)["snippet"]["description"] == out


def test_other_channels_are_never_tied_to_the_account():
    assert clean_body(body("Daily prayer"))["snippet"]["description"] == "Daily prayer"
