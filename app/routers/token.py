from fastapi import APIRouter, Depends, HTTPException

from routers.utils.token_utils import (
    create_access_token,
    verify_credentials,
    verify_current_token,
)

import os


router = APIRouter(
    prefix="/token",
    tags=["token"],
    responses={404: {"description": "Not found"}},
)


@router.post("/")
def get_token(username: str, password: str):
    if not verify_credentials(username, password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": username})
    # return {"api_token": token, "token_type": "bearer"}
    return {"api_token": token}


@router.get("/")
async def verify_token(current_user: str = Depends(verify_current_token)):
    return {"message": "Token verified", "current_user": current_user}
