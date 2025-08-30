from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status

from core.config import settings
from core.dependencies import get_user_crud
from core.schemas import UserCreate, UserLogin, UserRead
from core.utils import create_access_token, verify_password
from crud.user_crud import UserCRUD

auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.post("/signup", response_model=UserRead)
def signup(user: UserCreate, user_crud: UserCRUD = Depends(get_user_crud)):
    return user_crud.create_user(user)


@auth_router.post("/login")
def login(user: UserLogin, user_crud: UserCRUD = Depends(get_user_crud)):
    db_user = user_crud.get_by_username(user.username)
    if not user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )

    access_token_expires = timedelta(
        minutes=settings.access_token_expire_minutes
    )
    access_token = create_access_token(
        data={"sub": db_user.username}, expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "user": db_user.model_dump(exclude=["hashed_password", "id"]),
    }
