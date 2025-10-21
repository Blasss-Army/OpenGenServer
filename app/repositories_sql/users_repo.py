from typing import Optional
from sqlmodel import Session, select
from ..models import User


class UsersRepository:
    def __init__(self, session: Session) -> None:
        self.session = session


    def get_by_email(self, email: str) -> Optional[User]:
        return self.session.exec(select(User).where(User.email == email)).first()


    def create(self, email: str, hashed_password: str) -> User:
        user = User(email=email, hashed_password=hashed_password)
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user