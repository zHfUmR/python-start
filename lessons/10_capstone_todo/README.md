# 10_capstone_todo — 综合项目：命令行待办清单

## 目标

把 01–09 学过的东西串起来：函数、列表/字典、JSON 读写、异常、argparse、测试。
改完 `todo.py` 中的 6 个函数即可，`build_parser()` 和 `main()` 已经写好。

## 需求

- 数据存成 JSON 列表：`[{"text": "买牛奶", "done": false}, ...]`
- `add <text>`：追加一条未完成待办
- `list`：按 `1. [ ] 文本` / `1. [x] 文本` 打印，空列表打印 `(暂无待办)`
- `done <n>`：把第 n 条标记完成，序号无效返回退出码 1
- `remove <n>`：删除第 n 条
- `load_todos` 遇到文件不存在要返回空列表，不能崩

## 运行

```bash
uv run pytest lessons/10_capstone_todo/                     # 验收（先全红，做完全绿）
uv run python lessons/10_capstone_todo/todo.py --help       # 看命令行帮助
uv run python lessons/10_capstone_todo/todo.py add "买牛奶"
uv run python lessons/10_capstone_todo/todo.py list
uv run python lessons/10_capstone_todo/todo.py done 1
uv run python lessons/10_capstone_todo/todo.py remove 2
```

> 直接运行会读写 `data/todos.json`。想随便折腾，先加 `--file /tmp/todos.json`。

## 分步建议

1. 先实现 `load_todos` / `save_todos`，跑对应测试
2. 再实现 `add_todo` / `complete_todo` / `remove_todo`（注意索引从 1 开始）
3. 最后实现 `format_todos`
4. 最后跑 CLI 测试，全绿后对照 `todo_solution.py`

## 自测

- 为什么 `complete_todo(todos, 0)` 应该返回 False？
- 如果 JSON 文件损坏了（不是合法 JSON），现在的代码会怎样？你会怎么改？
- 要给每条待办加个创建日期，数据结构和函数要怎么改？
