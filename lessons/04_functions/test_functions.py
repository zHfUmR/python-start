from functions_exercises import (
    apply_twice,
    average,
    factorial,
    make_multiplier,
    word_lengths,
)


def test_average() -> None:
    assert average(1, 2, 3) == 2.0
    assert average(5) == 5.0
    assert average() == 0.0


def test_apply_twice() -> None:
    assert apply_twice(lambda x: x * 2, 3) == 12
    assert apply_twice(lambda s: s + "!", "hi") == "hi!!"


def test_make_multiplier() -> None:
    times3 = make_multiplier(3)
    times10 = make_multiplier(10)
    assert times3(5) == 15
    assert times10(5) == 50
    assert times3(2) == 6  # 两次调用互不影响


def test_word_lengths() -> None:
    words = ["a", "bb", "ccc"]
    assert word_lengths(words) == {"a": 1, "bb": 2, "ccc": 3}
    assert word_lengths(words, min_length=2) == {"bb": 2, "ccc": 3}
    assert word_lengths([]) == {}


def test_factorial() -> None:
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
