from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.db_store_procedure import get_store_pro
from repositories.login import get_api_token
from repositories.module_population import module_population

router = APIRouter(
    prefix="/module_status",
    tags=["Module Status"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def module_status(endpoint,db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_StatusUpdate")
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)
        
        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = module_population(endpoint=endpoint,body_data=payload,token=token)
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}

