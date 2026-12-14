"""06_files_json 参考答案。"""

import csv
import json
from pathlib import Path
from typing import Any


def write_lines(path: Path, lines: list[str]) -> None:
    content = "".join(line + "\n" for line in lines)
    path.write_text(content, encoding="utf-8")


def read_numbers(path: Path) -> list[int]:
    text = path.read_text(encoding="utf-8")
    return [int(line.strip()) for line in text.splitlines() if line.strip()]


def save_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def average_from_csv(path: Path, column: str) -> float:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return 0.0
    return sum(float(row[column]) for row in rows) / len(rows)
