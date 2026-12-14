# 09_stdlib_tools — 标准库常用工具

## 本课目标

- 会用 `datetime` 解析/格式化日期、算日期差
- 会用 `random`（记住 `random.Random(seed)` 的可复现写法）
- 会用 `Counter`、`defaultdict` 简化统计与分组
- 认识 `itertools`（chain / islice / combinations）
- 会写最基础的 `argparse` 命令行程序

## 运行

```bash
uv run python lessons/09_stdlib_tools/examples.py
uv run pytest lessons/09_stdlib_tools/
```

## 练习（stdlib_tools_exercises.py）

1. `days_between(start, end)`：两个日期字符串相差几天
2. `top_words(text, n)`：前 n 个高频词（用 Counter）
3. `group_by_first_letter(words)`：按首字母分组（用 defaultdict）
4. `roll_dice(times, seed)`：固定种子掷骰子

## 自测题

1. `date` 和 `datetime` 的区别？`strftime` 和 `strptime` 方向分别是什么？
2. 为什么测试随机代码时要固定 seed？
3. `Counter` 和普通 `dict` 相比多出了什么能力？
4. `defaultdict(list)` 在什么场景下比 `dict.get(k, [])` 省事？
5. `argparse` 里位置参数和 `--option` 参数怎么声明？
