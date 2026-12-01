# === Stage 13: Теги ===
# Project: KnitCounter
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Iterable, Optional


@dataclass
class Tag:
    name: str

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("тег должен быть непустой строкой")
        self.name = self.name.strip()

    @property
    def key(self) -> str:
        return self.name.lower()


class TagError(ValueError):
    pass


class TagCollection:
    def __init__(self) -> None:
        self._tags: Dict[str, Tag] = {}

    def add(self, name: str) -> Tag:
        if not isinstance(name, str):
            raise TagError("тег должен быть строкой")
        tag = Tag(name)
        if tag.key in self._tags:
            return self._tags[tag.key]
        self._tags[tag.key] = tag
        return tag

    def remove(self, name: str) -> bool:
        tag = self._get(name)
        if tag is None:
            return False
        del self._tags[tag.key]
        return True

    def has(self, name: str) -> bool:
        return self._get(name) is not None

    def __contains__(self, name: object) -> bool:
        return self.has(name) if isinstance(name, str) else False

    def __iter__(self) -> Iterable[Tag]:
        return iter(self._tags.values())

    def __len__(self) -> int:
        return len(self._tags)

    def find(self, name: str) -> Optional[Tag]:
        return self._get(name)

    def _get(self, name: str) -> Optional[Tag]:
        if not isinstance(name, str):
            return None
        return self._tags.get(name.strip().lower())


@dataclass
class Project:
    title: str
    item: str
    yarn: str
    rows: int
    tags: TagCollection = field(default_factory=TagCollection)

    def add_tag(self, name: str) -> Tag:
        if not isinstance(name, str) or not name.strip():
            raise TagError("тег должен быть непустой строкой")
        return self.tags.add(name)

    def remove_tag(self, name: str) -> bool:
        return self.tags.remove(name)

    def tags_for(self, name: str) -> Optional[Tag]:
        return self.tags.find(name)

    def tag_names(self) -> List[str]:
        return [tag.name for tag in self.tags]

    def has_tag(self, name: str) -> bool:
        return self.tags.has(name)
