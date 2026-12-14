"""02_types_strings 练习。

运行：uv run pytest lessons/02_types_strings/

【缩进提示】
- 函数体缩进 4 个空格；return 和赋值语句必须左边缘对齐。
- 如果函数里写 for / if，每进入一个代码块再多缩进 4 个空格。
- 减少缩进 = 退出代码块；用空格，不要用 Tab。
- 示例（最左侧是第 0 列）：

def demo(items):        # 顶格
    for item in items:  # 4 空格（函数体）
        if item:        # 8 空格（for 的循环体）
            print(item) # 12 空格（if 块）
"""


def count_vowels(text: str) -> int:
    """统计元音字母 a/e/i/o/u 的个数（不区分大小写）。"""
    # 需要用循环时：for 写在这一层（4 空格），循环体里的语句再缩进到 8 空格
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
