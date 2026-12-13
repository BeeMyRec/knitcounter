# === Stage 18: Массовое обновление ===
# Project: KnitCounter
from __future__ import annotations


class KnitProject:
    """Модель вязального проекта."""

    __slots__ = ("name", "item", "yarn", "rows")

    def __init__(self, name: str, item: str, yarn: str, rows: int) -> None:
        self.name = name
        self.item = item
        self.yarn = yarn
        self.rows = rows

    def increment_rows(self, count: int) -> None:
        self.rows += count


def select_by_condition(projects: list[KnitProject], predicate) -> list[KnitProject]:
    """Отбор проектов по предикату."""
    return [project for project in projects if predicate(project)]


def preview_changes(
    projects: list[KnitProject],
    predicate,
    updater,
) -> tuple[list[KnitProject], list[tuple[KnitProject, int]]]:
    """Предварительный просмотр изменений.

    Возвращает список выбранных проектов и список изменений в формате
    (проект, дельта рядов) до применения.
    """
    selected = select_by_condition(projects, predicate)
    changes = [
        (project, project.rows - int(updater(project))) for project in selected
    ]
    return selected, changes


def apply_changes(
    projects: list[KnitProject],
    predicate,
    updater,
) -> list[KnitProject]:
    """Применение массового обновления к выбранным проектам."""
    selected, _ = preview_changes(projects, predicate, updater)
    for project in selected:
        updater(project)
    return projects


def build_preview_table(
    projects: list[KnitProject],
    predicate,
    updater,
) -> str:
    """Формирование текстовой таблицы предпросмотра изменений."""
    selected, changes = preview_changes(projects, predicate, updater)
    header = f"{'Название':<20} {'Старые ряды':>10} {'Новые ряды':>10} {'Дельта':>10}"
    lines = [header, "-" * len(header)]
    for project, delta in changes:
        new_rows = project.rows + delta
        lines.append(
            f"{project.name:<20} {project.rows:>10} {new_rows:>10} {delta:>10}"
        )
    return "\n".join(lines)


def main() -> None:
    data = [
        KnitProject("Шарф", "Шарф", "Кройца", 40),
        KnitProject("Свитер", "Свитер", "Alpaca", 120),
        KnitProject("Митенки", "Митенки", "Кройца", 30),
        KnitProject("Плед", "Плед", "Alpaca", 200),
    ]

    def is_short(project: KnitProject) -> bool:
        return project.rows < 60

    def add_rows(project: KnitProject) -> int:
        project.increment_rows(10)
        return project.rows

    print(build_preview_table(data, is_short, add_rows))
    print()
    apply_changes(data, is_short, add_rows)
    for project in data:
        print(f"{project.name}: {project.rows} рядов")


if __name__ == "__main__":
    main()
