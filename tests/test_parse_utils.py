from src.parse_utils import (
    parse_app_id,
    parse_data,
    parse_developer,
    parse_publisher,
    parse_release_date,
    parse_title,
)


def make_app(**overrides):
    app = {
        "id": "abc",
        "title": "Some Game - Epic Games Store",
        "developerName": "Dev Studio",
        "publisherName": "Pub Studio",
        "storeIds": [
            {"store": "EPIC", "id": "epic-1"},
            {"store": "STEAM", "id": "steam-1"},
        ],
        "computedValues": {
            "earliestReleaseDate": "2023-05-01T00:00:00.000Z",
            "earliestStreetDate": None,
        },
    }
    app.update(overrides)
    return app


def test_parse_title_trims_store_suffixe():
    assert parse_title(make_app()) == "Some Game"


def test_parse_title_without_trim_keeps_suffixe():
    assert parse_title(make_app(), trim_output=False) == "Some Game - Epic Games Store"


def test_parse_title_with_empty_store_name():
    app = make_app(title="Some Game - Steam")
    assert parse_title(app, target_store_name="") == "Some Game - Steam"


def test_parse_developer_and_publisher():
    app = make_app()
    assert parse_developer(app) == "Dev Studio"
    assert parse_publisher(app) == "Pub Studio"


def test_parse_app_id():
    assert parse_app_id(make_app()) == "epic-1"


def test_parse_app_id_picks_last_of_sorted_ids():
    app = make_app(
        storeIds=[{"store": "EPIC", "id": "b"}, {"store": "EPIC", "id": "a"}]
    )
    assert parse_app_id(app) == "b"


def test_parse_app_id_tbd_becomes_empty_when_trimmed():
    app = make_app(storeIds=[{"store": "EPIC", "id": "TBD"}])
    assert parse_app_id(app, trim_output=True) == ""
    assert parse_app_id(app, trim_output=False) == "TBD"


def test_parse_app_id_missing_store():
    app = make_app(storeIds=[{"store": "STEAM", "id": "steam-1"}])
    assert parse_app_id(app) == ""


def test_parse_release_date_truncates_to_day():
    assert parse_release_date(make_app()) == "2023-05-01"


def test_parse_release_date_picks_latest():
    app = make_app(
        computedValues={
            "earliestReleaseDate": "2022-01-01T00:00:00.000Z",
            "earliestStreetDate": "2024-12-31T10:00:00.000Z",
        }
    )
    assert parse_release_date(app) == "2024-12-31"


def test_parse_release_date_tbd_becomes_empty_when_trimmed():
    app = make_app(
        computedValues={"earliestReleaseDate": "TBD", "earliestStreetDate": None}
    )
    assert parse_release_date(app, trim_output=True) == ""
    assert parse_release_date(app, trim_output=False) == "TBD"


def test_parse_release_date_all_none():
    app = make_app(
        computedValues={"earliestReleaseDate": None, "earliestStreetDate": None}
    )
    assert parse_release_date(app) == ""


def test_parse_data_returns_slim_sorted_apps():
    data = [make_app(), make_app(title="Another Game - Epic Games Store", id="def")]
    apps = parse_data(data, sort_output=True)
    assert [a["name"] for a in apps] == ["Another Game", "Some Game"]
    assert set(apps[0].keys()) == {"name", "dev", "pub", "id", "date"}
