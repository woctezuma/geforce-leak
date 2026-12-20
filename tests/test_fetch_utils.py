from unittest.mock import Mock

import pytest
import requests

from src import fetch_utils


def make_response(payload: dict) -> Mock:
    response = Mock()
    response.json.return_value = payload
    response.raise_for_status.return_value = None
    return response


def test_default_endpoint_is_backup():
    assert fetch_utils.get_geforce_url() == fetch_utils.get_geforce_backup_url()
    assert (
        fetch_utils.get_geforce_url(use_original_endpoint=True)
        == fetch_utils.get_geforce_original_url()
    )


def test_fetch_page_returns_items_and_page_info(monkeypatch):
    payload = {
        "data": {
            "apps": {
                "items": [{"id": "1"}],
                "pageInfo": {"hasNextPage": False, "endCursor": "cursor-1"},
            }
        }
    }
    post = Mock(return_value=make_response(payload))
    monkeypatch.setattr(fetch_utils.requests, "post", post)

    items, page_info = fetch_utils.fetch_page()

    assert items == [{"id": "1"}]
    assert page_info == {"hasNextPage": False, "endCursor": "cursor-1"}
    assert post.call_args.kwargs["timeout"] == fetch_utils.DEFAULT_TIMEOUT


def test_fetch_page_raises_on_http_error(monkeypatch):
    response = make_response({})
    response.raise_for_status.side_effect = requests.HTTPError("503 Server Error")
    monkeypatch.setattr(fetch_utils.requests, "post", Mock(return_value=response))

    with pytest.raises(requests.HTTPError):
        fetch_utils.fetch_page()


def test_fetch_all_pages_paginates_until_no_next_page(monkeypatch):
    pages = {
        "": ([{"id": "1"}], {"hasNextPage": True, "endCursor": "cursor-1"}),
        "cursor-1": ([{"id": "2"}], {"hasNextPage": False, "endCursor": "cursor-2"}),
    }
    cursors = []

    def fake_fetch_page(cursor: str = "", **kwargs):
        cursors.append(cursor)
        return pages[cursor]

    monkeypatch.setattr(fetch_utils, "fetch_page", fake_fetch_page)

    data = fetch_utils.fetch_all_pages()

    assert data == [{"id": "1"}, {"id": "2"}]
    assert cursors == ["", "cursor-1"]


def test_fetch_all_pages_propagates_errors(monkeypatch):
    def fake_fetch_page(cursor: str = "", **kwargs):
        raise requests.HTTPError("503 Server Error")

    monkeypatch.setattr(fetch_utils, "fetch_page", fake_fetch_page)

    with pytest.raises(requests.HTTPError):
        fetch_utils.fetch_all_pages()
