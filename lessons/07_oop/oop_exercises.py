"""07_oop 练习。

运行：uv run pytest lessons/07_oop/
"""

from dataclasses import dataclass


class BankAccount:
    """银行账户。"""

    def __init__(self, owner: str, balance: float = 0) -> None:
        """保存 self.owner 和 self.balance。"""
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
