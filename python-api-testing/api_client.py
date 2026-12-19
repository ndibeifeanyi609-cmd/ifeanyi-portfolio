"""Small example API client used for isolated testing practice."""

import requests


class ApiError(Exception):
    """Raised when the API response is unsuccessful or invalid."""


def get_user(base_url, user_id, timeout=5):
    """Fetch a user and validate the minimum expected JSON fields."""
    url = f"{base_url.rstrip('/')}/users/{user_id}"

    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise ApiError(f"User request failed: {exc}") from exc

    try:
        payload = response.json()
    except ValueError as exc:
        raise ApiError("Response body is not valid JSON") from exc

    if not isinstance(payload, dict):
        raise ApiError("Response JSON must be an object")

    required_fields = ("id", "name", "email")
    missing_fields = [field for field in required_fields if field not in payload]
    if missing_fields:
        raise ApiError(f"Response is missing fields: {', '.join(missing_fields)}")

    # bool is a subclass of int in Python, but it is not a valid user ID.
    if isinstance(payload["id"], bool) or not isinstance(payload["id"], int):
        raise ApiError("User id must be an integer")
    if payload["id"] != user_id:
        raise ApiError("Response user id does not match requested user id")
    if not isinstance(payload["name"], str) or not payload["name"].strip():
        raise ApiError("User name must be a non-empty string")
    if not isinstance(payload["email"], str) or "@" not in payload["email"]:
        raise ApiError("User email must be a valid-looking email address")

    return payload
