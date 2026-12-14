# 07_oop — 面向对象

## 本课目标

- 会写类和实例属性、`__init__`、`__str__`
- 理解继承、方法重写和 `isinstance`
- 会用 `@dataclass` 少写样板代码
- 会用 `@property` 写只读计算属性

## 运行

```bash
uv run python lessons/07_oop/examples.py
uv run pytest lessons/07_oop/
```

## 练习（oop_exercises.py）

1. `BankAccount`：`deposit` 返回新余额，`withdraw` 余额不足返回 False
2. `StudentScore`（dataclass）：`passed` 属性
3. `Rectangle`（dataclass）：`area` / `perimeter` 属性
4. `ShoppingCart`：同名商品合并数量，`total` 算总价

## 自测题

1. `__init__` 是构造函数吗？它在什么时候被调用？
2. 类属性和实例属性怎么区分？修改 `dog.kind` 会影响其他 Dog 实例吗？
3. 为什么这里 `Rectangle(2, 2) == Rectangle(2, 2)` 是 True？（提示：dataclass 自动生成 __eq__）
4. `@property` 和普通方法，调用方式差在哪？
5. 什么时候该用 dict，什么时候该定义一个类？
