"""The day's Prokerala response is fetched once and shared by all the muhurta Shorts (2026-12-23)."""
import datetime as dt
import json
from pathlib import Path

from mahanavi.config import Settings
from mahanavi.panchang.factory import get_panchang_provider
from mahanavi.panchang.prokerala_provider import ProkeralaPanchangProvider

DAY = dt.date(2026, 12, 24)


def _payload(drop: str = "") -> dict:
    def period(name: str, start: str, end: str) -> dict:
        return {"name": name, "period": [{"start": f"2026-12-24T{start}:00+05:30", "end": f"2026-12-24T{end}:00+05:30"}]}

    bad = [period("Rahu", "13:30", "15:00"), period("Yamaganda", "06:00", "07:30"), period("Gulika", "09:00", "10:30"),
           period("Dur Muhurat", "10:00", "10:45")]
    return {"status": "ok", "data": {
        "sunrise": "2026-12-24T06:40:00+05:30", "sunset": "2026-12-24T17:50:00+05:30",
        "tithi": [{"name": "Purnima"}], "nakshatra": [{"name": "Mrigashira"}],
        "inauspicious_period": [e for e in bad if e["name"] != drop],
        "auspicious_period": [period("Abhijit Muhurat", "11:50", "12:35")],
    }}


class _Client:
    def __init__(self, payload: dict) -> None:
        self.payload, self.calls = payload, 0

    def get(self, endpoint: str, params: dict) -> dict:
        self.calls += 1
        return self.payload


def _provider(path: Path, payload: dict | None = None) -> tuple[ProkeralaPanchangProvider, _Client]:
    provider = ProkeralaPanchangProvider("id", "secret", 17.385, 78.4867, response_cache_path=path)
    client = _Client(payload or _payload())
    provider._client = client
    return provider, client


def test_the_day_is_fetched_once_and_shared(tmp_path: Path, capsys) -> None:
    path = tmp_path / "prokerala_days.json"
    first, first_client = _provider(path)
    second, second_client = _provider(path)      # a later run, or the other key
    a, b = first.fetch(DAY), second.fetch(DAY)
    assert a == b and a.rahu_kalam and a.durmuhurtham
    assert (first_client.calls, second_client.calls) == (1, 0)
    assert "using the saved response, no API call" in capsys.readouterr().out


def test_another_day_or_place_is_fetched(tmp_path: Path) -> None:
    path = tmp_path / "prokerala_days.json"
    provider, client = _provider(path)
    provider.fetch(DAY)
    provider.fetch(DAY + dt.timedelta(days=1))
    elsewhere = ProkeralaPanchangProvider("id", "secret", 13.08, 80.27, response_cache_path=path)
    elsewhere._client = _Client(_payload())
    elsewhere.fetch(DAY)
    assert client.calls == 2 and elsewhere._client.calls == 1


def test_a_broken_saved_file_is_fetched_again(tmp_path: Path) -> None:
    path = tmp_path / "prokerala_days.json"
    path.write_text("not json", encoding="utf-8")
    provider, client = _provider(path)
    provider.fetch(DAY)
    assert client.calls == 1 and len(json.loads(path.read_text(encoding="utf-8"))) == 1


def test_an_incomplete_answer_is_not_saved(tmp_path: Path) -> None:
    path = tmp_path / "prokerala_days.json"
    path.write_text("{}", encoding="utf-8")
    provider, client = _provider(path, _payload(drop="Dur Muhurat"))
    provider.fetch(DAY)
    provider.fetch(DAY)
    assert client.calls == 2 and path.read_text(encoding="utf-8") == "{}"


def test_only_the_last_week_is_kept(tmp_path: Path) -> None:
    path = tmp_path / "prokerala_days.json"
    provider, _ = _provider(path)
    for i in range(10):
        provider.fetch(DAY + dt.timedelta(days=i))
    days = sorted(k.split("|")[0] for k in json.loads(path.read_text(encoding="utf-8")))
    assert len(days) == 7 and days[0] == (DAY + dt.timedelta(days=3)).isoformat()


def test_both_keys_share_one_saved_file_that_is_synced_through_drive(tmp_path: Path) -> None:
    images = tmp_path / "Images"
    images.mkdir()
    settings = Settings(images_root=images, output_dir=tmp_path / "data" / "generated", database_path=tmp_path / "t.db",
                        log_dir=tmp_path / "logs", panchang_provider="prokerala", prokerala_client_id="a",
                        prokerala_client_secret="b", prokerala_client_id_2="c", prokerala_client_secret_2="d")
    paths = [p._response_cache_path for p in get_panchang_provider(settings)._providers]
    assert paths == [tmp_path / "data" / "prokerala_days.json"] * 2
    sync = (Path(__file__).resolve().parents[1] / "scripts" / "ci" / "drive_state_sync.py").read_text(encoding="utf-8")
    assert '"prokerala_days.json",' in sync
