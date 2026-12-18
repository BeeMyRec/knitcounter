# === Stage 20: Статусы записей ===
# Project: KnitCounter
PROJECT_STATUS = ("idea", "planned", "in_progress", "completed", "abandoned")

TRANSITIONS = {
    "idea": {"planned", "abandoned"},
    "planned": {"in_progress", "abandoned"},
    "in_progress": {"completed", "abandoned"},
    "completed": set(),
    "abandoned": set(),
}


def is_valid_transition(current, target):
    return target in TRANSITIONS.get(current, set())


def next_statuses(status):
    return sorted(TRANSITIONS.get(status, set()))


def is_terminal(status):
    return not TRANSITIONS.get(status, set())


def can_advance(status):
    return bool(TRANSITIONS.get(status, set()))
