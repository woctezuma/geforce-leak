from src.disk_utils import load_from_disk, save_to_disk


def test_save_and_load_roundtrip(tmp_path):
    data = [{"name": "Game", "id": "1"}]
    fname = tmp_path / "data.json"
    save_to_disk(data, str(fname))
    assert load_from_disk(str(fname)) == data


def test_save_verbose_prints_count(tmp_path, capsys):
    fname = tmp_path / "data.json"
    save_to_disk([{"a": 1}, {"a": 2}], str(fname), verbose=True)
    assert "#entries = 2" in capsys.readouterr().out
