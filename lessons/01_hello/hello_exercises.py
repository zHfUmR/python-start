"""01_hello 练习。

规则：把每个函数里的 raise NotImplementedError(...) 换成你的实现，
然后运行：uv run pytest lessons/01_hello/
全部通过后，对照 hello_solutions.py 看参考答案。
"""


def greet(name: str) -> str:
    """返回问候语，例如 greet("小明") == "你好，小明！"。"""
    raise NotImplementedError("请实现 greet")


def rectangle_area(width: float, height: float) -> float:
    """返回长方形面积。"""
    raise NotImplementedError("请实现 rectangle_area")


def seconds_to_hms(total_seconds: int) -> str:
    """把总秒数转成 "X小时Y分Z秒"，例如 3661 -> "1小时1分1秒"。"""
    raise NotImplementedError("请实现 seconds_to_hms")


def bmi(weight_kg: float, height_m: float) -> float:
    """返回 BMI，结果保留 1 位小数，公式：体重 / 身高²。"""
    raise NotImplementedError("请实现 bmi")
