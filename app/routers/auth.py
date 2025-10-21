from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict
from ..schemas import UserCreate, UserPublic, Token, ErrorDetail
from ..core.security import get_password_hash, verify_password, create_access_token, decode_token


router = APIRouter(prefix="/auth", tags=["auth"])

# "Base de datos" en memoria
_users: Dict[str, dict] = {} # key = email, value = {id, email, hashed_password}
_counter = 0


bearer_scheme = HTTPBearer(auto_error=False)


def _next_id() -> int:
    global _counter
    _counter += 1
    return _counter


def get_current_user(creds: HTTPAuthorizationCredentials = Depends(bearer_scheme)) -> dict:
    if not creds:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "NO_AUTH", "message": "Missing Authorization header"})
    email = decode_token(creds.credentials)
    if not email or email not in _users:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "BAD_TOKEN", "message": "Invalid or expired token"})
    return _users[email]


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED, responses={400: {"model": ErrorDetail}})
def register(payload: UserCreate):
    if payload.email in _users:
        raise HTTPException(status_code=400, detail={"code": "EMAIL_TAKEN", "message": "Email already registered"})
    user = {
            "id": _next_id(),
            "email": payload.email,
            "hashed_password": get_password_hash(payload.password),
    }
    _users[payload.email] = user
    return {"id": user["id"], "email": user["email"]}

@router.post("/login", response_model=Token, responses={401: {"model": ErrorDetail}})
def login(payload: UserCreate):
    user = _users.get(payload.email)
    if not user or not verify_password(payload.password, user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "BAD_CREDENTIALS", "message": "Invalid credentials"})
    token = create_access_token(subject=user["email"])
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me", response_model=UserPublic, responses={401: {"model": ErrorDetail}})
def me(current_user: dict = Depends(get_current_user)):
    return {"id": current_user["id"], "email": current_user["email"]}