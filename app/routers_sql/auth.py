from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session
from ..schemas import UserCreate, UserPublic, Token, ErrorDetail
from ..core.security import create_access_token, decode_token
from ..db import get_session, init_db
from ..repositories_sql.users_repo import UsersRepository
from ..services_sql.users_service import UsersService


router = APIRouter(prefix="/auth", tags=["auth"])
init_db()


bearer_scheme = HTTPBearer(auto_error=False)




def get_current_user(creds: HTTPAuthorizationCredentials = Depends(bearer_scheme), session: Session = Depends(get_session)) -> dict:
    if not creds:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "NO_AUTH", "message": "Missing Authorization header"})
    email = decode_token(creds.credentials)
    if not email:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "BAD_TOKEN", "message": "Invalid or expired token"})
    user = UsersRepository(session).get_by_email(email)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "BAD_TOKEN", "message": "Invalid or expired token"})
    return {"id": user.id, "email": user.email}


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED,
responses={400: {"model": ErrorDetail}})
def register(payload: UserCreate, session: Session = Depends(get_session)):
    svc = UsersService(UsersRepository(session))
    try:
        user = svc.register(payload.email, payload.password)
    except ValueError:
        raise HTTPException(status_code=400, detail={"code": "EMAIL_TAKEN", "message": "Email already registered"})
    return {"id": user.id, "email": user.email}


@router.post("/login", response_model=Token)
def login(payload: UserCreate, session: Session = Depends(get_session)):
    svc = UsersService(UsersRepository(session))
    user = svc.authenticate(payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"code": "BAD_CREDENTIALS", "message": "Invalid credentials"})
    token = create_access_token(subject=user.email)
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me", response_model=UserPublic)
def me(current_user: dict = Depends(get_current_user)):
    return current_user