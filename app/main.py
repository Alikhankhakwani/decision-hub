from routers import (
    transfer,
    inventory,
    human_resource,
    finance,
    profitloss,
    liabilities,
    land,
    legal_cases,
)
from fastapi import FastAPI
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
    transfer.router,
)

app.include_router(
    inventory.router,
)

app.include_router(
    human_resource.router,
)

app.include_router(
    finance.router,
)

app.include_router(
    profitloss.router,
)

app.include_router(
    liabilities.router,
)

app.include_router(
    land.router,
)

app.include_router(
    legal_cases.router,
)
