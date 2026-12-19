"""Database tests for CRUD, constraints, parameter safety and transactions."""

import sqlite3

import pytest

from db_client import (
    count_users,
    create_user,
    delete_user,
    get_user_by_email,
    update_user_email,
)


def test_create_user_returns_id_and_persists_record(db_connection):
    user_id = create_user(db_connection, "Ada Example", "ada@example.test")

    user = get_user_by_email(db_connection, "ada@example.test")

    assert user_id == 1
    assert user == {
        "id": user_id,
        "name": "Ada Example",
        "email": "ada@example.test",
    }


def test_get_user_returns_none_when_record_is_missing(db_connection):
    assert get_user_by_email(db_connection, "missing@example.test") is None


def test_update_user_email_changes_only_target_record(db_connection):
    first_id = create_user(db_connection, "Ada", "ada@example.test")
    create_user(db_connection, "Grace", "grace@example.test")

    affected = update_user_email(db_connection, first_id, "ada.new@example.test")

    assert affected == 1
    assert get_user_by_email(db_connection, "ada.new@example.test")["id"] == first_id
    assert get_user_by_email(db_connection, "grace@example.test") is not None


def test_duplicate_email_update_preserves_original_records(db_connection):
    ada_id = create_user(db_connection, "Ada", "ada@example.test")
    grace_id = create_user(db_connection, "Grace", "grace@example.test")

    with pytest.raises(sqlite3.IntegrityError):
        update_user_email(db_connection, ada_id, "grace@example.test")

    assert get_user_by_email(db_connection, "ada@example.test")["id"] == ada_id
    assert get_user_by_email(db_connection, "grace@example.test")["id"] == grace_id
    assert count_users(db_connection) == 2


def test_update_returns_zero_for_unknown_user(db_connection):
    assert update_user_email(db_connection, 999, "nobody@example.test") == 0


def test_delete_user_removes_record(db_connection):
    user_id = create_user(db_connection, "Ada", "ada@example.test")

    affected = delete_user(db_connection, user_id)

    assert affected == 1
    assert count_users(db_connection) == 0


def test_delete_returns_zero_for_unknown_user(db_connection):
    assert delete_user(db_connection, 999) == 0


def test_duplicate_email_is_rejected_by_unique_constraint(db_connection):
    create_user(db_connection, "Ada", "shared@example.test")

    with pytest.raises(sqlite3.IntegrityError):
        create_user(db_connection, "Grace", "shared@example.test")


@pytest.mark.parametrize("name", ["", "   "])
def test_blank_name_is_rejected_by_check_constraint(db_connection, name):
    with pytest.raises(sqlite3.IntegrityError):
        create_user(db_connection, name, "person@example.test")


def test_query_treats_sql_injection_text_as_data(db_connection):
    create_user(db_connection, "Ada", "ada@example.test")

    result = get_user_by_email(
        db_connection,
        "' OR 1=1; DROP TABLE users; --",
    )

    assert result is None
    assert count_users(db_connection) == 1


def test_transaction_rolls_back_after_error(db_connection):
    with pytest.raises(RuntimeError, match="force rollback"):
        with db_connection:
            create_user(db_connection, "Ada", "ada@example.test")
            raise RuntimeError("force rollback")

    assert count_users(db_connection) == 0


def test_transaction_commits_successfully(db_connection):
    with db_connection:
        user_id = create_user(
            db_connection,
            "Ada",
            "ada@example.test",
        )

    user = get_user_by_email(db_connection, "ada@example.test")

    assert user is not None
    assert user["id"] == user_id
    assert count_users(db_connection) == 1


def test_count_users_tracks_insertions(db_connection):
    assert count_users(db_connection) == 0

    create_user(db_connection, "Ada", "ada@example.test")
    create_user(db_connection, "Grace", "grace@example.test")

    assert count_users(db_connection) == 2
