from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.inventory_utils import get_inventory_store_pro

router = APIRouter(
    prefix="/inv_data",
    tags=["inventory"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def inventory(db: Session = Depends(get_db)):
    return get_inventory_store_pro(db)
