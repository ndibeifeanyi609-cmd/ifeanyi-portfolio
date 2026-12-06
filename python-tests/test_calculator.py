"""Beginner Python unit-testing practice for the portfolio.

These are learning exercises, not tests of the ChatTBM application.
"""

import pytest


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        (5, 3, 8),
        (-5, 2, -3),
        (0, 0, 0),
        (100, 250, 350),
    ],
)
def test_add(left, right, expected):
    assert add(left, right) == expected


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        (10, 4, 6),
        (4, 10, -6),
        (0, 0, 0),
    ],
)
def test_subtract(left, right, expected):
    assert subtract(left, right) == expected


def test_multiply():
    assert multiply(4, 3) == 12


def test_multiply_by_zero():
    assert multiply(9, 0) == 0


def test_divide():
    assert divide(20, 4) == 5


def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


def test_divide_negative_numbers():
    assert divide(-20, 4) == -5
