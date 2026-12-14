"""01_hello：程序入口、print、变量、类型与输入。

运行：uv run python lessons/01_hello/examples.py
"""


def section(title: str) -> None:
    """打印一个小标题，方便区分输出段落。"""
    print(f"\n--- {title} ---")


def demo_print() -> None:
    section("print 输出")
    print("Hello, Python!")
    print("第一行", "第二行", sep=" | ")  # sep 控制分隔符
    print("不换行...", end="")
    print("接到上一行")
    print(42, 3.14, True, None)  # 可以一次打印多个值


def demo_variables() -> None:
    section("变量与类型")
    name = "小明"  # str 字符串
    age = 18  # int 整数
    height = 1.75  # float 小数
    is_student = True  # bool 布尔值
    nothing = None  # None 表示“还没有值”

    print(name, age, height, is_student, nothing)
    print(type(name), type(age), type(height), type(is_student), type(nothing))

    age = age + 1  # 变量可以重新赋值
    print(f"{name} 明年 {age} 岁，身高 {height} 米，是学生：{is_student}")


def demo_input() -> None:
    section("input 输入（需要你在终端手动取消注释）")
    # input() 会暂停程序，等你输入一行文字，返回的永远是 str
    # name = input("你的名字：")
    # age = int(input("你的年龄："))   # 需要数字时手动转换
    # print(f"你好，{name}！明年你 {age + 1} 岁。")
    print("input 示例已注释，动手时自己去掉 # 试一次。")


def demo_name_main() -> None:
    section("if __name__ == '__main__'")
    print(f"当前文件执行时的 __name__ = {__name__}")
    print("作为脚本直接运行：__name__ == '__main__'")
    print("被别的文件 import 时：__name__ 是模块名，下面 main() 不会执行")


def main() -> None:
    demo_print()
    demo_variables()
    demo_input()
    demo_name_main()


if __name__ == "__main__":
    main()
