# 学习进度

用法：开始某课把状态改成 `学习中`，验收通过后改成 `[x]` 并写上日期。
预计总时长约 24 小时，每天 1 小时 ≈ 4 周。

## 阶段一：语法地基（01–03）

| 状态 | 模块 | 内容 | 预计 | 完成日期 |
|---|---|---|---|---|
| [ ] | 01_hello | 运行方式、print、变量、类型、`__name__` | 2h | |
| [ ] | 02_types_strings | 数字运算、字符串方法、f-string、类型转换 | 2h | |
| [ ] | 03_control_flow | if/elif、for、while、break/continue、match | 2h | |

## 阶段二：函数与数据（04–06）

| 状态 | 模块 | 内容 | 预计 | 完成日期 |
|---|---|---|---|---|
| [ ] | 04_functions | 参数、默认值、`*args/**kwargs`、lambda、递归、作用域 | 3h | |
| [ ] | 05_collections | list/tuple/dict/set、切片、推导式、嵌套结构 | 3h | |
| [ ] | 06_files_json | `open`/`with`、pathlib、json、csv | 3h | |

## 阶段三：组织代码（07–08）

| 状态 | 模块 | 内容 | 预计 | 完成日期 |
|---|---|---|---|---|
| [ ] | 07_oop | 类与实例、继承、`@dataclass`、`@property` | 3h | |
| [ ] | 08_errors_modules | try/except、raise、自定义异常、import、模块 | 2h | |

## 阶段四：工具与项目（09–10）

| 状态 | 模块 | 内容 | 预计 | 完成日期 |
|---|---|---|---|---|
| [ ] | 09_stdlib_tools | datetime、random、Counter、defaultdict、itertools、argparse | 3h | |
| [ ] | 10_capstone_todo | 综合项目：命令行待办清单（读写 JSON） | 4h | |

## 最终自测清单

看自己是否“熟悉了 Python 基础”，逐条打勾：

- [ ] 不用查资料能写出：求 1~100 的偶数和、列表去重、词频统计
- [ ] 能说清 `=` 与 `==`、`is` 与 `==`、可变与不可变对象的区别
- [ ] 能自己写函数，知道什么时候该加默认参数、什么时候该返回多个值
- [ ] 能读写文本 / JSON / CSV 文件，并处理文件不存在的情况
- [ ] 能用 `class` 建模一个小对象，知道 `__init__` / `__str__` 的作用
- [ ] 能看懂 `NameError`、`TypeError`、`ValueError`、`KeyError`、`IndexError`
- [ ] 能给自己的代码写 pytest 测试，并用 ruff 保持代码干净
- [ ] 能不看参考实现完成 10_capstone_todo
