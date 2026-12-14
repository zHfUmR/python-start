# 01_hello — 第一个程序

## 本课目标

- 知道怎么运行一个 Python 文件（`uv run python ...`）
- 会用 `print`、写注释、给变量命名
- 认识 str / int / float / bool / None 五种基础类型
- 理解 `if __name__ == "__main__":` 的作用

## 运行

```bash
uv run python lessons/01_hello/examples.py
uv run pytest lessons/01_hello/
```

## 练习（hello_exercises.py）

1. `greet(name)`：返回 `你好，{name}！`
2. `rectangle_area(width, height)`：返回面积
3. `seconds_to_hms(total_seconds)`：把 3661 转成 `1小时1分1秒`（提示：`divmod`）
4. `bmi(weight_kg, height_m)`：体重 / 身高²，保留 1 位小数（提示：`round`）

改完一个函数就跑一次测试，不用等全写完。

## 自测题（能口头答出来再往下走）

1. `print("a", "b")` 和 `print("a" + "b")` 输出有什么区别？
2. `name = "小明"` 这一行做了什么？`type(name)` 是什么？
3. 如果不用 `f"..."`，怎么把变量和字符串拼在一起？
4. 为什么运行文件时 `__name__` 是 `"__main__"`？
