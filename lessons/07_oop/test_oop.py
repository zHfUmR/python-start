from oop_exercises import BankAccount, Rectangle, ShoppingCart, StudentScore


def test_bank_account() -> None:
    account = BankAccount("小明")
    assert account.owner == "小明"
    assert account.balance == 0
    assert account.deposit(100) == 100
    assert account.withdraw(30) is True
    assert account.balance == 70
    assert account.withdraw(1000) is False
    assert account.balance == 70


def test_student_score() -> None:
    assert StudentScore("小明", 90).passed is True
    assert StudentScore("小明", 60).passed is True
    assert StudentScore("小明", 59).passed is False


def test_rectangle() -> None:
    rect = Rectangle(3, 4)
    assert rect.area == 12
    assert rect.perimeter == 14
    assert Rectangle(2, 2) == Rectangle(2, 2)  # dataclass 自动生成的 __eq__


def test_shopping_cart() -> None:
    cart = ShoppingCart()
    cart.add("苹果", 3.5, 2)
    cart.add("牛奶", 6.0)
    cart.add("苹果", 3.5)
    assert cart.total == 16.5
    assert len(cart.items) == 2
    assert cart.items[0] == ("苹果", 3.5, 3)
