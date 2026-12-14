"""06_files_json 练习。

运行：uv run pytest lessons/06_files_json/
（测试会用 pytest 的 tmp_path 在临时目录里创建文件）

【缩进提示】
- with open(...) as f: 后面的代码块要缩进 4，读写操作都写在块里。
- with 块里再写 if / for，每进入一层再缩进 4。
- with 块结束（缩进回到函数体那层）文件才自动关闭。
- 用 4 个空格，不要用 Tab；缩进错了会报 IndentationError。
"""

from pathlib import Path
from typing import Any


def write_lines(path: Path, lines: list[str]) -> None:
    """把每行字符串写入文件，每行末尾加换行符，编码 utf-8。"""
    # with 块里的语句缩进 8（函数体 4 + with 块再 4）：with open(...) as f: 之后换行缩进
    raise NotImplementedError("请实现 write_lines")


def read_numbers(path: Path) -> list[int]:
    """读文件，每行一个整数；跳过空行和首尾空白。"""
    raise NotImplementedError("请实现 read_numbers")


def save_json(path: Path, data: Any) -> None:
    """把 data 写成 JSON 文件：ensure_ascii=False、indent=2，结尾换行，编码 utf-8。"""
    raise NotImplementedError("请实现 save_json")


def load_json(path: Path) -> Any:
    """读取并解析 JSON 文件。"""
    raise NotImplementedError("请实现 load_json")


def average_from_csv(path: Path, column: str) -> float:
    """读 CSV（第一行表头），返回指定数字列的平均值；没有数据行时返回 0.0。"""
    # with 块缩进 4；块里的 for / if 每层再缩进 4
    raise NotImplementedError("请实现 average_from_csv")
