"""Additional file utility tests for paths, encoding and JSON values."""

import json

import pytest

from file_utils import load_json_file, read_text_file, write_json_file, write_text_file


def test_write_text_returns_destination_path(tmp_path):
    destination = tmp_path / "result.txt"

    result = write_text_file(destination, "complete")

    assert result == destination
    assert result.exists()


def test_read_text_supports_an_explicit_encoding(tmp_path):
    destination = tmp_path / "message.txt"
    destination.write_text("café", encoding="utf-8")

    assert read_text_file(destination, encoding="utf-8") == "café"


@pytest.mark.parametrize("payload", [None, [], "text", 42, {"active": True}])
def test_json_round_trip_supports_json_value_types(tmp_path, payload):
    destination = tmp_path / "value.json"

    write_json_file(destination, payload)

    assert load_json_file(destination) == payload


def test_load_json_rejects_empty_file(tmp_path):
    destination = tmp_path / "empty.json"
    destination.write_text("", encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        load_json_file(destination)


def test_json_writer_returns_destination_path(tmp_path):
    destination = tmp_path / "report.json"

    result = write_json_file(destination, {"passed": 3})

    assert result == destination
    assert result.exists()
