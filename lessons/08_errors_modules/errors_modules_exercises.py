"""08_errors_modules 练习。

运行：uv run pytest lessons/08_errors_modules/
"""


class InvalidScoreError(ValueError):
    """分数非法时抛出的自定义异常。"""


def safe_int(text: str, default: int = 0) -> int:
    """尝试转成整数；失败时返回 default（不抛异常）。"""
    raise NotImplementedError("请实现 safe_int")


def safe_divide(a: float, b: float) -> float | None:
    """a / b；除数为 0 时返回 None。"""
    raise NotImplementedError("请实现 safe_divide")


def validate_score(score: int) -> None:
    """0 <= score <= 100 时正常返回，否则 raise InvalidScoreError。"""
    raise NotImplementedError("请实现 validate_score")


def parse_numbers(text: str) -> list[int]:
    """把 "1,2,x,3" 解析成 [1, 2, 3]，无法转换的项跳过。"""
    raise NotImplementedError("请实现 parse_numbers")
