from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.profitloss_utils import get_profitloss_store_pro

router = APIRouter(
    prefix="/profitloss",
    tags=["profit loss"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def profitloss(db: Session = Depends(get_db)):
    return get_profitloss_store_pro(db)
