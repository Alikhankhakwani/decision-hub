from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.finance_utils import get_finance_store_pro

router = APIRouter(
    prefix="/finance",
    tags=["finance"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def finance(db: Session = Depends(get_db)):
    return get_finance_store_pro(db)
