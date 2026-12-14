from collections_exercises import (
    flatten,
    invert_dict,
    top_n,
    unique_in_order,
    word_frequency,
)


def test_unique_in_order() -> None:
    assert unique_in_order([2, 1, 2, 3, 1]) == [2, 1, 3]
    assert unique_in_order([]) == []


def test_word_frequency() -> None:
    assert word_frequency("a b a") == {"a": 2, "b": 1}
    assert word_frequency("Hello hello WORLD") == {"hello": 2, "world": 1}
    assert word_frequency("") == {}


def test_invert_dict() -> None:
    assert invert_dict({"a": "1", "b": "2"}) == {"1": "a", "2": "b"}
    assert invert_dict({}) == {}


def test_flatten() -> None:
    assert flatten([[1, 2], [3]]) == [1, 2, 3]
    assert flatten([]) == []
    assert flatten([[], [4]]) == [4]


def test_top_n() -> None:
    scores = {"小明": 90, "小红": 95, "小刚": 85}
    assert top_n(scores, 2) == ["小红", "小明"]
    assert top_n(scores, 10) == ["小红", "小明", "小刚"]
    assert top_n(scores, 0) == []
