"""02_types_strings 练习。

运行：uv run pytest lessons/02_types_strings/
"""


def count_vowels(text: str) -> int:
    """统计元音字母 a/e/i/o/u 的个数（不区分大小写）。"""
    raise NotImplementedError("请实现 count_vowels")


def format_price(amount: float) -> str:
    """返回 "¥12.50" 这样保留 2 位小数的价格。"""
    raise NotImplementedError("请实现 format_price")


def parse_student(line: str) -> dict:
    """把 "小明,90" 解析成 {"name": "小明", "score": 90}，自动去掉空格。"""
    raise NotImplementedError("请实现 parse_student")


def reverse_words(text: str) -> str:
    """把 "hello world" 变成 "world hello"（按空格切分后倒序）。"""
    raise NotImplementedError("请实现 reverse_words")


def normalize_phone(phone: str) -> str:
    """把 " 138-1234 5678 " 变成 "13812345678"（去掉空格和短横线）。"""
    raise NotImplementedError("请实现 normalize_phone")
