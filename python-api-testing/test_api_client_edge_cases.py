"""Additional API-client edge-case tests for QA practice."""

import pytest
import requests

from api_client import ApiError, get_user


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("id", True, "id must be an integer"),
        ("name", "   ", "name must be a non-empty string"),
        ("email", "missing-at-sign", "email must be a valid-looking email"),
    ],
)
def test_get_user_rejects_invalid_field_types_and_values(
    api_mock, api_base_url, valid_user, field, value, message
):
    payload = {**valid_user, field: value}
    api_mock.get(f"{api_base_url}/users/7", json=payload, status_code=200)

    with pytest.raises(ApiError, match=message):
        get_user(api_base_url, 7)


def test_get_user_uses_configured_timeout(api_base_url, valid_user):
    from unittest.mock import Mock, patch

    response = Mock()
    response.json.return_value = valid_user

    with patch("api_client.requests.get", return_value=response) as mock_get:
        result = get_user(api_base_url, 7, timeout=12)

    assert result == valid_user
    mock_get.assert_called_once_with(
        f"{api_base_url}/users/7",
        timeout=12,
    )


def test_get_user_wraps_unexpected_request_exception(api_mock, api_base_url):
    api_mock.get(
        f"{api_base_url}/users/7",
        exc=requests.RequestException("unexpected request failure"),
    )

    with pytest.raises(ApiError, match="User request failed"):
        get_user(api_base_url, 7)
