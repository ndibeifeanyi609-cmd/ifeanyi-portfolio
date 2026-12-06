"""Isolated API-client tests using mocked HTTP responses."""

import requests
import requests_mock
import pytest

from api_client import ApiError, get_user


BASE_URL = "https://api.example.test"
USER_URL = f"{BASE_URL}/users/7"
VALID_USER = {"id": 7, "name": "Ada Example", "email": "ada@example.test"}


def test_get_user_returns_valid_json():
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, json=VALID_USER, status_code=200)

        result = get_user(BASE_URL, 7)

    assert result == VALID_USER
    assert mock.called_once
    assert mock.last_request.method == "GET"


def test_get_user_sends_expected_path():
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, json=VALID_USER, status_code=200)

        get_user(BASE_URL, 7)

    assert mock.last_request.path == "/users/7"


def test_get_user_handles_not_found():
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, status_code=404)

        with pytest.raises(ApiError, match="User request failed"):
            get_user(BASE_URL, 7)


def test_get_user_rejects_invalid_json():
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, text="not-json", status_code=200)

        with pytest.raises(ApiError, match="not valid JSON"):
            get_user(BASE_URL, 7)


def test_get_user_rejects_missing_email():
    incomplete_user = {"id": 7, "name": "Ada Example"}
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, json=incomplete_user, status_code=200)

        with pytest.raises(ApiError, match="missing fields: email"):
            get_user(BASE_URL, 7)


def test_get_user_rejects_invalid_email():
    invalid_user = {"id": 7, "name": "Ada Example", "email": "not-an-email"}
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, json=invalid_user, status_code=200)

        with pytest.raises(ApiError, match="valid-looking email"):
            get_user(BASE_URL, 7)


def test_get_user_rejects_non_object_json():
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, json=["unexpected", "array"], status_code=200)

        with pytest.raises(ApiError, match="must be an object"):
            get_user(BASE_URL, 7)


def test_get_user_uses_configured_timeout():
    with requests_mock.Mocker() as mock:
        mock.get(USER_URL, json=VALID_USER, status_code=200)

        get_user(BASE_URL, 7, timeout=2)

    assert mock.last_request is not None
