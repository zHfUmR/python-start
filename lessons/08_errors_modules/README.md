# 08_errors_modules — 异常与模块

## 本课目标

- 会用 `try / except / else / finally`，只捕获具体的异常类型
- 会用 `raise` 和自定义异常
- 能区分 ValueError / TypeError / KeyError / IndexError / ZeroDivisionError
- 会 `import` 标准库模块，理解 `if __name__ == "__main__"`

## 运行

```bash
uv run python lessons/08_errors_modules/examples.py
uv run pytest lessons/08_errors_modules/
```

## 练习（errors_modules_exercises.py）

1. `safe_int(text, default=0)`：转换失败返回默认值
2. `safe_divide(a, b)`：除数为 0 返回 `None`
3. `InvalidScoreError` + `validate_score(score)`：越界抛自定义异常
4. `parse_numbers(text)`：跳过非法项

## 自测题

1. `except Exception:` 为什么不该到处用？什么情况下才用？
2. `else` 和 `finally` 分别在什么时候执行？
3. 自定义异常为什么通常继承 `ValueError` 或 `Exception`？
4. `import math` 和 `from math import sqrt` 有什么区别？
5. 报错 `Traceback` 里，你最先看哪一行？
