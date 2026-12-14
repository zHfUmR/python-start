"""04_functions 参考答案。"""

from collections.abc import Callable


def average(*numbers: float) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))


def make_multiplier(factor: int) -> Callable[[int], int]:
    def multiply(value: int) -> int:
        return value * factor

    return multiply


def word_lengths(words: list[str], min_length: int = 1) -> dict[str, int]:
    return {word: len(word) for word in words if len(word) >= min_length}


def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)
