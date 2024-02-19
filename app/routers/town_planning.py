from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.db_store_procedure import get_store_pro
from repositories.login import get_api_token
from repositories.upload_data import upload_data

router = APIRouter(
    prefix="/town_planning",
    tags=["town planning (procedure missing)"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def town_planning(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_TOWN_PLANNING")
        if status == "success":
            token = get_api_token()
            if token != "failure":
                upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="town_planning")
                if upload_code == "success":
                    return {"message": upload_body}
                else:
                    raise HTTPException(detail=upload_body, status_code=400)
            else:
                raise HTTPException(detail="Failed to get API token", status_code=400)
        else:
            raise HTTPException(detail=payload, status_code=400)
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
