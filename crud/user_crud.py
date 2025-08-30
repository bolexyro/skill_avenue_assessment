from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from core.models import User
from core.schemas import UserCreate, UserUpdate
from core.utils import get_password_hash


class UserCRUD:
    def __init__(self, session: Session):
        self.session = session

    def create_user(self, user: UserCreate) -> User:
        new_user = User(
            username=user.username,
            email=user.email,
            first_name=user.first_name,
            last_name=user.last_name,
            hashed_password=get_password_hash(user.password)
        )
        self.session.add(new_user)
        try:
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email or username already exists"
            )
        self.session.refresh(new_user)
        return new_user

    def get_by_username(self, username: str) -> User | None:
        return self.session.exec(select(User).where(User.username == username)).first()

    def update_user(self, db_user: User, update: UserUpdate) -> User:
        update_data = update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if key == "password":
                setattr(db_user, "hashed_password", get_password_hash(value))
            else:
                setattr(db_user, key, value)
        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)
        return db_user

    def delete_user(self, db_user: User) -> None:
        self.session.delete(db_user)
        self.session.commit()
