"""07_oop：类、实例、继承、dataclass、property。

运行：uv run python lessons/07_oop/examples.py
"""

from dataclasses import dataclass


def section(title: str) -> None:
    print(f"\n--- {title} ---")


class Animal:
    kind = "动物"  # 类属性：所有实例共享

    def __init__(self, name: str) -> None:
        self.name = name  # 实例属性

    def speak(self) -> str:
        return "..."

    def __str__(self) -> str:
        return f"{self.kind}({self.name})"


class Dog(Animal):
    kind = "狗"

    def speak(self) -> str:  # 重写父类方法
        return "汪汪"

    def fetch(self) -> str:
        return f"{self.name} 叼回了球"


class Cat(Animal):
    kind = "猫"

    def speak(self) -> str:
        return "喵"


def demo_class_basic() -> None:
    section("类与实例")
    dog = Dog("旺财")
    print(dog.name, dog.kind)
    print(dog.speak(), "|", dog.fetch())
    dog.name = "大黄"  # 修改属性
    print(dog)


def demo_inheritance() -> None:
    section("继承与多态")
    animals = [Dog("旺财"), Cat("咪咪")]
    for animal in animals:
        print(animal.name, "->", animal.speak())  # 同名方法，不同行为
    print(isinstance(animals[1], Animal))


def demo_dataclass() -> None:
    section("dataclass：少写样板代码")

    @dataclass
    class Point:
        x: float
        y: float

    p = Point(1.0, 2.5)
    print(p, p.x)
    print(Point(1, 2) == Point(1, 2))  # 自动生成 __eq__


def demo_property() -> None:
    section("property：计算属性")

    class Rectangle:
        def __init__(self, width: float, height: float) -> None:
            self.width = width
            self.height = height

        @property
        def area(self) -> float:
            return self.width * self.height

    rect = Rectangle(3, 4)
    print(rect.area)
    # rect.area = 10   # property 只读，赋值会报 AttributeError


def main() -> None:
    demo_class_basic()
    demo_inheritance()
    demo_dataclass()
    demo_property()


if __name__ == "__main__":
    main()
