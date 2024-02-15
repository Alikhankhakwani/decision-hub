from fastapi import APIRouter, Depends, HTTPException
from internal.database_setup import get_db
from sqlalchemy.orm import Session
from routers.utils.liabilities_utils import get_liabilities_store_pro
from fastapi.responses import FileResponse
from helper.download_file import download_file_path
router = APIRouter(
    prefix="/liabilities",
    tags=["liabilities"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
async def liabilities(db: Session = Depends(get_db)):
    try:
        get_liabilities_store_pro(db)
        return FileResponse(
            download_file_path(),
            media_type="application/gzip",
            filename="data.json.gz",
            status_code=200,
        )
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
