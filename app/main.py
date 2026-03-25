
from routers import (
    transfer,
    inventory,
    human_resource,
    finance,
    profitloss,
    liabilities,
    land,
    update_status,
    legal_cases,
    bank_accounts,
    town_planning,
    loans,
    plans,
    schemes,
    chief_eng,
    jv_proj,
    isp_dtl,
    bts_tower,
    utility_bills,
    telephone_dir,
    soc_property,
    soc_billing,
    allotment_details,
    allotments,
    module_status,
    update_data,
    contractors,
    bank_accounts,
    innovista,
    taxes,
    price_valuation,
    sys_app_status
)

import secrets
from fastapi import FastAPI
from dotenv import load_dotenv
from pathlib import Path
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

env_path = Path(".env")

load_dotenv(dotenv_path=env_path)

app = FastAPI(
    docs_url=None, 
    redoc_url=None, 
    openapi_url = None,
    title="DECISION HUB DHAM",
    description="DHA Executive Dashboard API's",
    version="v1.0.0",
    terms_of_service="https://www.dhamultan.org",
    contact={
        "name": "Soft Engr. (Osama Buzdar)".title(),
        "email": "osama.buzdar@dhamultan.org",
    },
)


security = HTTPBasic()

def get_current_username(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username = secrets.compare_digest(credentials.username, "admin")
    correct_password = secrets.compare_digest(credentials.password, "admin")
    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username


@app.get("/docs")
async def get_documentation(username: str = Depends(get_current_username)):
    return get_swagger_ui_html(openapi_url="/openapi.json", title="docs")


@app.get("/openapi.json")
async def openapi(username: str = Depends(get_current_username)):
    return get_openapi(title = "FastAPI", version="0.1.0", routes=app.routes)

app.include_router(
    update_status.router,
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
   sys_app_status.router,
)
app.include_router(
    allotments.router,
)
app.include_router(
    utility_bills.router,
)

app.include_router(
    telephone_dir.router,
)

app.include_router(
    profitloss.router,
)

app.include_router(
    soc_property.router,
)

app.include_router(
    soc_billing.router,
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

app.include_router(
    bank_accounts.router,
)
app.include_router(
    town_planning.router,
)

app.include_router(
    loans.router,
)

app.include_router(
    plans.router,
)

app.include_router(
    schemes.router,
)
app.include_router(
    chief_eng.router,
)

app.include_router(
    jv_proj.router,
)

app.include_router(
    isp_dtl.router,
)

app.include_router(
    bts_tower.router,
)

app.include_router(
    contractors.router,
)

app.include_router(
    allotment_details.router,
)

app.include_router(
    module_status.router,
)

app.include_router(
    update_data.router,
)

app.include_router(
    innovista.router,
)
app.include_router(
    taxes.router,
)

app.include_router(
    price_valuation.router,
)