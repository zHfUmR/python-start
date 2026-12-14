# python-start

个人 Python 基础学习仓库：每个模块是一组**可运行的语法用例** + 练习 + 验收测试，
按 4 个阶段、10 个模块推进，直到能独立写出一个小工具。

## 环境

- Python **3.11**（由 `uv` 管理，`.venv` 里已经装好）
- 依赖：`pytest`（验收测试）、`ruff`（检查 + 自动格式化）
- 编辑器：VS Code，插件 Python / Pylance / Ruff
- 命令统一用 `uv run ...`，不需要手动激活虚拟环境

## 快速开始

```bash
cd ~/VSCodeProjects/python-start
uv sync                                   # 按 pyproject.toml 同步依赖到 .venv
uv run python lessons/01_hello/examples.py
uv run pytest                              # 跑全部验收测试（刚建好时 47 个失败是正常的：练习还没做）
```

> 当前还没有任何提交，第一次装好环境后记得 `git add -A && git commit -m "chore: 初始化学习项目"`。

## 目录结构

```
python-start/
├── README.md                 # 你在这里
├── PROGRESS.md               # 学习进度表（四阶段 + 自测清单）
├── pyproject.toml            # 依赖声明 + pytest / ruff 配置
├── .python-version           # 锁 Python 3.11
├── uv.lock                   # 依赖锁文件
├── .vscode/                  # 解释器、保存即格式化、pytest 集成
├── notes/                    # 每课一篇笔记（先用 00_模板.md）
├── data/                     # 课程读写用的样例数据
└── lessons/
    ├── 01_hello/             # 运行方式、print、变量、类型
    ├── 02_types_strings/     # 数字、字符串、格式化、类型转换
    ├── 03_control_flow/      # if / for / while / match
    ├── 04_functions/         # 函数、参数、作用域、lambda、递归
    ├── 05_collections/       # list / tuple / dict / set、切片、推导式
    ├── 06_files_json/        # 文件读写、pathlib、json、csv
    ├── 07_oop/               # 类、继承、dataclass、property
    ├── 08_errors_modules/    # 异常、自定义异常、import、模块
    ├── 09_stdlib_tools/      # datetime、random、Counter、itertools、argparse
    └── 10_capstone_todo/     # 综合项目：命令行待办清单
```

每个模块都长这样：

```
lessons/0X_xxx/
├── README.md               # 本课目标、运行命令、自测题
├── examples.py             # 语法用例，带注释，可直接运行
├── xxx_exercises.py        # 练习：把 NotImplementedError 换成你的实现
├── xxx_solutions.py        # 参考答案（卡住再看）
└── test_xxx.py             # pytest 验收测试
```

> 练习/答案/测试文件名带模块前缀，是因为 pytest 会按文件名当模块名导入，
> 不同目录里都叫 `exercises.py` 会互相冲突。

## 学习流程（每一课固定动作）

1. 读 `README.md`，明确这课要掌握什么
2. `uv run python lessons/0X_xxx/examples.py`，先看输出，再逐段读注释
3. **故意改坏几行**再运行，看清报错长什么样
4. 做 `xxx_exercises.py`，反复运行 `uv run pytest lessons/0X_xxx/` 直到全绿
5. 卡住超过 15 分钟再看 `xxx_solutions.py`
6. 在 `notes/` 写 10 行：学了什么 / 哪个报错卡住了 / 自己的一句话总结
7. `git add -A && git commit -m "0X: 完成 xxx"`

## 常用命令

```bash
uv run python lessons/03_control_flow/examples.py   # 运行某个用例
uv run pytest lessons/03_control_flow/              # 只跑某一课测试
uv run pytest -x -v                                 # 第一个失败就停，显示详情
uv run pytest lessons/04_functions/test_functions.py::test_average   # 只跑一个测试
uv run ruff check . --fix                           # 自动修 lint 问题
uv run ruff format .                                # 统一代码风格
uv run python -i                                   # 进交互式环境试语法（Ctrl+D 退出）
```

## 学习路线（详见 PROGRESS.md）

| 阶段 | 模块 | 你会得到的能力 |
|---|---|---|
| 一、语法地基 | 01 hello → 02 类型与字符串 → 03 流程控制 | 能写出跑得起来的小脚本，读得懂常见报错 |
| 二、函数与数据 | 04 函数 → 05 集合 → 06 文件与 JSON | 能把逻辑拆成函数，能读写文件并处理表格数据 |
| 三、组织代码 | 07 面向对象 → 08 异常与模块 | 能用类建模，代码有结构和错误处理 |
| 四、工具与项目 | 09 标准库工具 → 10 综合项目 | 能独立用标准库完成一个命令行小工具 |

## 环境排错

- **`uv sync` 下载超时**：临时换源
  `uv sync --default-index https://mirrors.aliyun.com/pypi/simple/`
  （想长期生效：`export UV_DEFAULT_INDEX=https://mirrors.aliyun.com/pypi/simple/` 写进 `~/.zshrc`）
- **终端里 `python` 是 3.9**：这是 macOS 自带的，别用；一律用 `uv run python ...`
  或 `source .venv/bin/activate` 后再用 `python`
- **编辑器解释器不对**：`Cmd+Shift+P` → `Python: Select Interpreter` → 选 `.venv/bin/python`
- **编辑器没波浪线提示**：装扩展 `code --install-extension charliermarsh.ruff`
- **测试说不认识 pytest**：先 `uv sync`

## 学习原则

- 用例不要复制粘贴，**手打一遍**才算学过
- 先跑通、再改、再看懂；不要一开始就背语法
- 报错先读**最后一行**，再读调用栈最下面属于你文件的那一行
- 每完成一课就提交一次，git 是你的后悔药
