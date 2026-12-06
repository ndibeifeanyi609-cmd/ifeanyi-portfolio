"""Positive, negative and boundary tests for contact-record validation."""

import pytest

from data_validation import validate_contact_record


@pytest.fixture
def valid_record():
    return {"name": " Ada Example ", "email": "ADA@EXAMPLE.TEST", "age": 35}


def test_valid_record_is_normalized(valid_record):
    assert validate_contact_record(valid_record) == {
        "name": "Ada Example",
        "email": "ada@example.test",
        "age": 35,
    }


@pytest.mark.parametrize("record", [None, [], "profile", 42])
def test_non_object_record_is_rejected(record):
    with pytest.raises(ValueError, match="record must be an object"):
        validate_contact_record(record)


@pytest.mark.parametrize("missing", ["name", "email", "age"])
def test_missing_required_field_is_rejected(valid_record, missing):
    del valid_record[missing]

    with pytest.raises(ValueError, match=f"missing required fields: {missing}"):
        validate_contact_record(valid_record)


@pytest.mark.parametrize("name", ["", "   ", None, 123])
def test_invalid_name_is_rejected(valid_record, name):
    valid_record["name"] = name

    with pytest.raises(ValueError, match="name must be a non-empty string"):
        validate_contact_record(valid_record)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "plain-address",
        "missing-domain@",
        "@missing-name.test",
        "two@@example.test",
        "has space@example.test",
        None,
        123,
    ],
)
def test_invalid_email_is_rejected(valid_record, email):
    valid_record["email"] = email

    with pytest.raises(ValueError, match="email must be a valid-looking email address"):
        validate_contact_record(valid_record)


@pytest.mark.parametrize("age", ["35", 35.5, None, True, False])
def test_non_integer_age_is_rejected(valid_record, age):
    valid_record["age"] = age

    with pytest.raises(ValueError, match="age must be an integer"):
        validate_contact_record(valid_record)


@pytest.mark.parametrize("age", [13, 35, 120])
def test_age_boundaries_are_accepted(valid_record, age):
    valid_record["age"] = age

    assert validate_contact_record(valid_record)["age"] == age


@pytest.mark.parametrize("age", [12, 121, -1, 0])
def test_age_outside_allowed_range_is_rejected(valid_record, age):
    valid_record["age"] = age

    with pytest.raises(ValueError, match="age must be between 13 and 120"):
        validate_contact_record(valid_record)


def test_validator_does_not_mutate_input(valid_record):
    original = valid_record.copy()

    validate_contact_record(valid_record)

    assert valid_record == original
