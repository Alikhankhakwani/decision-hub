from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.db_store_procedure import get_store_pro
from repositories.login import get_api_token
from repositories.upload_data import upload_data

router = APIRouter(
    prefix="/bts_towers",
    tags=["bts towers (procedure missing)"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def bts_towers(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_BTS_TOWERS")
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="bts_towers")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}

