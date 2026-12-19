"""API-client tests covering success, validation and failure scenarios."""

import requests
import pytest

from api_client import ApiError, get_user


@pytest.mark.parametrize("user_id", [1, 7, 42])
def test_get_user_returns_valid_json(api_mock, api_base_url, valid_user, user_id):
    url = f"{api_base_url}/users/{user_id}"
    payload = {**valid_user, "id": user_id}
    api_mock.get(url, json=payload, status_code=200)

    result = get_user(api_base_url, user_id)

    assert result == payload
    assert api_mock.called_once
    assert api_mock.last_request.method == "GET"
    assert api_mock.last_request.path == f"/users/{user_id}"


@pytest.mark.parametrize("status_code", [400, 401, 403, 404, 429, 500, 503])
def test_get_user_handles_http_errors(api_mock, api_base_url, status_code):
    api_mock.get(f"{api_base_url}/users/7", status_code=status_code)

    with pytest.raises(ApiError, match="User request failed"):
        get_user(api_base_url, 7)


def test_get_user_rejects_invalid_json(api_mock, api_base_url):
    api_mock.get(f"{api_base_url}/users/7", text="not-json", status_code=200)

    with pytest.raises(ApiError, match="not valid JSON"):
        get_user(api_base_url, 7)


def test_get_user_rejects_response_with_mismatched_user_id(
    api_mock, api_base_url, valid_user
):
    payload = {**valid_user, "id": 99}
    api_mock.get(f"{api_base_url}/users/7", json=payload, status_code=200)

    with pytest.raises(ApiError, match="does not match requested user id"):
        get_user(api_base_url, 7)


def test_get_user_rejects_missing_email(api_mock, api_base_url):
    api_mock.get(
        f"{api_base_url}/users/7",
        json={"id": 7, "name": "Ada Example"},
        status_code=200,
    )

    with pytest.raises(ApiError, match="missing fields: email"):
        get_user(api_base_url, 7)


@pytest.mark.parametrize(
    "payload",
    [
        ["unexpected", "array"],
        None,
        "unexpected string",
        42,
    ],
)
def test_get_user_rejects_non_object_json(api_mock, api_base_url, payload):
    if payload is None:
        api_mock.get(f"{api_base_url}/users/7", text="null", status_code=200)
    else:
        api_mock.get(f"{api_base_url}/users/7", json=payload, status_code=200)

    with pytest.raises(ApiError, match="must be an object"):
        get_user(api_base_url, 7)


@pytest.mark.parametrize(
    ("field", "bad_value", "message"),
    [
        ("id", "7", "id must be an integer"),
        ("name", "", "name must be a non-empty string"),
        ("name", None, "name must be a non-empty string"),
        ("email", "not-an-email", "email must be a valid-looking email"),
        ("email", None, "email must be a valid-looking email"),
    ],
)
def test_get_user_rejects_invalid_field_values(
    api_mock, api_base_url, valid_user, field, bad_value, message
):
    payload = {**valid_user, field: bad_value}
    api_mock.get(f"{api_base_url}/users/7", json=payload, status_code=200)

    with pytest.raises(ApiError, match=message):
        get_user(api_base_url, 7)


def test_get_user_handles_timeout(api_mock, api_base_url):
    api_mock.get(
        f"{api_base_url}/users/7",
        exc=requests.Timeout("simulated timeout"),
    )

    with pytest.raises(ApiError, match="User request failed"):
        get_user(api_base_url, 7)


def test_get_user_handles_connection_error(api_mock, api_base_url):
    api_mock.get(
        f"{api_base_url}/users/7",
        exc=requests.ConnectionError("simulated connection failure"),
    )

    with pytest.raises(ApiError, match="User request failed"):
        get_user(api_base_url, 7)


def test_get_user_removes_trailing_slash_from_base_url(
    api_mock, api_base_url, valid_user
):
    api_mock.get(f"{api_base_url}/users/7", json=valid_user, status_code=200)

    result = get_user(f"{api_base_url}/", 7)

    assert result == valid_user


@pytest.mark.parametrize(
    ("field", "bad_value", "message"),
    [
        ("id", True, "id must be an integer"),
        ("email", "   ", "email must be a valid-looking email"),
    ],
)
def test_get_user_rejects_boolean_ids_and_blank_emails(
    api_mock, api_base_url, valid_user, field, bad_value, message
):
    payload = {**valid_user, field: bad_value}
    api_mock.get(f"{api_base_url}/users/7", json=payload, status_code=200)

    with pytest.raises(ApiError, match=message):
        get_user(api_base_url, 7)


def test_get_user_preserves_additional_response_fields(
    api_mock, api_base_url, valid_user
):
    payload = {**valid_user, "role": "tester", "active": True}
    api_mock.get(f"{api_base_url}/users/7", json=payload, status_code=200)

    assert get_user(api_base_url, 7) == payload
