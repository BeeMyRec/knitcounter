# === Stage 19: Избранное ===
# Project: KnitCounter
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class FavoriteStatus(Enum):
    NOT_FAVORITE = "not_favorite"
    FAVORITE = "favorite"


@dataclass
class Favorite:
    project_id: str
    status: FavoriteStatus = FavoriteStatus.NOT_FAVORITE


@dataclass
class FavoriteBook:
    projects: Dict[str, Favorite] = field(default_factory=dict)

    def add_favorite(self, project_id: str) -> None:
        if project_id in self.projects:
            self.projects[project_id].status = FavoriteStatus.FAVORITE
        else:
            self.projects[project_id] = Favorite(project_id=project_id)

    def remove_favorite(self, project_id: str) -> bool:
        favorite = self.projects.get(project_id)
        if favorite is None:
            return False
        del self.projects[project_id]
        return True

    def is_favorite(self, project_id: str) -> bool:
        favorite = self.projects.get(project_id)
        return favorite is not None and favorite.status == FavoriteStatus.FAVORITE

    def get_favorite_list(self) -> List[str]:
        return [
            project_id
            for project_id, favorite in self.projects.items()
            if favorite.status == FavoriteStatus.FAVORITE
        ]

    def set_favorite(self, project_id: str, is_favorite: bool) -> None:
        if is_favorite:
            self.add_favorite(project_id)
        else:
            self.remove_favorite(project_id)
