# === Stage 15: Постраничный вывод ===
# Project: KnitCounter
from typing import List, Dict, Any

DEFAULT_PAGE_SIZE = 20


class Pagination:
    def __init__(self, page: int = 1, page_size: int = DEFAULT_PAGE_SIZE):
        self.page = max(1, page)
        self.page_size = max(1, page_size)

    def to_dict(self) -> Dict[str, Any]:
        return {"page": self.page, "page_size": self.page_size}

    def __repr__(self) -> str:
        return f"Pagination(page={self.page}, page_size={self.page_size})"


def paginate(items: List[Any], page: int = 1, page_size: int = DEFAULT_PAGE_SIZE) -> List[Any]:
    page = max(1, page)
    page_size = max(1, page_size)
    total = len(items)
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]


def total_pages(total: int, page_size: int = DEFAULT_PAGE_SIZE) -> int:
    if page_size <= 0:
        page_size = DEFAULT_PAGE_SIZE
    if total <= 0:
        return 0
    return (total + page_size - 1) // page_size


def build_pagination_metadata(items: List[Any], page: int = 1, page_size: int = DEFAULT_PAGE_SIZE) -> Dict[str, Any]:
    total = len(items)
    total_pages = total_pages(total, page_size)
    current_page = min(max(1, page), total_pages)
    start = (current_page - 1) * page_size
    end = start + page_size
    has_prev = current_page > 1
    has_next = current_page < total_pages
    return {
        "page": current_page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "has_prev": has_prev,
        "has_next": has_next,
    }
