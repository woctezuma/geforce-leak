from src.duplicate_utils import (
    add_some_partial_apps,
    cluster_data,
    deduplicate_data,
    identify_issues,
    merge_data,
    sort_data,
    split_problematic_apps,
)


def make_app(name, id="1", date="2023-01-01", dev="Dev", pub="Pub"):
    return {"name": name, "dev": dev, "pub": pub, "id": id, "date": date}


def test_sort_data():
    data = [make_app("B"), make_app("A")]
    assert [a["name"] for a in sort_data(data)] == ["A", "B"]


def test_deduplicate_data_removes_identical_entries():
    data = [make_app("A"), make_app("A"), make_app("B")]
    deduped = deduplicate_data(data, sort_output=True)
    assert [a["name"] for a in deduped] == ["A", "B"]


def test_cluster_data_groups_by_name():
    data = [make_app("A", id="1"), make_app("A", id="2"), make_app("B")]
    clusters = cluster_data(data)
    assert len(clusters["A"]) == 2
    assert len(clusters["B"]) == 1


def test_identify_issues():
    clusters = {"A": [make_app("A"), make_app("A")], "B": [make_app("B")]}
    assert identify_issues(clusters) == ["A"]


def test_split_problematic_apps():
    cluster = [make_app("A"), make_app("A", id="")]
    partial, complete = split_problematic_apps(cluster)
    assert partial == [make_app("A", id="")]
    assert complete == [make_app("A")]


def test_add_some_partial_apps_removes_redundant_partial():
    complete = [make_app("A", id="1", date="2023-01-01")]
    partial = [make_app("A", id="1", date="")]
    result = add_some_partial_apps(partial, list(complete))
    assert result == complete


def test_add_some_partial_apps_keeps_informative_partial():
    complete = [make_app("A", id="1", date="")]
    partial = [make_app("A", id="", date="2023-01-01")]
    result = add_some_partial_apps(partial, list(complete))
    assert len(result) == 2


def test_merge_data_merges_partial_into_complete():
    data = [make_app("A", id="1", date=""), make_app("A", id="", date="2023-01-01")]
    merged = merge_data(data, sort_output=True)
    assert len(merged) == 2
    data = [make_app("A", id="1", date="2023-01-01"), make_app("A", id="1", date="")]
    merged = merge_data(data, sort_output=True)
    assert merged == [make_app("A", id="1", date="2023-01-01")]


def test_merge_data_keeps_unique_names():
    data = [make_app("A"), make_app("B")]
    merged = merge_data(data, sort_output=True)
    assert [a["name"] for a in merged] == ["A", "B"]
