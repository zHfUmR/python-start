"""05_collections 练习。

运行：uv run pytest lessons/05_collections/

【缩进提示】
- 函数体缩进 4 个空格；循环体、if 块每层再缩进 4。
- 例：函数里的 for -> 循环里的 if -> if 里的语句，缩进依次是 4 / 8 / 12。
- 推导式一行写完时不用额外缩进；太长可以放进 [] 或 () 里换行，
  括号内部怎么缩进都不影响代码块（但建议统一）。
- 减少缩进表示退出代码块，return 要回到函数体那一层。
"""


def unique_in_order(items: list[int]) -> list[int]:
    """去重并保持第一次出现的顺序：[2, 1, 2, 3, 1] -> [2, 1, 3]。"""
    # 若用循环：for 缩进 4，if 缩进 8，append 所在语句缩进 12
    raise NotImplementedError("请实现 unique_in_order")


def word_frequency(text: str) -> dict[str, int]:
    """统计每个单词出现次数（转小写，按空白切分）。"""
    raise NotImplementedError("请实现 word_frequency")


def invert_dict(mapping: dict[str, str]) -> dict[str, str]:
    """键值互换：{"a": "1", "b": "2"} -> {"1": "a", "2": "b"}。"""
    raise NotImplementedError("请实现 invert_dict")


def flatten(matrix: list[list[int]]) -> list[int]:
    """把二维列表拍平：[[1, 2], [3]] -> [1, 2, 3]。"""
    raise NotImplementedError("请实现 flatten")


def top_n(scores: dict[str, int], n: int) -> list[str]:
    """按分数从高到低返回前 n 个名字：{"小明": 90, "小红": 95} -> ["小红", "小明"]。"""
    raise NotImplementedError("请实现 top_n")
