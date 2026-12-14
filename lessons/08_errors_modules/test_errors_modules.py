import pytest
from errors_modules_exercises import (
    InvalidScoreError,
    parse_numbers,
    safe_divide,
    safe_int,
    validate_score,
)


def test_safe_int() -> None:
    assert safe_int("42") == 42
    assert safe_int(" 7 ") == 7
    assert safe_int("abc") == 0
    assert safe_int("abc", -1) == -1


def test_safe_divide() -> None:
    assert safe_divide(6, 3) == 2.0
    assert safe_divide(1, 0) is None


def test_validate_score() -> None:
    assert validate_score(0) is None
    assert validate_score(100) is None
    assert issubclass(InvalidScoreError, ValueError)
    with pytest.raises(InvalidScoreError):
        validate_score(101)
    with pytest.raises(InvalidScoreError):
        validate_score(-1)


def test_parse_numbers() -> None:
    assert parse_numbers("1,2,x,3") == [1, 2, 3]
    assert parse_numbers("") == []
