"""01_hello 参考答案。"""


def greet(name: str) -> str:
    return f"你好，{name}！"


def rectangle_area(width: float, height: float) -> float:
    return width * height


def seconds_to_hms(total_seconds: int) -> str:
    hours, rest = divmod(total_seconds, 3600)
    minutes, seconds = divmod(rest, 60)
    return f"{hours}小时{minutes}分{seconds}秒"


def bmi(weight_kg: float, height_m: float) -> float:
    return round(weight_kg / height_m**2, 1)
