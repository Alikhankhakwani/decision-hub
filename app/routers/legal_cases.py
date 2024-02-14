from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.legalcases_utils import get_legalcases_store_pro
from fastapi.responses import FileResponse

router = APIRouter(
    prefix="/legalcases",
    tags=["legalcases"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def legalcases(db: Session = Depends(get_db)):
    try:
        get_legalcases_store_pro(db)
        return FileResponse(
            "C:\\Users\\engro\\Downloads\\data.json.gz",
            media_type="application/gzip",
            filename="data.json.gz",
            status_code=200,
        )
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
