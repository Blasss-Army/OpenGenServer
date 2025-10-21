from ..repositories_sql.users_repo import UsersRepository
from ..core.security import get_password_hash, verify_password
from ..models import User
from typing import Optional


class UsersService:
    def __init__(self, repo: UsersRepository) -> None:
        self.repo = repo


    def register(self, email: str, password: str) -> User:
        existing = self.repo.get_by_email(email)
        if existing:
            raise ValueError("EMAIL_TAKEN")
        return self.repo.create(email=email, hashed_password=get_password_hash(password))


    def authenticate(self, email: str, password: str) -> Optional[User]:
        user = self.repo.get_by_email(email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user