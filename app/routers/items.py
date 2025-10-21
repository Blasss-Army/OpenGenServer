from fastapi import APIRouter, HTTPException, status, Query, Path, Depends
from typing import Dict, List
from datetime import datetime
from ..schemas import ItemCreate, ItemRead, ErrorDetail
from .auth import get_current_user

# 1) Creas el router de esta "planta"
router = APIRouter(prefix="/items", tags=["items"])


_db: Dict[int, dict] = {}   # aquí guardamos los items por id -->> Como aún no usamos DB real, guardamos cosas en variables globales
_counter = 0                # contador para generar ids

'''
Esto sirve para practicar. 
Si reinicias el servidor, se borra (porque está en RAM). 
Luego lo cambiaremos por una DB.
'''

def _next_id() -> int:
    global _counter
    _counter += 1
    return _counter

# 1) Crear un item
@router.post("",response_model= ItemRead, status_code=status.HTTP_201_CREATED, responses={401: {"model": ErrorDetail}})
def create_item(payload: ItemCreate, user = Depends(get_current_user)):   ## ---->>>> el user = Depends(get_current_user) ///// Si quieres exigir login para crear items, añade la dependencia get_current_user.
        item = payload.model_dump()  # convierte el modelo a dict validado
        item.update({"id": _next_id(), "created_at": datetime.utcnow()}) 
        _db[item['id']] = item

        return ItemRead(**item)


# 2) Obtener un item
@router.get('/{item_id}', response_model= ItemRead, 
            responses={404: {"model": ErrorDetail, "description": "Item not found"}}
)
def get_item(item_id: int = Path(ge=1)):  # -->>  item_id: int = Path(ge=1) → valida que item_id sea int ≥ 1.
    found = _db.get(item_id)
    if not found:
        # Lanzas un error HTTP 404 con un cuerpo bonito
        raise HTTPException(
            status_code=404,
            detail={"code": "ITEM_NOT_FOUND", "message": f"Item {item_id} not found"}
        )
    return found


# 3) Listar Items
@router.get("", response_model= List[ItemRead])           
def list_items(limit: int = Query(10, ge=1, le=100), offset: int = Query(0, ge=0)): # 10 valor por defecto / ge=1 → “greater or equal”: mínimo 1./ le=100 → “less or equal”: máximo 100.
    items = sorted(_db.values(), key=lambda x: x["id"])
    return items[offset : offset + limit]
