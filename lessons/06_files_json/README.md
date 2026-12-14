# 06_files_json — 文件与 JSON

## 本课目标

- 会用 `with open(...)` 读写文本，记得 `encoding="utf-8"`
- 会用 `pathlib.Path` 拼路径、判断存在、读写文本
- 会用 `json.loads` / `json.dumps` 和文件读写
- 会用 `csv.DictReader` 读表格，并做简单计算

## 运行

```bash
uv run python lessons/06_files_json/examples.py
uv run pytest lessons/06_files_json/
```

## 练习（files_json_exercises.py）

1. `write_lines(path, lines)`：每行加换行写入
2. `read_numbers(path)`：读整数，跳过空行
3. `save_json(path, data)` + `load_json(path)`：保中文、缩进、结尾换行
4. `average_from_csv(path, column)`：求某列平均值，空表返回 0.0

## 自测题

1. 为什么用 `with open(...)` 而不是手动 `f.close()`？
2. 不加 `encoding="utf-8"` 在 macOS 上读中文文件会怎样？
3. `Path(__file__).resolve().parents[2]` 得到的是哪一层目录？
4. `json.dumps` 的 `ensure_ascii=False` 和 `indent=2` 各自改变什么？
5. `csv.DictReader` 的每一行是什么类型？怎么取某一列？
