"""02_types_strings 参考答案。"""


def count_vowels(text: str) -> int:
    return sum(1 for char in text.lower() if char in "aeiou")


def format_price(amount: float) -> str:
    return f"¥{amount:.2f}"


def parse_student(line: str) -> dict:
    name, score = line.split(",")
    return {"name": name.strip(), "score": int(score.strip())}


def reverse_words(text: str) -> str:
    return " ".join(reversed(text.split()))


def normalize_phone(phone: str) -> str:
    return phone.replace(" ", "").replace("-", "").strip()
