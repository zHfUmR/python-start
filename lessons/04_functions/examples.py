"""04_functions：函数定义、参数、作用域、lambda、递归。

运行：uv run python lessons/04_functions/examples.py
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def add(a: int, b: int) -> int:
    """返回 a + b。"""
    return a + b


def demo_basic() -> None:
    section("定义与调用")
    print(add(2, 3))
    print(add(b=5, a=4))  # 关键字参数可以换顺序
    print(add(a=1, b=2))  # 更推荐：明确每个参数的意图


def demo_defaults() -> None:
    section("默认参数")

    def greet(name: str, greeting: str = "你好") -> str:
        return f"{greeting}，{name}！"

    print(greet("小明"))
    print(greet("小红", greeting="早上好"))


def demo_varargs() -> None:
    section("*args 与 **kwargs")

    def total(*numbers: float) -> float:
        return sum(numbers)

    print(total(1, 2, 3), total())

    def config(**options: object) -> dict:
        return dict(options)

    print(config(debug=True, retries=3))


def demo_multi_return() -> None:
    section("返回多个值")

    def min_max(numbers: list[int]) -> tuple[int, int]:
        return min(numbers), max(numbers)

    low, high = min_max([3, 1, 4, 1, 5])
    print(low, high)
    result = min_max([3, 1, 4, 1, 5])
    print(result)  # 实际是把两个值打包成了一个 tuple


def demo_scope() -> None:
    section("作用域")
    count = 0

    def increase() -> None:
        nonlocal count
        count += 1

    increase()
    increase()
    print("count =", count)
    # 更推荐：通过参数和返回值传递数据，而不是改外部变量


def demo_lambda() -> None:
    section("lambda 与排序")
    students = [("小明", 90), ("小红", 85), ("小刚", 95)]
    by_score = sorted(students, key=lambda s: s[1], reverse=True)
    print(by_score)
    words = ["banana", "apple", "cherry"]
    print(sorted(words, key=len))


def demo_recursion() -> None:
    section("递归")

    def factorial(n: int) -> int:
        if n <= 1:
            return 1
        return n * factorial(n - 1)

    print(factorial(5))


def demo_mutable_default() -> None:
    section("陷阱：默认参数不要用可变对象")

    def bad(item: str, items: list[str] = []) -> list[str]:  # 危险：所有调用共享同一个 list
        items.append(item)
        return items

    print(bad("a"), bad("b"))  # 看到 ['a'] 和 ['a', 'b'] 了吗？

    def good(item: str, items: list[str] | None = None) -> list[str]:
        items = [] if items is None else items
        items.append(item)
        return items

    print(good("a"), good("b"))


def main() -> None:
    demo_basic()
    demo_defaults()
    demo_varargs()
    demo_multi_return()
    demo_scope()
    demo_lambda()
    demo_recursion()
    demo_mutable_default()


if __name__ == "__main__":
    main()
