import json
from ..repositories_sql.items_repo import ItemsRepository
from ..models import Item
from typing import List


class ItemsService:
    def __init__(self, repo: ItemsRepository) -> None:
        self.repo = repo


    def create(self, *, name: str, price: float, tags: list[str], owner_id: int) -> Item:
        return self.repo.create(name=name, price=price, tags=tags, owner_id=owner_id)


    def get(self, item_id: int) -> Item | None:
        return self.repo.get(item_id)


    def list(self, limit: int, offset: int) -> List[Item]:
        return self.repo.list(limit=limit, offset=offset)


    @staticmethod
    def tags_as_list(item: Item):
        try:
            return json.loads(item.tags)
        except Exception:
            return []