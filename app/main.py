from routers import inventory
from helper.token_utils import verify_current_token
from routers import users, token, admin, profiles
# from internal.database_setup import engine
from fastapi import Depends, FastAPI
from models.db_models import user, profile
from dotenv import load_dotenv
from pathlib import Path


# user.Base.metadata.create_all(bind=engine)

env_path = Path(".env")

load_dotenv(dotenv_path=env_path)

app = FastAPI(
    title="DECISION HUB DHAM",
    description="DHA Executive Dashboard API's",
    version="v1.0.0",
    terms_of_service="https://www.dhamultan.org",
    contact={"name": "osama buzdar".title(), "email": "osama.buzdar@dhamultan.org"},
)

app.include_router(
    token.router,
)

app.include_router(
    inventory.router,
    dependencies=[Depends(verify_current_token)],
)

# app.include_router(
#     users.router,
#     # dependencies=[Depends(verify_current_token)],
# )

# app.include_router(
#     profiles.router,
#     # dependencies=[Depends(verify_current_token)],
# )


# app.include_router(
#     admin.router,
#     dependencies=[Depends(verify_current_token)],
# )
