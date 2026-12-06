"""Additional SQLite tests for initialization and data isolation."""

from db_client import count_users, create_user, get_user_by_email, initialize_db


def test_initialize_db_can_be_called_more_than_once(db_connection):
    initialize_db(db_connection)
    initialize_db(db_connection)

    assert count_users(db_connection) == 0


def test_database_keeps_distinct_records_separate(db_connection):
    first_id = create_user(db_connection, "Ada", "ada@example.test")
    second_id = create_user(db_connection, "Grace", "grace@example.test")

    assert first_id != second_id
    assert get_user_by_email(db_connection, "ada@example.test")["name"] == "Ada"
    assert get_user_by_email(db_connection, "grace@example.test")["name"] == "Grace"
