"""03_control_flow 练习。

运行：uv run pytest lessons/03_control_flow/

【缩进提示】（本模块重点练习）
- if / elif / else 三个关键字必须对齐在同一列；它们下面的语句各自再多缩进 4。
- else 属于它上面最近的同层 if，不能缩进到 if 里面。
- for / while 同 if：循环体缩进 4；循环里的 if 再缩进一层。
- break / continue / return 缩进在哪个块里，就属于哪个块。
- 报 IndentationError 时，先看报错行号，再检查上一行是不是以冒号结尾。
- 示例（最左侧是第 0 列）：

def f(x):              # 顶格
    if x > 0:          # 缩进 4（函数体）
        return "正"    # 缩进 8（if 块）
    else:              # 缩进 4，与 if 对齐
        return "非正"  # 缩进 8（else 块）
"""


def grade(score: int) -> str:
    """>=90 优秀；>=75 良好；>=60 及格；其余 不及格。"""
    raise NotImplementedError("请实现 grade")


def fizzbuzz(n: int) -> list[str]:
    """1 到 n：3 的倍数 Fizz，5 的倍数 Buzz，15 的倍数 FizzBuzz，其余 str(数字)。"""
    # for 与函数体其他语句同列（4 空格）；for 里的 if/elif/else 缩进 8；分支里的语句缩进 12
    raise NotImplementedError("请实现 fizzbuzz")


def sum_evens(numbers: list[int]) -> int:
    """返回列表中所有偶数的和。"""
    raise NotImplementedError("请实现 sum_evens")


def find_first(items: list[str], target: str) -> int:
    """返回 target 第一次出现的下标，找不到返回 -1。"""
    raise NotImplementedError("请实现 find_first")


def collatz_steps(n: int) -> int:
    """Collatz 猜想：偶数就除以 2，奇数就乘 3 加 1，返回变成 1 需要的步数。"""
    # while 在函数体层（4 空格）；循环体以及里面的 if/else 缩进 8
    raise NotImplementedError("请实现 collatz_steps")
