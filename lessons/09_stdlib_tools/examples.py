"""09_stdlib_tools：datetime、random、Counter、defaultdict、itertools、argparse。

运行：uv run python lessons/09_stdlib_tools/examples.py
"""

import argparse
import random
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from itertools import chain, combinations, islice


def section(title: str) -> None:
    print(f"\n--- {title} ---")


def demo_datetime() -> None:
    section("datetime")
    today = date(2024, 5, 1)
    print(today, "星期", today.weekday())  # 0=周一
    new_year = date(2025, 1, 1)
    print("还有:", (new_year - today).days, "天")
    print(today + timedelta(days=30))
    now = datetime(2024, 5, 1, 9, 30, 0)
    print(now.strftime("%Y-%m-%d %H:%M"))
    print(datetime.strptime("2024-05-01", "%Y-%m-%d").date())


def demo_random() -> None:
    section("random")
    rng = random.Random(42)  # 固定种子，结果可复现
    print(rng.randint(1, 6))
    print(rng.choice(["红", "黄", "蓝"]))
    cards = [1, 2, 3, 4]
    rng.shuffle(cards)
    print(cards)
    print(random.sample(range(1, 50), 5))


def demo_counter() -> None:
    section("collections.Counter")
    words = "the cat and the hat and the bat".split()
    counts = Counter(words)
    print(counts)
    print(counts.most_common(2))
    print(counts["cat"], counts["dog"])  # 不存在的键返回 0


def demo_defaultdict() -> None:
    section("collections.defaultdict")
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for name in ["apple", "avocado", "banana", "blueberry"]:
        groups[name[0]].append(name)
    print(dict(groups))


def demo_itertools() -> None:
    section("itertools 入门")
    print(list(chain([1, 2], [3, 4])))
    print(list(islice(range(10, 100), 3)))
    print(list(combinations(["a", "b", "c"], 2)))


def demo_argparse() -> None:
    section("argparse：命令行参数")
    parser = argparse.ArgumentParser(description="一个演示程序")
    parser.add_argument("name", help="你的名字")
    parser.add_argument("-n", "--times", type=int, default=1, help="重复次数")
    args = parser.parse_args(["小明", "--times", "2"])  # 真实脚本里直接 parse_args()
    for _ in range(args.times):
        print("你好，", args.name)


def main() -> None:
    demo_datetime()
    demo_random()
    demo_counter()
    demo_defaultdict()
    demo_itertools()
    demo_argparse()


if __name__ == "__main__":
    main()
