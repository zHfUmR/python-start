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
    # input()   # 会暂停程序，等你输入一行文字，返回的永远是 str
    # name = input("你的名字：")
    # age = int(input("你的年龄："))   # 需要数字时手动转换
    # print(f"你好，{name}！明年你 {age + 1} 岁。")
    print("input 示例已注释，动手时自己去掉 # 试一次。")


# 开头的 f 表示 f-string，{__name__} 会被替换成变量 __name__ 的实际值。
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


"""Python 给每个 .py 文件自动创建了一个变量 __name__，它的值只有两种：
运行方式	                                                __name__ 的值
直接运行这个文件（python examples.py 或 VS Code 的 Run）	    "__main__"
被别的文件 import	                                          模块名，即去掉 .py 的文件名，比如 "examples

这是全篇最关键的两行，被称为 main 守卫：

当直接运行本文件时，__name__ 等于 "__main__"，条件为 True，于是调用 main()，四个 demo 依次执行并打印输出。
当别的文件 import 本文件时，__name__ 等于 "examples"，条件为 False，main() 不会执行，只会定义好函数等待被调用。

Python 是从上到下执行的：

定义 demo_print、demo_variables、demo_input、demo_name_main —— 只是创建函数，不运行。
定义 main —— 同上。
执行到 if __name__ == "__main__":，判断发现为 True。
调用 main() → 依次调用四个 demo → 最后 demo_name_main() 打印出 __name__ = __main__。
注意：demo_name_main 是在 main() 被调用时才运行的，所以它打印的值是 __name__ 当时的实际值。

"""
if __name__ == "__main__":
    main()


"""
为什么非写这个守卫不可
一份文件两种身份：既能当脚本直接跑，又能被别的文件/测试 import 复用。
import 不该有副作用：导入一个模块不应该打印东西、不该改文件、不该发请求。
框架约定：pytest、uv、打包工具都认这个写法。

被 import 时会发生什么
比如测试文件里写：

python

import examples
Python 会把这个文件的顶层代码执行一遍：

各个 def 被登记（函数仍不会运行）
执行到守卫那一行："examples" == "__main__" 为 False，main() 不执行，不会打印任何东西
之后你可以按需调用：examples.demo_print()
这就是为什么你的 test_hello.py 可以 from hello_exercises import ... 
而不会触发一堆演示输出——练习文件里没有顶层调用，examples 文件加了守卫。
"""

"""
新手常见坑
写错成 if __name__ == "__main__": 里的 = 用成了赋值，或漏了下划线、用单下划线 _name_。
把 main() 写在 if 外面 → 一旦被 import 就自动执行。
以为 if __name__ == "__main__" 里的 main() 就是 Python 规定的：名字随便起，叫 run() 也行，只是大家习惯叫 main。
以为 -> None 会在运行时强制检查：不会，它只是给人和 IDE 看的注释式说明。
误以为 __name__ 的判断和“文件是不是叫 main.py”有关：无关，只看直接运行还是导入。
一句话总结：def main() 只是把要做的事列成清单，
if __name__ == "__main__": main() 才是“只有直接运行这个文件时才真正开工”的开关。

什么时候该加 if 守卫

场景	要不要
脚本 / CLI：python xxx.py 直接跑，也可能被 import 复用	✅ 要
被框架加载的对象：FastAPI 的 app、pytest 测试、被 import 的模块	❌ 通常不要
一个文件既被 import 又有 main()	✅ 要（否则 import 时就会执行）
一句话：要加 if 守卫的是“能被直接运行的程序文件”，不是“被 import 的库文件”。 
bus-agent-backend 把程序入口集中到了 3 个文件（MCP 服务、建索引脚本、评估跑批），
其余全是库；python-start 每个 examples.py 都可以直接运行，所以需要加。
"""
