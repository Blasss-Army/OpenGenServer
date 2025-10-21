# python -m pytest -q
# python -m pytest -q test/test_items.py

from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

EMAIL = "you@example.com"
PASSWORD = "secret123"

# main.py -> def root()
def test_root_ok():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"app": "OpenGenServe", "step": 1, "status": "ok"}

# main.py -> def health()
def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}



def _login() -> str:
    # asegúrate de estar registrado (idempotente)
    client.post("/auth/register", json={"email": EMAIL, "password": PASSWORD})
    r = client.post("/auth/login", json={"email": EMAIL, "password": PASSWORD})
    assert r.status_code == 200
    return r.json()["access_token"]




# items.py -> def create_item()
def test_post_item_ok():
    token = _login()
    test_example = {"name": "Notebook", "price": 9.99, "tags": ["stationery"]}
    r = client.post("/items", 
                     headers={"Authorization": f"Bearer {token}"},
                     json= test_example)
    
    assert r.status_code == 201
    json_fom_example = r.json()
    # Ahora comparamos
    # Campos esperados en la respuesta
    assert json_fom_example["name"] == test_example["name"]
    assert json_fom_example["price"] == test_example["price"]
    assert json_fom_example["tags"] == test_example["tags"]
    assert isinstance(json_fom_example["id"], int)
    assert "created_at" in json_fom_example


# items.py -> list_items()
def test_list_items_has_at_least_one():
    r = client.get("/items")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) >= 1

# item.py -> get_item()
def test_get_item_found():
# Creamos un item y lo recuperamos por id
    token = _login()
    # Primero lo creamos
    payload = {"name": "Pen", "price": 1.5, "tags": ["stationery"]}
    r_create = client.post("/items", 
                           headers={"Authorization": f"Bearer {token}"},
                           json=payload)
    
    item_id = r_create.json()["id"]

    # Ahora comprobamos q se puede recuperar por id
    r = client.get(f"/items/{item_id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == item_id
    assert data["name"] == "Pen"
    assert data["price"] == 1.5
    assert data["tags"] == ["stationery"]


def test_get_item_not_found():
    r = client.get("/items/999999")
    assert r.status_code == 404
    body = r.json()
    # En Paso 5 tenemos errores como {"code": "...", "message": "..."}
    assert body["code"] == "ITEM_NOT_FOUND"
    assert "not found" in body["message"].lower()



def test_validation_price_must_be_non_negative():
    bad = {"name": "Bad", "price": -1, "tags": []}
    token = _login()
    r = client.post("/items",
        headers={"Authorization": f"Bearer {token}"},
        json=bad,
    )
    assert r.status_code == 422 # error de validación Pydantic

