from fastapi import APIRouter, Depends
from sqlmodel import Session

from core.dependencies import get_current_user, get_session
from core.models import User
from core.schemas import UserRead, UserUpdate
from crud.user_crud import UserCRUD

user_router = APIRouter(prefix="/users", tags=["users"])


def get_user_crud(session: Session = Depends(get_session)) -> UserCRUD:
    return UserCRUD(session)


@user_router.get("/profile", response_model=UserRead)
def read_profile(current_user: User = Depends(get_current_user)):
    return current_user


@user_router.patch("/profile", response_model=UserRead)
def update_profile(
    update: UserUpdate,
    current_user: User = Depends(get_current_user),
    crud: UserCRUD = Depends(get_user_crud),
):
    return crud.update_user(current_user, update)


@user_router.delete("/profile")
def delete_profile(
    current_user: User = Depends(get_current_user),
    crud: UserCRUD = Depends(get_user_crud),
):
    crud.delete_user(current_user)
    return {"message": "User deleted"}
