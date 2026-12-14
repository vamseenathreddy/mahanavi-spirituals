"""A used-up content bank stops cleanly: exit 0, marked done for the day, one alert only."""
from channels.engine import exhausted, post, state


def test_empty_bank_marks_day_and_alerts_once(tmp_path, monkeypatch):
    bank = tmp_path / "bank.csv"
    bank.write_text("id,category,text_primary,text_secondary,source,special,used,scheduled_for\ng1,gita,a,b,c,,,\n", encoding="utf-8")
    monkeypatch.setenv("STATE_FILE", str(tmp_path / "state.json"))
    monkeypatch.delenv("POST_SLOT", raising=False)
    monkeypatch.delenv("FORCE_POST", raising=False)
    state.save({"posted": {}, "used_ids": ["g1"]})
    alerts = []
    monkeypatch.setattr(exhausted, "stop", lambda slot, what: alerts.append(slot) or 0)
    ch = post.ChannelPipeline(channel_key="k", render_cfg=None, metadata_bundle=None, metadata_captions=None,
                              youtube_token_file=tmp_path / "t.json", content_csv=bank, rotation={})

    assert post.run(ch, ["--date", "2026-12-14"]) == 0
    assert "2026-12-14" in state.load()["posted"]
    assert post.run(ch, ["--date", "2026-12-15"]) == 0
    assert alerts == ["k"]
    assert post.run(ch, ["--row", "nope", "--date", "2026-12-16"]) == 1
