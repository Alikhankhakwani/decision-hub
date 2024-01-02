from fastapi import Depends, FastAPI
from .routers import items, users, token, admin
from dotenv import load_dotenv
from .utils.token_utils import verify_current_token
from pathlib import Path

env_path = Path("app/.env")

load_dotenv(dotenv_path=env_path)

app = FastAPI(
    title="FAST API PROJECT",
    description="A user based template to perform crud operations",
    version="v1.0.0",
    terms_of_service="https://fastapi.tiangolo.com/",
    contact={"name": "osama buzdar".title(), "email": "engr.osamabuzdar@gmail.com"},
)

app.include_router(
    token.router,
)

app.include_router(
    users.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    items.router,
    dependencies=[Depends(verify_current_token)],
)

app.include_router(
    admin.router,
    dependencies=[Depends(verify_current_token)],
)
