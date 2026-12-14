# 04_functions — 函数

## 本课目标

- 会定义/调用函数，写 docstring 和类型注解
- 会用默认参数、关键字参数、`*args`、`**kwargs`
- 知道函数返回多个值其实是返回 tuple
- 理解局部变量与 `global` / `nonlocal`，知道默认参数不能是可变对象
- 会用 lambda 做排序 key，会写简单递归

## 运行

```bash
uv run python lessons/04_functions/examples.py
uv run pytest lessons/04_functions/
```

## 练习（functions_exercises.py）

1. `average(*numbers)`：平均值，无参数返回 0.0
2. `apply_twice(func, value)`：把函数连续应用两次
3. `make_multiplier(factor)`：返回一个闭包函数
4. `word_lengths(words, min_length=1)`：过滤后返回 `{单词: 长度}`
5. `factorial(n)`：递归求阶乘

## 自测题

1. `sorted(students, key=lambda s: s[1])` 里 `key` 拿到的是什么？
2. 为什么 `def f(items=[]):` 会导致第二次调用的结果“脏了”？
3. `4!` 的递归写完，怎么改成循环版本？
4. 函数参数上的 `: int` 和 `-> int` 会影响运行结果吗？
