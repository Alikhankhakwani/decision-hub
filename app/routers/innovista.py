from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.db_store_procedure import get_store_pro
from repositories.login import get_api_token
from repositories.upload_data import upload_data

router = APIRouter(
    prefix="/innovista",
    tags=["innovista"],
    responses={404: {"description": "Not found"}},
)


@router.post("/add_innovista")
async def innovista(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_Innovista")
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="innovista_detail")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
    

@router.post("/add_freelancers")
async def add_freelancers(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_wr_innovistafreelancers")
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="innovista_freelancers")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}


@router.post("/add_innovista_courses")
async def add_innovista_courses(db: Session = Depends(get_db)):
    try:
        status, payload = get_store_pro(db, "GHQ_WR_Innovista_Courses")
        if status != "success":
            raise HTTPException(detail=payload, status_code=400)

        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = upload_data(token=token, payload=payload, endpoint="innovista_courses")
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}

