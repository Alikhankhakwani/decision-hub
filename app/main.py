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
    town_planning,
    loans,
    plans,
    chief_eng,
    jv_proj,
    isp_dtl,
    bts_tower,
    vendors,
    utility_bills,
    telephone_dir,
    soc_property,
    soc_billing,
    allotment_details,
    module_status,
    update_data,
    innovista,
    innovista_courses,
    cnic_validator,
    taxes,
    price_valuation,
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
    cnic_validator.router,
)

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
    town_planning.router,
)

app.include_router(
    loans.router,
)

app.include_router(
    plans.router,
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
    vendors.router,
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
    innovista_courses.router,
)

app.include_router(
    taxes.router,
)

app.include_router(
    price_valuation.router,
)