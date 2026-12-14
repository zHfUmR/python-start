from types_strings_exercises import (
    count_vowels,
    format_price,
    normalize_phone,
    parse_student,
    reverse_words,
)


def test_count_vowels() -> None:
    assert count_vowels("Hello World") == 3
    assert count_vowels("AEIOU") == 5
    assert count_vowels("xyz") == 0


def test_format_price() -> None:
    assert format_price(12.5) == "¥12.50"
    assert format_price(0) == "¥0.00"
    assert format_price(1234.567) == "¥1234.57"


def test_parse_student() -> None:
    assert parse_student("小明,90") == {"name": "小明", "score": 90}
    assert parse_student(" 小红 , 85 ") == {"name": "小红", "score": 85}


def test_reverse_words() -> None:
    assert reverse_words("hello world") == "world hello"
    assert reverse_words("python") == "python"


def test_normalize_phone() -> None:
    assert normalize_phone(" 138-1234 5678 ") == "13812345678"
