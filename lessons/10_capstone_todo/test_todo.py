from pathlib import Path

from todo import (
    add_todo,
    complete_todo,
    format_todos,
    load_todos,
    main,
    remove_todo,
    save_todos,
)


def test_load_missing_file(tmp_path: Path) -> None:
    assert load_todos(tmp_path / "nope.json") == []


def test_save_and_load(tmp_path: Path) -> None:
    path = tmp_path / "todos.json"
    todos = [{"text": "买牛奶", "done": False}]
    save_todos(path, todos)
    assert load_todos(path) == todos
    assert "买牛奶" in path.read_text(encoding="utf-8")  # ensure_ascii=False


def test_add() -> None:
    todos: list[dict] = []
    item = add_todo(todos, "写作业")
    assert item == {"text": "写作业", "done": False}
    assert todos == [item]


def test_complete() -> None:
    todos = [{"text": "a", "done": False}]
    assert complete_todo(todos, 1) is True
    assert todos[0]["done"] is True
    assert complete_todo(todos, 99) is False


def test_remove() -> None:
    todos = [{"text": "a", "done": False}, {"text": "b", "done": True}]
    assert remove_todo(todos, 1) is True
    assert todos == [{"text": "b", "done": True}]
    assert remove_todo(todos, 0) is False


def test_format() -> None:
    todos = [{"text": "买牛奶", "done": False}, {"text": "写作业", "done": True}]
    assert format_todos(todos) == "1. [ ] 买牛奶\n2. [x] 写作业"
    assert format_todos([]) == "(暂无待办)"


def test_cli_add_and_list(tmp_path: Path, capsys) -> None:
    path = tmp_path / "todos.json"
    assert main(["--file", str(path), "add", "买牛奶"]) == 0
    assert main(["--file", str(path), "list"]) == 0
    assert "买牛奶" in capsys.readouterr().out
    assert main(["--file", str(path), "done", "1"]) == 0
    assert main(["--file", str(path), "list"]) == 0
    assert "[x] 买牛奶" in capsys.readouterr().out
    assert main(["--file", str(path), "done", "99"]) == 1
