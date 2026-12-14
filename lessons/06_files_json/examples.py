"""06_files_json：文件读写、pathlib、json、csv。

运行：uv run python lessons/06_files_json/examples.py
（样例数据在项目根目录的 data/ 下）
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def demo_read_text() -> None:
    section("读文本文件")
    path = DATA / "notes.txt"
    with open(path, encoding="utf-8") as f:
        content = f.read()
    print(content)
    lines = content.splitlines()
    print("行数:", len(lines))


def demo_write_text() -> None:
    section("写文本文件（临时文件，用完就删）")
    out = Path(__file__).parent / "_scratch_demo.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write("第一行\n第二行\n")
    print(out.read_text(encoding="utf-8"))
    out.unlink()  # 删掉临时文件


def demo_pathlib() -> None:
    section("pathlib 路径操作")
    path = DATA / "notes.txt"
    print(path, "|", path.name, "|", path.suffix, "|", path.parent.name)
    print("存在:", path.exists())
    print("第一行:", path.read_text(encoding="utf-8").splitlines()[0])
    # Path(__file__).resolve() 可以拿到当前文件的绝对路径


def demo_json_string() -> None:
    section("json：字符串 <-> Python 对象")
    text = '{"name": "小明", "score": 90}'
    data = json.loads(text)
    print(data, data["name"])
    print(json.dumps(data, ensure_ascii=False, indent=2))
    # 能序列化的只有 dict/list/str/int/float/bool/None


def demo_json_file() -> None:
    section("json 文件读写")
    path = DATA / "todos.json"
    todos = json.loads(path.read_text(encoding="utf-8"))
    print(todos)
    out = Path(__file__).parent / "_scratch_todos.json"
    out.write_text(json.dumps(todos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("写回后:", json.loads(out.read_text(encoding="utf-8")))
    out.unlink()


def demo_csv() -> None:
    section("csv：读表格")
    with open(DATA / "students.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        print(row["name"], int(row["score"]))


def main() -> None:
    demo_read_text()
    demo_write_text()
    demo_pathlib()
    demo_json_string()
    demo_json_file()
    demo_csv()


if __name__ == "__main__":
    main()
