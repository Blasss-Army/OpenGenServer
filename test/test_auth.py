# python -m pytest -q --->> Ejecuta todos los tests
# python -m pytest -q test/test_auth.py

from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


EMAIL = "you@example.com"
PASSWORD = "secret123"


def test_register_ok():
    '''registra un usuario nuevo (espera 201), o 400 si ya existe.'''

    r = client.post("/auth/register", json={"email": EMAIL, "password": PASSWORD})
    assert r.status_code in (201, 400) # si ya estaba registrado, puede devolver 400



def _login() -> str:
    '''(helper interno): hace login y devuelve el access_token.'''

    r = client.post("/auth/login", json={"email": EMAIL, "password": PASSWORD})
    assert r.status_code == 200
    return r.json()["access_token"]




def test_me_requires_auth():
    '''llama a /auth/me sin token → espera 401.'''

    r = client.get("/auth/me")
    assert r.status_code == 401




def test_login_and_me_ok():
    '''hace login, usa el token en /auth/me → espera 200 y el email correcto.'''

    token = _login()
    r = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    body = r.json()
    assert body["email"] == EMAIL




def test_create_item_requires_token():
    '''intenta POST /items sin token → espera 401.'''

    r = client.post("/items", json={"name": "Notebook", "price": 9.99, "tags": ["stationery"]})
    assert r.status_code == 401




def test_create_item_with_token_ok():
    '''hace login, crea item con token → espera 201 y revisa el nombre.'''

    token = _login()
    r = client.post(
        "/items",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Pen", "price": 1.5, "tags": ["stationery"]},
    )
    assert r.status_code == 201
    body = r.json()
    assert body["name"] == "Pen"