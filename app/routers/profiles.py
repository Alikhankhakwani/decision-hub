# from models.schema_models.profile import ProfileCreate
# from fastapi import Depends, HTTPException, Path
# from internal.database_setup import get_db
# from fastapi import APIRouter
# from typing import List
# from sqlalchemy.orm import Session
# from routers.utils.profile_util import create_profile
# from routers.utils.user_util import get_user_by_id


# router = APIRouter(tags=["profile"], prefix="/profile")


# @router.post("/create")
# async def post_profile_route(profile: ProfileCreate, db: Session = Depends(get_db)):
#     profile = create_profile(db=db, profile=profile)
#     if profile is None:
#         raise HTTPException(status_code=404, detail="profile already exits")
#     return profile


# @router.get("/{id}")
# async def get_profile_route(id: int, db: Session = Depends(get_db)):
#     user = get_user_by_id(db=db, user_id=id)
#     return user.profile
