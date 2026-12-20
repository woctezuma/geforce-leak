from unittest.mock import Mock

import validate_app_ids


def test_validate_app_ids_reports_hit_rate(monkeypatch):
    fetch_page = Mock(
        return_value=([{"id": "a"}], {"hasNextPage": False, "endCursor": ""})
    )
    monkeypatch.setattr(validate_app_ids, "fetch_page", fetch_page)

    found, sampled, total = validate_app_ids.validate_app_ids(
        ["a", "b", "c"], sample_size=2
    )

    assert (found, sampled, total) == (1, 2, 3)
    assert fetch_page.call_args.kwargs["app_ids"] == ["a", "b"]
    assert fetch_page.call_args.kwargs["use_original_endpoint"] is False
