from src.print_utils import (
    get_full_headers,
    get_slim_headers,
    print_results,
    standardize_str,
)


def test_headers():
    assert get_full_headers() == [
        "appID",
        "releaseDate",
        "title",
        "developerName",
        "publisherName",
    ]
    assert get_slim_headers() == ["id", "date", "name", "dev", "pub"]


def test_standardize_str():
    assert standardize_str('a,"b",c') == "abc"


def test_print_results(capsys):
    data = [
        {"id": "1", "date": "2023-01-01", "name": "Game", "dev": "Dev", "pub": "Pub"}
    ]
    print_results(data)
    out = capsys.readouterr().out.splitlines()
    assert out[0] == "appID,releaseDate,title,developerName,publisherName"
    assert out[1] == "1,2023-01-01,Game,Dev,Pub"
