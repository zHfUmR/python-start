"""04_functions 练习。

运行：uv run pytest lessons/04_functions/

【缩进提示】
- 函数体比 def 多缩进 4 个空格；return 写在函数体这一层。
- 函数里再定义函数（闭包）时，每多一层 def 就再缩进 4。
- 递归调用只是函数体里的一条普通语句，缩进 4。
- 示例（最左侧是第 0 列）：

def outer():         # 顶格
    def inner():     # 4 空格：inner 的定义在 outer 函数体内
        return 1     # 8 空格：inner 的函数体
    return inner     # 4 空格：回到 outer 函数体
"""

from collections.abc import Callable


def average(*numbers: float) -> float:
    """返回平均值；没有参数时返回 0.0。"""
    raise NotImplementedError("请实现 average")


def apply_twice(func: Callable[[int], int], value: int) -> int:
    """把 func 连续应用两次：apply_twice(lambda x: x * 2, 3) == 12。"""
    raise NotImplementedError("请实现 apply_twice")


def make_multiplier(factor: int) -> Callable[[int], int]:
    """返回一个“乘以 factor”的函数：times3 = make_multiplier(3); times3(5) == 15。"""
    # 内层 def 缩进 4（在当前函数体内）；内层 return 缩进 8（在内层函数体内）
    raise NotImplementedError("请实现 make_multiplier")


def word_lengths(words: list[str], min_length: int = 1) -> dict[str, int]:
    """返回 {单词: 长度}，只保留长度 >= min_length 的单词。"""
    raise NotImplementedError("请实现 word_lengths")


def factorial(n: int) -> int:
    """用递归计算 n 的阶乘，0! == 1。"""
    raise NotImplementedError("请实现 factorial")
