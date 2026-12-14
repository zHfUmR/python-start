from stdlib_tools_exercises import (
    days_between,
    group_by_first_letter,
    roll_dice,
    top_words,
)


def test_days_between() -> None:
    assert days_between("2024-01-01", "2024-01-31") == 30
    assert days_between("2024-01-01", "2024-01-01") == 0
    assert days_between("2024-01-31", "2024-01-01") == -30


def test_top_words() -> None:
    assert top_words("a b a c b a", 2) == [("a", 3), ("b", 2)]
    assert top_words("Hello hello WORLD", 1) == [("hello", 2)]
    assert top_words("", 3) == []


def test_group_by_first_letter() -> None:
    result = group_by_first_letter(["apple", "avocado", "banana"])
    assert result == {"a": ["apple", "avocado"], "b": ["banana"]}
    assert group_by_first_letter([]) == {}


def test_roll_dice() -> None:
    assert len(roll_dice(5, 1)) == 5
    assert roll_dice(5, 1) == roll_dice(5, 1)
    assert roll_dice(5, 1) != roll_dice(5, 2)
    assert all(1 <= value <= 6 for value in roll_dice(100, 42))
