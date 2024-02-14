from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.inventory_utils import get_inventory_store_pro
from helper.download_file import download_file
router = APIRouter(
    prefix="/inv_data",
    tags=["inventory"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def inventory(db: Session = Depends(get_db)):
    get_inventory_store_pro(db)
    return download_file()



@router.post("/get_file")
def file():
    return download_file()