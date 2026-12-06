"""Reusable fixtures for isolated API tests."""

import pytest
import requests_mock


@pytest.fixture
def api_mock():
    """Provide a fresh HTTP mock for each test."""
    with requests_mock.Mocker() as mock:
        yield mock


@pytest.fixture
def api_base_url():
    return "https://api.example.test"


@pytest.fixture
def valid_user():
    return {"id": 7, "name": "Ada Example", "email": "ada@example.test"}
