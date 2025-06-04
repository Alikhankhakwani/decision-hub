from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.db_store_procedure import get_store_pro
from repositories.login import get_api_token
from repositories.upload_data import upload_data

router = APIRouter(
    prefix="/contractors",
    tags=["contractors"],
    responses={404: {"description": "Not found"}},
)


@router.post("/add_contractors")
async def add_contractors(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_vendors")#TODO: update the store procedure
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="contractors")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}

@router.post("/add_project_details")
async def add_contractor_project_details(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_project_details")#TODO: update the store procedure
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="contractor_project_details")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
    
@router.post("/add_contract_update_misc")
async def add_contract_update_misc(db:Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db,"GHQ_WR_contract_mis") #TODO: update the ghq store procedure

        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="contractor_update_misc")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}