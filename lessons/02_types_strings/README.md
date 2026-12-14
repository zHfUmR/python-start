# 02_types_strings — 类型与字符串

## 本课目标

- 会做数字运算，知道 `/`、`//`、`%`、`**` 的区别
- 会用 `type()` 看类型、会做 `int()` / `float()` / `str()` 转换
- 熟练使用字符串常用方法（strip / split / join / replace / lower）
- 会用 f-string 做小数、百分比、对齐、千分位格式化

## 运行

```bash
uv run python lessons/02_types_strings/examples.py
uv run pytest lessons/02_types_strings/
```

## 练习（types_strings_exercises.py）

1. `count_vowels(text)`：统计元音个数，不区分大小写
2. `format_price(amount)`：返回 `¥12.50` 这种格式
3. `parse_student(line)`：把 `"小明,90"` 解析成 dict（记得去空格）
4. `reverse_words(text)`：把句子里的单词倒序
5. `normalize_phone(phone)`：去掉空格和短横线

## 自测题

1. `7 / 2`、`7 // 2`、`7 % 2` 分别是什么？为什么？
2. `int("4.9")` 会怎样？`int(4.9)` 呢？
3. `"abc" * 2` 和 `"abc" + "abc"` 结果一样吗？
4. f-string 里 `:.2f`、`:,`、`:>6` 各自控制什么？
