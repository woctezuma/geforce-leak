from src.query_utils import (
    get_full_query_content,
    get_query,
    get_query_content,
    get_query_header,
    get_regional_vpc_id,
    get_slim_query_content,
)


def test_get_regional_vpc_id():
    assert get_regional_vpc_id() == "NP-SEA-01"


def test_get_query_header_original_endpoint_has_no_vpc():
    header = get_query_header("", use_original_endpoint=True)
    assert header == 'apps(first: 1200, after: "")'


def test_get_query_header_backup_endpoint_has_vpc():
    header = get_query_header("", use_original_endpoint=False)
    assert 'vpcId: "NP-SEA-01"' in header


def test_get_query_header_with_app_ids():
    header = get_query_header("", app_ids=["a", "b"])
    assert 'appIds: [ "a"\n"b" ]' in header


def test_get_query_combines_parts():
    query = get_query("", is_slim_query=True, use_original_endpoint=True)
    assert query.startswith("{apps(")
    assert query.endswith("} }")
    assert "items" in query
    assert "pageInfo" in query


def test_get_query_content_slim_vs_full():
    slim = get_query_content(is_slim_query=True)
    full = get_query_content(is_slim_query=False)
    assert slim == get_slim_query_content()
    assert full == get_full_query_content()
    assert "longDescription" in full
    assert "longDescription" not in slim
