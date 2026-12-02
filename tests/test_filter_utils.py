from src.filter_utils import (
    filter_in_by_store,
    filter_out_by_store,
    filter_out_by_title,
    get_rival_stores,
    get_store_id,
    get_store_suffixe,
)


def make_app(title, stores):
    return {"title": title, "storeIds": [{"store": s, "id": "1"} for s in stores]}


def test_get_rival_stores():
    assert get_rival_stores() == ["Epic Games Store", "Steam"]


def test_get_store_id():
    assert get_store_id("Epic Games Store") == "EPIC"
    assert get_store_id("Steam") == "STEAM"


def test_get_store_suffixe():
    assert get_store_suffixe("Steam") == " - Steam"


def test_filter_in_by_store():
    data = [
        make_app("Game A", ["EPIC"]),
        make_app("Game B", ["STEAM"]),
        make_app("Game C", ["EPIC", "STEAM"]),
    ]
    apps = filter_in_by_store(data, target_store_name="Epic Games Store")
    assert [a["title"] for a in apps] == ["Game A", "Game C"]


def test_filter_out_by_store():
    data = [
        make_app("Game A", ["EPIC"]),
        make_app("Game B", ["STEAM"]),
        make_app("Game C", ["EPIC", "STEAM"]),
    ]
    apps = filter_out_by_store(data, excluded_store_name="Steam")
    assert [a["title"] for a in apps] == ["Game A"]


def test_filter_out_by_title():
    data = [
        make_app("Game A - Steam", ["STEAM"]),
        make_app("Game B", ["EPIC"]),
    ]
    apps = filter_out_by_title(data, excluded_store_name="Steam")
    assert [a["title"] for a in apps] == ["Game B"]
