from pathlib import Path

from files_json_exercises import (
    average_from_csv,
    load_json,
    read_numbers,
    save_json,
    write_lines,
)


def test_write_lines(tmp_path: Path) -> None:
    path = tmp_path / "lines.txt"
    write_lines(path, ["第一行", "第二行"])
    assert path.read_text(encoding="utf-8") == "第一行\n第二行\n"
    write_lines(path, [])
    assert path.read_text(encoding="utf-8") == ""


def test_read_numbers(tmp_path: Path) -> None:
    path = tmp_path / "nums.txt"
    path.write_text("1\n\n 2 \n3\n", encoding="utf-8")
    assert read_numbers(path) == [1, 2, 3]
    empty = tmp_path / "empty.txt"
    empty.write_text("", encoding="utf-8")
    assert read_numbers(empty) == []


def test_json_roundtrip(tmp_path: Path) -> None:
    path = tmp_path / "data.json"
    data = {"name": "小明", "scores": [90, 85], "passed": True}
    save_json(path, data)
    assert load_json(path) == data
    assert "小明" in path.read_text(encoding="utf-8")  # ensure_ascii=False 才看得到中文


def test_average_from_csv(tmp_path: Path) -> None:
    path = tmp_path / "scores.csv"
    path.write_text("name,score\n小明,90\n小红,80\n", encoding="utf-8")
    assert average_from_csv(path, "score") == 85.0
    empty = tmp_path / "empty.csv"
    empty.write_text("name,score\n", encoding="utf-8")
    assert average_from_csv(empty, "score") == 0.0
