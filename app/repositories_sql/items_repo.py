import json
from typing import List, Optional
from sqlmodel import Session, select
from ..models import Item


class ItemsRepository:
    def __init__(self, session: Session) -> None:
        self.session = session


    def create(self, *, name: str, price: float, tags: list[str], owner_id: int) -> Item:
        item = Item(name=name, price=price, tags=json.dumps(tags), owner_id=owner_id)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item


    def get(self, item_id: int) -> Optional[Item]:
        return self.session.get(Item, item_id)


    def list(self, limit: int = 10, offset: int = 0) -> List[Item]:
        stmt = select(Item).order_by(Item.id).offset(offset).limit(limit)
        return list(self.session.exec(stmt))