"""Small SQLite data-access helpers for isolated database testing practice."""

import sqlite3


def initialize_db(connection):
    """Create the synthetic users table and its constraints."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL CHECK (length(trim(name)) > 0),
            email TEXT NOT NULL UNIQUE
        )
        """
    )


def create_user(connection, name, email):
    """Insert a user safely and return the generated row ID."""
    cursor = connection.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email),
    )
    return cursor.lastrowid


def get_user_by_email(connection, email):
    """Return one user as a dictionary, or None when not found."""
    row = connection.execute(
        "SELECT id, name, email FROM users WHERE email = ?",
        (email,),
    ).fetchone()
    return dict(row) if row is not None else None


def update_user_email(connection, user_id, new_email):
    """Update an email and return the number of affected rows."""
    cursor = connection.execute(
        "UPDATE users SET email = ? WHERE id = ?",
        (new_email, user_id),
    )
    return cursor.rowcount


def delete_user(connection, user_id):
    """Delete a user and return the number of affected rows."""
    cursor = connection.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,),
    )
    return cursor.rowcount


def count_users(connection):
    """Return the number of stored users."""
    return connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
