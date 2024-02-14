from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.liabilities_utils import get_liabilities_store_pro

router = APIRouter(
    prefix="/liabilities",
    tags=["liabilities"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def liabilities(db: Session = Depends(get_db)):
    return get_liabilities_store_pro(db)
