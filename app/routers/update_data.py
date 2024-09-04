from fastapi import APIRouter, HTTPException
from repositories.login import get_api_token
from repositories.update_any_data import update_any_data
from typing import List, Dict
router = APIRouter(
    prefix="/update",
    tags=["update_data"],
    responses={404: {"description": "Not found"}},
)



@router.post("/")
async def update_any(json: List[Dict],end_point:str):
    try:
        token = get_api_token()
        if token == "failure":
            raise HTTPException(detail="Failed to get API token", status_code=400)

        upload_code, upload_body = update_any_data(token=token, payload=json, endpoint=end_point)
        if upload_code != "success":
            raise HTTPException(detail=upload_body, status_code=400)

        return {"message": upload_body}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}