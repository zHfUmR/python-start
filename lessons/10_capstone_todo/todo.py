"""10_capstone_todo：命令行待办清单。

你的任务：把下面 6 个函数里的 raise NotImplementedError 换成实现。
`build_parser()` 和 `main()` 已经写好，不用改；改完运行测试即可。

运行：uv run python lessons/10_capstone_todo/todo.py --help
验收：uv run pytest lessons/10_capstone_todo/

【缩进提示】
- 你只改上面 6 个函数：函数体统一缩进 4 个空格（和已有的 raise 同列）。
- 下面 build_parser() / main() 的缩进已经写好，不要动：
  * elif 与上面的 if 对齐；
  * if 下面的语句多缩进 4；
  * main() 的 done/remove 分支里：if 缩进 8，它下面的语句缩进 12，else 与 if 对齐。
- if __name__ == "__main__": 顶格，下面缩进 4。
"""

import argparse

# json 在实现 load_todos / save_todos 时会用到，先保留
import json  # noqa: F401
import sys
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parents[2] / "data" / "todos.json"


def load_todos(path: Path = DEFAULT_DATA) -> list[dict]:
    """读取待办列表；文件不存在时返回空列表。"""
    raise NotImplementedError("请实现 load_todos")


def save_todos(path: Path, todos: list[dict]) -> None:
    """把待办列表写回 JSON 文件（ensure_ascii=False、indent=2、结尾换行、utf-8）。"""
    raise NotImplementedError("请实现 save_todos")


def add_todo(todos: list[dict], text: str) -> dict:
    """新增一条待办并返回它：{"text": text, "done": False}。"""
    raise NotImplementedError("请实现 add_todo")


def complete_todo(todos: list[dict], index: int) -> bool:
    """把第 index 条（从 1 开始）标记为已完成；索引无效返回 False。"""
    raise NotImplementedError("请实现 complete_todo")


def remove_todo(todos: list[dict], index: int) -> bool:
    """删除第 index 条（从 1 开始）；索引无效返回 False。"""
    raise NotImplementedError("请实现 remove_todo")


def format_todos(todos: list[dict]) -> str:
    """格式化成多行文本，每行 "序号. [ ] 文本" 或 "序号. [x] 文本"；空列表返回 "(暂无待办)"。"""
    raise NotImplementedError("请实现 format_todos")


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
    """解析命令行并执行；返回 0 表示成功，1 表示失败。"""
    args = build_parser().parse_args(argv)
    todos = load_todos(args.file)
    if args.command == "add":
        add_todo(todos, args.text)
        save_todos(args.file, todos)
        print(f"已添加：{args.text}")
    elif args.command == "list":
        print(format_todos(todos))
    elif args.command == "done":
        # 这个 if 在 elif 块里：if 缩进 8，它下面的语句缩进 12；else 与 if 对齐（也是 8）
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


# 顶格判断：只有直接运行本文件时才执行 main()
if __name__ == "__main__":
    sys.exit(main())
