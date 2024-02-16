from routers.utils.token_utils import verify_current_token
from routers import (
    token,
    transfer,
    inventory,
    human_resource,
    finance,
    profitloss,
    liabilities,
    land,
    legal_cases,
)
from fastapi import Depends, FastAPI
from dotenv import load_dotenv
from pathlib import Path


env_path = Path(".env")

load_dotenv(dotenv_path=env_path)

app = FastAPI(
    title="DECISION HUB DHAM",
    description="DHA Executive Dashboard API's",
    version="v1.0.0",
    terms_of_service="https://www.dhamultan.org",
    contact={
        "name": "Soft Engr. (Osama Buzdar)".title(),
        "email": "osama.buzdar@dhamultan.org",
    },
)

app.include_router(
    token.router,
)

app.include_router(
    transfer.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    inventory.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    human_resource.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    finance.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    profitloss.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    liabilities.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    land.router,
    # dependencies=[Depends(verify_current_token)],
)

app.include_router(
    legal_cases.router,
    # dependencies=[Depends(verify_current_token)],
)
