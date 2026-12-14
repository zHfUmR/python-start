"""07_oop 参考答案。"""

from dataclasses import dataclass


class BankAccount:
    def __init__(self, owner: str, balance: float = 0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> bool:
        if amount > self.balance:
            return False
        self.balance -= amount
        return True


@dataclass
class StudentScore:
    name: str
    score: int

    @property
    def passed(self) -> bool:
        return self.score >= 60


@dataclass
class Rectangle:
    width: float
    height: float

    @property
    def area(self) -> float:
        return self.width * self.height

    @property
    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class ShoppingCart:
    def __init__(self) -> None:
        self.items: list[tuple[str, float, int]] = []

    def add(self, name: str, price: float, quantity: int = 1) -> None:
        for index, (item_name, item_price, item_quantity) in enumerate(self.items):
            if item_name == name:
                self.items[index] = (name, item_price, item_quantity + quantity)
                return
        self.items.append((name, price, quantity))

    @property
    def total(self) -> float:
        return sum(price * quantity for _, price, quantity in self.items)
