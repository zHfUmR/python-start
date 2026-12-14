"""08_errors_modules 练习。

运行：uv run pytest lessons/08_errors_modules/

【缩进提示】
- try: 与 except ...: 必须左对齐在同一列，且都在函数体那一层（4 空格）。
- try 块里要监视的语句缩进 8；except 块里的处理语句也缩进 8。
- 处理完之后的语句要回到函数体层（4），不要留在 except 块里。
- 异常类的类体 / docstring 缩进 4。
- 示例（最左侧是第 0 列）：

def f():                  # 顶格
    try:                  # 4（函数体）
        risky()           # 8（try 块）
    except ValueError:    # 4，与 try 对齐
        return None       # 8（except 块）
    return 1              # 4（回到函数体）
"""


class InvalidScoreError(ValueError):
    """分数非法时抛出的自定义异常。"""


def safe_int(text: str, default: int = 0) -> int:
    """尝试转成整数；失败时返回 default（不抛异常）。"""
    # try 与 except 对齐在函数体这一层（4 空格）；各自的块内语句缩进 8
    raise NotImplementedError("请实现 safe_int")


def safe_divide(a: float, b: float) -> float | None:
    """a / b；除数为 0 时返回 None。"""
    raise NotImplementedError("请实现 safe_divide")


def validate_score(score: int) -> None:
    """0 <= score <= 100 时正常返回，否则 raise InvalidScoreError。"""
    # if 在函数体层（4 空格）；raise 缩进到 if 块里（8 空格）
    raise NotImplementedError("请实现 validate_score")


def parse_numbers(text: str) -> list[int]:
    """把 "1,2,x,3" 解析成 [1, 2, 3]，无法转换的项跳过。"""
    raise NotImplementedError("请实现 parse_numbers")
