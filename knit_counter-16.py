# === Stage 16: Быстрые фильтры ===
# Project: KnitCounter
from datetime import date, timedelta

DAY_IN_MINUTES = 1440


def project_due_in_minutes(project, reference=None):
    if reference is None:
        reference = date.today()
    if project["rows_per_day"] is None:
        return None
    if project["rows_done"] is None:
        return None
    remaining = project["rows"] - project["rows_done"]
    if remaining <= 0:
        return 0
    return int(remaining / project["rows_per_day"])


def filter_by_period(projects, period):
    if period == "today":
        reference = date.today()
        return [
            p
            for p in projects
            if project_due_in_minutes(p, reference) == 0
        ]
    if period == "this_week":
        reference = date.today()
        cutoff = reference - timedelta(days=DAY_IN_MINUTES)
        return [
            p
            for p in projects
            if project_due_in_minutes(p, reference) <= DAY_IN_MINUTES
            and project_due_in_minutes(p, reference) >= 0
        ]
    if period == "overdue":
        reference = date.today()
        return [
            p
            for p in projects
            if project_due_in_minutes(p, reference) < 0
        ]
    return []


def sort_by_due_date(projects):
    return sorted(
        projects,
        key=lambda p: project_due_in_minutes(p),
    )


def apply_filters(projects, periods=None, sort=True):
    if periods is None:
        periods = ["today", "this_week", "overdue"]
    result = []
    for period in periods:
        result.extend(filter_by_period(projects, period))
    if sort:
        result = sort_by_due_date(result)
    return result
