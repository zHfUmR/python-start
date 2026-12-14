"""08_errors_modules：异常、raise、自定义异常、import 与模块。

运行：uv run python lessons/08_errors_modules/examples.py
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def demo_try_except() -> None:
    section("try / except / else / finally")
    for text in ["42", "abc", ""]:
        try:
            number = int(text)
        except ValueError:
            print(f"{text!r} 不是合法整数，跳过")
        else:
            print(f"{text!r} -> {number}")
        finally:
            print("  finally 每次都会执行")


def demo_exception_types() -> None:
    section("常见异常类型")
    examples = [
        ("ValueError", lambda: int("abc")),
        ("ZeroDivisionError", lambda: 1 / 0),
        ("KeyError", lambda: {}["missing"]),
        ("IndexError", lambda: [][0]),
        ("TypeError", lambda: "a" + 1),
    ]
    for name, func in examples:
        try:
            func()
        except (ValueError, ZeroDivisionError, KeyError, IndexError, TypeError) as exc:
            print(f"{name}: {type(exc).__name__} - {exc}")


def demo_raise() -> None:
    section("raise 抛出异常")

    def set_age(age: int) -> None:
        if age < 0:
            raise ValueError(f"年龄不能为负数：{age}")
        print("年龄设置成功:", age)

    set_age(18)
    try:
        set_age(-1)
    except ValueError as exc:
        print("捕获到:", exc)


def demo_custom_exception() -> None:
    section("自定义异常")

    class InvalidScoreError(ValueError):
        """分数不合法时抛出。"""

    def record_score(score: int) -> str:
        if not 0 <= score <= 100:
            raise InvalidScoreError(f"分数必须在 0~100 之间，收到 {score}")
        return f"已记录 {score} 分"

    try:
        record_score(120)
    except InvalidScoreError as exc:
        print("自定义异常:", exc)


def demo_import() -> None:
    section("import 与模块")
    import math
    from collections import Counter
    from math import sqrt

    print(math.pi)
    print(math.floor(3.7), sqrt(16))
    print(Counter("hello"))


def demo_module_main() -> None:
    section("模块入口与 __name__")
    print(f"本文件 __name__ = {__name__!r}")
    print("作为脚本运行时是 '__main__'，被 import 时是模块名")


def main() -> None:
    demo_try_except()
    demo_exception_types()
    demo_raise()
    demo_custom_exception()
    demo_import()
    demo_module_main()


if __name__ == "__main__":
    main()
