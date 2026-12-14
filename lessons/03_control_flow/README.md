# 03_control_flow — 流程控制

## 本课目标

- 会用 `if / elif / else` 和条件表达式
- 会用 `for`、`range`、`enumerate`、`zip`、`while`
- 理解 `break`、`continue` 和真值判断
- 认识 `match`（Python 3.10+）

## 运行

```bash
uv run python lessons/03_control_flow/examples.py
uv run pytest lessons/03_control_flow/
```

## 练习（control_flow_exercises.py）

1. `grade(score)`：按分数返回 优秀/良好/及格/不及格
2. `fizzbuzz(n)`：经典 FizzBuzz，返回列表
3. `sum_evens(numbers)`：偶数求和
4. `find_first(items, target)`：找第一次出现的下标，找不到返回 -1
5. `collatz_steps(n)`：Collatz 序列到 1 的步数（练 `while`）

## 自测题

1. `range(10)`、`range(2, 10)`、`range(2, 10, 2)` 各自产生什么？
2. `break` 和 `continue` 的区别？`for ... else` 里的 `else` 什么时候执行？
3. `enumerate` 的 `start` 参数有什么用？
4. 为什么 `if items:` 比 `if len(items) > 0:` 更地道？
