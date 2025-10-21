from fastapi import APIRouter, HTTPException, status, Query, Path, Depends
from typing import List
from sqlmodel import Session
from ..schemas import ItemCreate, ItemRead, ErrorDetail
from ..db import get_session, init_db
from ..repositories_sql.items_repo import ItemsRepository
from ..services_sql.items_service import ItemsService
from .auth import get_current_user


router = APIRouter(prefix="/items", tags=["items"])
init_db()


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED,
responses={401: {"model": ErrorDetail}})
def create_item(payload: ItemCreate, user=Depends(get_current_user), session: Session = Depends(get_session)):
    svc = ItemsService(ItemsRepository(session))
    item = svc.create(name=payload.name, price=payload.price, tags=payload.tags, owner_id=user["id"])
    return {
        "id": item.id,
        "name": item.name,
        "price": item.price,
        "tags": ItemsService.tags_as_list(item),
        "created_at": item.created_at,
    }


@router.get("/{item_id}", response_model=ItemRead, responses={404: {"model": ErrorDetail}})
def get_item(item_id: int = Path(ge=1), session: Session = Depends(get_session)):
    svc = ItemsService(ItemsRepository(session))
    item = svc.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail={"code": "ITEM_NOT_FOUND", "message": f"Item {item_id} not found"})
    return {
        "id": item.id,
        "name": item.name,
        "price": item.price,
        "tags": ItemsService.tags_as_list(item),
        "created_at": item.created_at,
    }


@router.get("", response_model=List[ItemRead])
def list_items(limit: int = Query(10, ge=1, le=100), offset: int = Query(0, ge=0), session: Session = Depends(get_session)):
    svc = ItemsService(ItemsRepository(session))
    items = svc.list(limit=limit, offset=offset)
    return [
        {
            "id": it.id,
            "name": it.name,
            "price": it.price,
            "tags": ItemsService.tags_as_list(it),
            "created_at": it.created_at,
        }
        for it in items
    ]