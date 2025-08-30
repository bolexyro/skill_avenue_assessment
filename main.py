from fastapi import FastAPI

from routes.auth import auth_router
from routes.user import user_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(user_router)
