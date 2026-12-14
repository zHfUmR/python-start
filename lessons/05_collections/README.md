# 05_collections — 列表、字典、集合

## 本课目标

- 熟练增删改查 list / tuple / dict / set
- 会用切片（含负下标、步长）和列表拆包
- 会用 `dict.get`、`setdefault`、`items()`
- 会写列表 / 字典 / 集合推导式，能读懂嵌套的“列表套字典”

## 运行

```bash
uv run python lessons/05_collections/examples.py
uv run pytest lessons/05_collections/
```

## 练习（collections_exercises.py）

1. `unique_in_order(items)`：去重且保持顺序
2. `word_frequency(text)`：词频统计（要会 `dict.get`）
3. `invert_dict(mapping)`：键值互换
4. `flatten(matrix)`：二维列表拍平（推导式或循环都行）
5. `top_n(scores, n)`：按分数排序取前 n 名

## 自测题

1. `nums[1:4]` 包含下标 4 吗？为什么？`nums[::-1]` 呢？
2. 列表和 tuple 的区别是什么？什么场景用 tuple？
3. `d["k"]` 和 `d.get("k")` 的区别？
4. `[x for row in matrix for x in row]` 和两层 for 循环的对应关系？
5. 为什么 set 里的元素不能是 list？
