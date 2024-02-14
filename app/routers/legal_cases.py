from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.legalcases_utils import get_legalcases_store_pro

router = APIRouter(
    prefix="/legalcases",
    tags=["legalcases"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def legalcases(db: Session = Depends(get_db)):
    return get_legalcases_store_pro(db)
