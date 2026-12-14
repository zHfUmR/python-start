"""08_errors_modules 参考答案。"""


class InvalidScoreError(ValueError):
    """分数非法时抛出的自定义异常。"""


def safe_int(text: str, default: int = 0) -> int:
    try:
        return int(text.strip())
    except ValueError:
        return default


def safe_divide(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        return None


def validate_score(score: int) -> None:
    if not 0 <= score <= 100:
        raise InvalidScoreError(f"分数必须在 0~100 之间，收到 {score}")


def parse_numbers(text: str) -> list[int]:
    result = []
    for part in text.split(","):
        try:
            result.append(int(part.strip()))
        except ValueError:
            continue
    return result
