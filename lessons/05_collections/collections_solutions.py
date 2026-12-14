"""05_collections 参考答案。"""


def unique_in_order(items: list[int]) -> list[int]:
    result: list[int] = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def word_frequency(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def invert_dict(mapping: dict[str, str]) -> dict[str, str]:
    return {value: key for key, value in mapping.items()}


def flatten(matrix: list[list[int]]) -> list[int]:
    return [item for row in matrix for item in row]


def top_n(scores: dict[str, int], n: int) -> list[str]:
    ranked = sorted(scores, key=lambda name: scores[name], reverse=True)
    return ranked[:n]
