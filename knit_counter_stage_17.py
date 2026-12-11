# === Stage 17: Поиск дубликатов ===
# Project: KnitCounter
from difflib import SequenceMatcher
from typing import Iterable, List, Tuple


def normalize(value: str) -> str:
    return (
        value.strip().lower()
        .replace(" ", "")
        .replace("-", "")
        .replace("ё", "е")
    )


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def is_duplicate(first: str, second: str, threshold: float = 0.8) -> bool:
    return similarity(first, second) >= threshold


def find_duplicates(
    projects: Iterable,
    threshold: float = 0.8,
) -> List[Tuple[int, int]]:
    result: List[Tuple[int, int]] = []
    normalized: List[Tuple[str, str, str, str]] = []
    indices: List[int] = []
    for index, item in enumerate(projects):
        normalized.append(
            (
                normalize(getattr(item, "name", "")),
                normalize(getattr(item, "garment", "")),
                normalize(getattr(item, "yarn", "")),
                normalize(str(getattr(item, "rows", ""))),
            )
        )
        indices.append(index)
    for first in range(len(normalized)):
        for second in range(first + 1, len(normalized)):
            combined = normalized[first] + normalized[second]
            if all(is_duplicate(a, b, threshold) for a, b in zip(combined, combined[1:])):
                result.append((indices[first], indices[second]))
    return result


if __name__ == "__main__":
    class Project:
        def __init__(self, name: str, garment: str, yarn: str, rows: int):
            self.name = name
            self.garment = garment
            self.yarn = yarn
            self.rows = rows

    sample = [
        Project("Шарф", "Шарф", "Ализе", 60),
        Project("Шарф", "Шарфик", "Ализе пехорка", 60),
        Project("Свитер", "Свитер", "Drops", 200),
        Project("Свитер", "Свитерок", "DROPS", 200),
    ]
    for first, second in find_duplicates(sample):
        print(first, second)
