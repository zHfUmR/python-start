"""05_collections：list / tuple / dict / set、切片、推导式、嵌套结构。

运行：uv run python lessons/05_collections/examples.py
"""


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def demo_list() -> None:
    section("list 列表")
    nums = [3, 1, 4, 1, 5]
    print(nums, len(nums), nums[0], nums[-1])
    print(nums[1:4], nums[:2], nums[2:], nums[::-1])  # 切片：左闭右开
    nums.append(9)  # 末尾添加
    nums.insert(0, 0)  # 指定位置插入
    print(nums)
    nums.remove(1)  # 删除第一个 1（没有会报 ValueError）
    last = nums.pop()  # 弹出末尾
    print(nums, last)
    nums.sort()  # 原地排序
    print(sorted([3, 1, 2]))  # 返回新列表，原列表不变
    nums[0] = 100  # 修改
    print(nums, 100 in nums, nums.index(4))


def demo_tuple_unpack() -> None:
    section("tuple 与拆包")
    point = (10, 20)
    x, y = point
    print(x, y)
    nums = [1, 2, 3]
    first, *rest = nums
    print(first, rest)
    a, b = 1, 2
    a, b = b, a  # 交换
    print("交换后:", a, b)


def demo_dict() -> None:
    section("dict 字典")
    student = {"name": "小明", "score": 90}
    print(student["name"], student.get("age", "未填写"))  # get 不存在不报错
    student["age"] = 18
    student.update({"score": 95})
    print(student)
    print(student.keys(), student.values())
    for key, value in student.items():
        print(f"{key} -> {value}")
    student.setdefault("tags", []).append("python")
    print(student)


def demo_set() -> None:
    section("set 集合")
    a = {1, 2, 2, 3}
    print(a)  # 自动去重
    b = {3, 4}
    print(a & b, a | b, a - b)  # 交、并、差
    print(3 in a)
    ids = [1, 2, 2, 3]
    print(set(ids))


def demo_comprehension() -> None:
    section("推导式")
    squares = [n * n for n in range(5)]
    print(squares)
    evens = [n for n in range(10) if n % 2 == 0]
    print(evens)
    name_to_len = {name: len(name) for name in ["小明", "小红"]}
    print(name_to_len)
    unique = {n % 3 for n in range(10)}
    print(unique)


def demo_nested() -> None:
    section("嵌套结构")
    students = [
        {"name": "小明", "scores": [90, 85]},
        {"name": "小红", "scores": [95, 98]},
    ]
    for student in students:
        average = sum(student["scores"]) / len(student["scores"])
        print(student["name"], average)
    print([row[0] for row in [[1, 2], [3, 4]]])


def main() -> None:
    demo_list()
    demo_tuple_unpack()
    demo_dict()
    demo_set()
    demo_comprehension()
    demo_nested()


if __name__ == "__main__":
    main()
