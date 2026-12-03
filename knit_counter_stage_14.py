# === Stage 14: Группировка ===
# Project: KnitCounter
from collections import Counter


def group_projects_by_item(projects):
    counts = Counter()
    for project in projects:
        counts[project["item"]] += 1
    return counts
