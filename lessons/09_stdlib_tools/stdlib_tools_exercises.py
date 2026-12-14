"""09_stdlib_tools 练习。

运行：uv run pytest lessons/09_stdlib_tools/

【缩进提示】
- 函数体缩进 4；return 与其他语句对齐。
- 需要遍历时：for 缩进 4，循环体缩进 8；循环里的 if 缩进 8，if 里的语句缩进 12。
- 表达式太长时可用括号换行；括号内排版不影响语法层级。
"""


def days_between(start: str, end: str) -> int:
    """两个 "YYYY-MM-DD" 日期相差多少天（end - start）。"""
    raise NotImplementedError("请实现 days_between")


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """返回出现次数最多的前 n 个 (单词, 次数)，转小写、按空白切分。"""
    raise NotImplementedError("请实现 top_words")


def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """按首字母分组：["apple", "avocado", "banana"] -> {"a": [...], "b": [...]}。"""
    # 用循环时：for 缩进 4，循环体 8；循环里的 if 再缩进到 12
    raise NotImplementedError("请实现 group_by_first_letter")


def roll_dice(times: int, seed: int) -> list[int]:
    """用固定 seed 掷 times 次 1~6 的骰子，返回点数列表（同 seed 结果可复现）。"""
    raise NotImplementedError("请实现 roll_dice")
