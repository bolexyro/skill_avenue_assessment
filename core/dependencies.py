from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlmodel import Session

from core.config import settings
from core.db import engine
from crud.user_crud import UserCRUD

token_auth_scheme = HTTPBearer()
HTTPExtractTokenDep = Annotated[HTTPAuthorizationCredentials, Depends(
    token_auth_scheme)]


def get_session():
    with Session(engine) as session:
        yield session


def get_user_crud(session: Session = Depends(get_session)):
    return UserCRUD(session)


async def get_current_user(credentials: HTTPExtractTokenDep, user_crud: UserCRUD = Depends(get_user_crud)):
    token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials"
    )
    try:
        payload = jwt.decode(token, settings.secret_key,
                             algorithms=[settings.algorithm])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = user_crud.get_by_username(username)
    if user is None:
        raise credentials_exception
    return user
