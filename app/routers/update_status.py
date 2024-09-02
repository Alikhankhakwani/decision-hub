from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.status_gzip import set_gzip_update
from repositories.login import get_api_token
from repositories.update_status_data import update_status_data

router = APIRouter(
    prefix="/update_status",
    tags=["update"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def update_status(module: str, status:str, timeline: str, progress: float):
    try:
        status, payload = set_gzip_update(status=status,timeline=timeline,progress=progress)
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = update_status_data(token=token, payload=payload, module=module)
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
