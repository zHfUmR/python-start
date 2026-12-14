"""07_oop 练习。

运行：uv run pytest lessons/07_oop/

【缩进提示】（本模块重点）
- 类体缩进 4：类属性、方法 def、@property 装饰器都对到这一层。
- 方法体再缩进 4（共 8）：self.xxx、return、raise 写在这一层。
- @property 写在 def 正上方、与 def 同列（4 空格），不能缩进进方法体。
- 类装饰器（如 @dataclass）写在 class 正上方、顶格。
- 示例（最左侧是第 0 列）：

class Foo:              # 顶格
    def bar(self):      # 4 空格（类体）
        return 1        # 8 空格（方法体）
"""

from dataclasses import dataclass


class BankAccount:
    """银行账户。"""

    def __init__(self, owner: str, balance: float = 0) -> None:
        """保存 self.owner 和 self.balance。"""
        # 方法体缩进 8（类体 4 + 方法体再 4）：self.owner / self.balance 都写在这一层
        raise NotImplementedError("请实现 BankAccount.__init__")

    def deposit(self, amount: float) -> float:
        """存入 amount，返回新余额。"""
        raise NotImplementedError("请实现 BankAccount.deposit")

    def withdraw(self, amount: float) -> bool:
        """取 amount：余额不足返回 False 且余额不变，否则扣款并返回 True。"""
        raise NotImplementedError("请实现 BankAccount.withdraw")


@dataclass
class StudentScore:
    """学生的名字和分数。"""

    name: str
    score: int

    @property
    def passed(self) -> bool:
        """分数 >= 60 返回 True。"""
        # @property 与 def passed 缩进 4；return 缩进 8（方法体）
        raise NotImplementedError("请实现 StudentScore.passed")


@dataclass
class Rectangle:
    width: float
    height: float

    @property
    def area(self) -> float:
        """面积。"""
        raise NotImplementedError("请实现 Rectangle.area")

    @property
    def perimeter(self) -> float:
        """周长。"""
        raise NotImplementedError("请实现 Rectangle.perimeter")


class ShoppingCart:
    """购物车：self.items 保存 [(name, price, quantity), ...]。"""

    def __init__(self) -> None:
        raise NotImplementedError("请实现 ShoppingCart.__init__")

    def add(self, name: str, price: float, quantity: int = 1) -> None:
        """加入商品；同名商品累加数量，而不是新增一条。"""
        raise NotImplementedError("请实现 ShoppingCart.add")

    @property
    def total(self) -> float:
        """返回所有商品 单价*数量 的和。"""
        raise NotImplementedError("请实现 ShoppingCart.total")
