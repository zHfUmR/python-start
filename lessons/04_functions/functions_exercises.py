"""04_functions 练习。

运行：uv run pytest lessons/04_functions/
"""

from collections.abc import Callable


def average(*numbers: float) -> float:
    """返回平均值；没有参数时返回 0.0。"""
    raise NotImplementedError("请实现 average")


def apply_twice(func: Callable[[int], int], value: int) -> int:
    """把 func 连续应用两次：apply_twice(lambda x: x * 2, 3) == 12。"""
    raise NotImplementedError("请实现 apply_twice")


def make_multiplier(factor: int) -> Callable[[int], int]:
    """返回一个“乘以 factor”的函数：times3 = make_multiplier(3); times3(5) == 15。"""
    raise NotImplementedError("请实现 make_multiplier")


def word_lengths(words: list[str], min_length: int = 1) -> dict[str, int]:
    """返回 {单词: 长度}，只保留长度 >= min_length 的单词。"""
    raise NotImplementedError("请实现 word_lengths")


def factorial(n: int) -> int:
    """用递归计算 n 的阶乘，0! == 1。"""
    raise NotImplementedError("请实现 factorial")
