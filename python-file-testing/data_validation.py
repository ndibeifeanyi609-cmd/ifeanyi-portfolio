"""Small contact-record validator for input-validation testing practice."""

import re


_EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def validate_contact_record(record):
    """Validate and normalize a synthetic contact record.

    Required fields: name (non-empty string), email (email-like string),
    and age (integer from 13 through 120). Boolean values are not ages.
    """
    if not isinstance(record, dict):
        raise ValueError("record must be an object")

    required = ("name", "email", "age")
    missing = [field for field in required if field not in record]
    if missing:
        raise ValueError(f"missing required fields: {', '.join(missing)}")

    name = record["name"]
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a non-empty string")

    email = record["email"]
    if not isinstance(email, str) or not _EMAIL_PATTERN.fullmatch(email):
        raise ValueError("email must be a valid-looking email address")

    age = record["age"]
    if isinstance(age, bool) or not isinstance(age, int):
        raise ValueError("age must be an integer")
    if not 13 <= age <= 120:
        raise ValueError("age must be between 13 and 120")

    return {
        "name": name.strip(),
        "email": email.strip().lower(),
        "age": age,
    }
