"""Small file-handling helpers for isolated Python testing practice."""

import json
from pathlib import Path


def read_text_file(path, encoding="utf-8"):
    """Read a text file using an explicit encoding."""
    return Path(path).read_text(encoding=encoding)


def write_text_file(path, content, encoding="utf-8", create_parents=False):
    """Write text, optionally creating missing parent directories."""
    if not isinstance(content, str):
        raise TypeError("content must be a string")

    destination = Path(path)
    if create_parents:
        destination.parent.mkdir(parents=True, exist_ok=True)

    destination.write_text(content, encoding=encoding)
    return destination


def load_json_file(path, encoding="utf-8"):
    """Load JSON from a UTF-8 text file."""
    with Path(path).open("r", encoding=encoding) as file_handle:
        return json.load(file_handle)


def write_json_file(path, payload, encoding="utf-8", create_parents=False):
    """Write JSON with stable indentation and readable Unicode."""
    destination = Path(path)
    if create_parents:
        destination.parent.mkdir(parents=True, exist_ok=True)

    with destination.open("w", encoding=encoding) as file_handle:
        json.dump(payload, file_handle, ensure_ascii=False, indent=2)
        file_handle.write("\n")

    return destination
