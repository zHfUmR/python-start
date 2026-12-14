"""01_hello 练习。

规则：把每个函数里的 raise NotImplementedError(...) 换成你的实现，
然后运行：uv run pytest lessons/01_hello/
全部通过后，对照 hello_solutions.py 看参考答案。

【缩进提示】
- def 顶格写；函数体（docstring、赋值、return 等）统一缩进 4 个空格。
- 同一层语句左边缘必须对齐；return 不要缩进到别的语句里面。
- 用 4 个空格，不要用 Tab；缩进不对会报 IndentationError。
"""


def greet(name: str) -> str:
    """返回问候语，例如 greet("小明") == "你好，小明！"。"""
    # raise NotImplementedError("请实现 greet")
    # 函数体这一层缩进 4：下面 return 与 docstring 左边缘对齐
    return f"你好，{name}！"


def rectangle_area(width: float, height: float) -> float:
    """返回长方形面积。"""
    # raise NotImplementedError("请实现 rectangle_area")
    return width * height


def seconds_to_hms(total_seconds: int) -> str:
    """把总秒数转成 "X小时Y分Z秒"，例如 3661 -> "1小时1分1秒"。"""
    # raise NotImplementedError("请实现 seconds_to_hms")
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    return f"{hours}小时{minutes}分{seconds}秒"


def bmi(weight_kg: float, height_m: float) -> float:
    """返回 BMI，结果保留 1 位小数，公式：体重 / 身高²。"""
    # raise NotImplementedError("请实现 bmi")
    return round(weight_kg / (height_m**2), 1)
