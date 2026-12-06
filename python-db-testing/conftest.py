"""Reusable in-memory SQLite fixtures."""

# ruff: noqa: I001

import sqlite3

import pytest

from db_client import initialize_db


@pytest.fixture
def db_connection():
    """Provide a fresh isolated database for each test."""
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    initialize_db(connection)
    try:
        yield connection
    finally:
        connection.close()
