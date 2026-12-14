"""02_types_strings：数字运算、字符串方法、f-string 与类型转换。

运行：uv run python lessons/02_types_strings/examples.py
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def demo_numbers() -> None:
    section("数字运算")
    print(7 + 2, 7 - 2, 7 * 2, 7 / 2)  # / 的结果永远是 float
    print(7 // 2, 7 % 2, 7**2)  # 整除、取余、幂
    print(round(3.14159, 2))  # 保留 2 位小数
    print(abs(-5), max(1, 5, 3), min([1, 5, 3]))
    print(0.1 + 0.2)  # 浮点数不精确，比较小数要小心


def demo_conversion() -> None:
    section("类型转换")
    print(type("42"), type(42), type(4.2), type(True))  # noqa: UP003  故意演示 type()
    print(int("42"), float("4.2"), str(42))
    print(int(4.9))  # 小数转整数：直接截断，不是四舍五入
    print(bool(0), bool(""), bool([]), bool("0"))  # 空值/0/空容器为 False
    print("年龄：" + str(18))  # 字符串只能和字符串相加


def demo_strings() -> None:
    section("字符串常用方法")
    s = "  Hello, Python World  "
    print(repr(s))
    print(s.strip())  # 去掉两端空白
    print(s.strip().lower(), s.strip().upper())
    print("hello".capitalize(), "hello world".title())
    print("a,b,c".split(","))  # -> ["a", "b", "c"]
    print("-".join(["a", "b", "c"]))  # -> "a-b-c"
    print("hello".replace("l", "L"))
    print("hello".startswith("he"), "hello".endswith("lo"), "ell" in "hello")
    print("ha" * 3, "abc"[0], "abc"[-1], len("abc"))


def demo_fstring() -> None:
    section("f-string 格式化")
    name, score = "小明", 92.5
    print(f"{name} 考了 {score} 分")
    print(f"{score:.1f} 分")  # 保留 1 位小数
    print(f"{0.256:.1%}")  # 百分比
    print(f"{1234567:,}")  # 千分位
    print(f"|{'abc':>6}|{'abc':<6}|")  # 右对齐 / 左对齐
    print(f"{name=}")  # 调试用：打印 变量名=值


def demo_escape() -> None:
    section("转义与多行字符串")
    print("第一行\n第二行")
    print('他说："你好"')
    print("C:\\Users\\me")
    text = """多行字符串
    可以原样换行"""
    print(text)


def main() -> None:
    demo_numbers()
    demo_conversion()
    demo_strings()
    demo_fstring()
    demo_escape()


if __name__ == "__main__":
    main()
