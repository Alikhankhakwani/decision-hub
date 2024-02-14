from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.land_utils import get_land_store_pro

router = APIRouter(
    prefix="/land",
    tags=["land"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def land(db: Session = Depends(get_db)):
    return get_land_store_pro(db)
