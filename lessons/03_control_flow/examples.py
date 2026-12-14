"""03_control_flow：if、for、while、break/continue、enumerate、zip、match。

运行：uv run python lessons/03_control_flow/examples.py
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def demo_if() -> None:
    section("if / elif / else")
    score = 85
    if score >= 90:
        level = "优秀"
    elif score >= 75:
        level = "良好"
    elif score >= 60:
        level = "及格"
    else:
        level = "不及格"
    print(f"分数 {score} -> {level}")
    print("及格" if score >= 60 else "不及格")  # 条件表达式


def demo_truthiness() -> None:
    section("真值判断")
    print(bool(0), bool(""), bool([]), bool({}), bool(None))  # 全是 False
    name = ""
    if not name:
        print("名字为空")
    # 推荐：if items: 而不是 if len(items) > 0:


def demo_for() -> None:
    section("for 循环")
    for i in range(3):
        print("range:", i)
    for i in range(2, 10, 2):
        print("带步长:", i)
    fruits = ["苹果", "香蕉", "橙子"]
    for fruit in fruits:
        print("水果:", fruit)
    for idx, fruit in enumerate(fruits, start=1):  # 同时拿序号
        print(idx, fruit)
    for name, score in [("小明", 90), ("小红", 85)]:  # 列表里拆包
        print(f"{name}: {score}")


def demo_while() -> None:
    section("while 循环")
    count = 3
    while count > 0:
        print("倒计时:", count)
        count -= 1

    total = 0
    n = 1
    while True:
        total += n
        n += 1
        if total > 10:
            break  # 提前结束循环
    print("累计到:", total)

    for i in range(5):
        if i == 2:
            continue  # 跳过本次，继续下一次
        print("跳过 2 ->", i)


def demo_zip() -> None:
    section("zip 配对")
    names = ["小明", "小红"]
    scores = [90, 85]
    for name, score in zip(names, scores, strict=True):
        print(f"{name}: {score}")


def demo_match() -> None:
    section("match（Python 3.10+）")
    command = "start"
    match command:
        case "start":
            print("启动")
        case "stop":
            print("停止")
        case _:
            print("未知命令")


def main() -> None:
    demo_if()
    demo_truthiness()
    demo_for()
    demo_while()
    demo_zip()
    demo_match()


if __name__ == "__main__":
    main()
