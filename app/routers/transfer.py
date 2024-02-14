from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.transfer_utils import get_tfrdetails_store_pro

router = APIRouter(
    prefix="/transfer_details",
    tags=["transfer"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def transfer_details(db: Session = Depends(get_db)):
    return get_tfrdetails_store_pro(db)
