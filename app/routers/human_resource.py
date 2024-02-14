from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.human_utils import get_humanresource_store_pro

router = APIRouter(
    prefix="/humanresource",
    tags=["human resource"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def humanresource(db: Session = Depends(get_db)):
    return get_humanresource_store_pro(db)
