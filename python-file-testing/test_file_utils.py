"""File I/O tests using pytest temporary directories and synthetic content."""

import json

import pytest

from file_utils import (
    load_json_file,
    read_text_file,
    write_json_file,
    write_text_file,
)


def test_write_and_read_text_file_round_trip(tmp_path):
    path = tmp_path / "notes.txt"

    write_text_file(path, "QA practice notes")

    assert read_text_file(path) == "QA practice notes"


def test_text_file_preserves_unicode(tmp_path):
    path = tmp_path / "unicode.txt"
    content = "Résumé — café — testing"

    write_text_file(path, content)

    assert read_text_file(path) == content


def test_read_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_text_file(tmp_path / "missing.txt")


def test_read_directory_raises_is_a_directory_error(tmp_path):
    with pytest.raises(IsADirectoryError):
        read_text_file(tmp_path)


def test_read_invalid_utf8_raises_decode_error(tmp_path):
    path = tmp_path / "invalid.txt"
    path.write_bytes(b"valid-prefix-\xff")

    with pytest.raises(UnicodeDecodeError):
        read_text_file(path)


def test_write_rejects_non_string_content(tmp_path):
    with pytest.raises(TypeError, match="content must be a string"):
        write_text_file(tmp_path / "notes.txt", 123)


def test_write_to_missing_parent_fails_by_default(tmp_path):
    path = tmp_path / "missing" / "notes.txt"

    with pytest.raises(FileNotFoundError):
        write_text_file(path, "content")


def test_write_can_create_parent_directories(tmp_path):
    path = tmp_path / "nested" / "folder" / "notes.txt"

    write_text_file(path, "created", create_parents=True)

    assert path.read_text(encoding="utf-8") == "created"


def test_write_text_overwrites_existing_content(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("old", encoding="utf-8")

    write_text_file(path, "new")

    assert path.read_text(encoding="utf-8") == "new"


def test_write_and_load_json_round_trip(tmp_path):
    path = tmp_path / "profile.json"
    payload = {"name": "Ada Example", "active": True, "tags": ["qa", "python"]}

    write_json_file(path, payload)
    result = load_json_file(path)

    assert result == payload


def test_json_writer_can_create_parent_directories(tmp_path):
    path = tmp_path / "reports" / "run" / "summary.json"

    write_json_file(path, {"passed": 4}, create_parents=True)

    assert load_json_file(path) == {"passed": 4}


def test_load_invalid_json_raises_decode_error(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text('{"name": ', encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        load_json_file(path)


def test_load_json_rejects_invalid_utf8(tmp_path):
    path = tmp_path / "invalid.json"
    path.write_bytes(b'{"name":"\xff"}')

    with pytest.raises(UnicodeDecodeError):
        load_json_file(path)


def test_json_writer_keeps_unicode_readable(tmp_path):
    path = tmp_path / "unicode.json"

    write_json_file(path, {"label": "café"})

    assert "café" in path.read_text(encoding="utf-8")
