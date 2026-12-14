"""05_collections 练习。

运行：uv run pytest lessons/05_collections/
"""


def unique_in_order(items: list[int]) -> list[int]:
    """去重并保持第一次出现的顺序：[2, 1, 2, 3, 1] -> [2, 1, 3]。"""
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
