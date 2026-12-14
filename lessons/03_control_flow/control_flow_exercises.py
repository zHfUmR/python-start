"""03_control_flow 练习。

运行：uv run pytest lessons/03_control_flow/
"""


def grade(score: int) -> str:
    """>=90 优秀；>=75 良好；>=60 及格；其余 不及格。"""
    raise NotImplementedError("请实现 grade")


def fizzbuzz(n: int) -> list[str]:
    """1 到 n：3 的倍数 Fizz，5 的倍数 Buzz，15 的倍数 FizzBuzz，其余 str(数字)。"""
    raise NotImplementedError("请实现 fizzbuzz")


def sum_evens(numbers: list[int]) -> int:
    """返回列表中所有偶数的和。"""
    raise NotImplementedError("请实现 sum_evens")


def find_first(items: list[str], target: str) -> int:
    """返回 target 第一次出现的下标，找不到返回 -1。"""
    raise NotImplementedError("请实现 find_first")


def collatz_steps(n: int) -> int:
    """Collatz 猜想：偶数就除以 2，奇数就乘 3 加 1，返回变成 1 需要的步数。"""
    raise NotImplementedError("请实现 collatz_steps")
