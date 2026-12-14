"""10_capstone_todo 参考答案（完整可运行）。"""

import argparse
import json
import sys
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parents[2] / "data" / "todos.json"


def load_todos(path: Path = DEFAULT_DATA) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_todos(path: Path, todos: list[dict]) -> None:
    path.write_text(json.dumps(todos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def add_todo(todos: list[dict], text: str) -> dict:
    item = {"text": text, "done": False}
    todos.append(item)
    return item


def complete_todo(todos: list[dict], index: int) -> bool:
    if not 1 <= index <= len(todos):
        return False
    todos[index - 1]["done"] = True
    return True


def remove_todo(todos: list[dict], index: int) -> bool:
    if not 1 <= index <= len(todos):
        return False
    del todos[index - 1]
    return True


def format_todos(todos: list[dict]) -> str:
    if not todos:
        return "(暂无待办)"
    lines = []
    for number, todo in enumerate(todos, start=1):
        mark = "x" if todo["done"] else " "
        lines.append(f"{number}. [{mark}] {todo['text']}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="命令行待办清单")
    parser.add_argument("--file", type=Path, default=DEFAULT_DATA, help="数据文件路径")
    sub = parser.add_subparsers(dest="command", required=True)

    add_parser = sub.add_parser("add", help="添加待办")
    add_parser.add_argument("text")

    sub.add_parser("list", help="查看全部")

    done_parser = sub.add_parser("done", help="完成第 N 条")
    done_parser.add_argument("index", type=int)

    remove_parser = sub.add_parser("remove", help="删除第 N 条")
    remove_parser.add_argument("index", type=int)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    todos = load_todos(args.file)
    if args.command == "add":
        add_todo(todos, args.text)
        save_todos(args.file, todos)
        print(f"已添加：{args.text}")
    elif args.command == "list":
        print(format_todos(todos))
    elif args.command == "done":
        if complete_todo(todos, args.index):
            save_todos(args.file, todos)
            print(f"已完成第 {args.index} 条")
        else:
            print("序号无效", file=sys.stderr)
            return 1
    elif args.command == "remove":
        if remove_todo(todos, args.index):
            save_todos(args.file, todos)
            print(f"已删除第 {args.index} 条")
        else:
            print("序号无效", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
