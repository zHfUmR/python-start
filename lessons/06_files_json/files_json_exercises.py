"""06_files_json 练习。

运行：uv run pytest lessons/06_files_json/
（测试会用 pytest 的 tmp_path 在临时目录里创建文件）
"""

from pathlib import Path
from typing import Any


def write_lines(path: Path, lines: list[str]) -> None:
    """把每行字符串写入文件，每行末尾加换行符，编码 utf-8。"""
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
    raise NotImplementedError("请实现 average_from_csv")
