from fastapi import Depends, FastAPI, HTTPException
from .internal import admin
from .routers import items, users, token
from .utils.token_utils import verify_current_token

app = FastAPI()

app.include_router(token.router)
app.include_router(users.router, dependencies=[Depends(verify_current_token)])
app.include_router(items.router, dependencies=[Depends(verify_current_token)])
app.include_router(
    admin.router,
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(verify_current_token)],
    responses={418: {"description": "I'm a teapot"}},
)
