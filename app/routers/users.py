from fastapi import APIRouter
from typing import List
from routers.utils.user_util import (
    get_user,
    get_user_by_email,
    get_users,
    create_user,
    delete_user_by_id,
)
from typing import Annotated
from fastapi.encoders import jsonable_encoder

from models.schema_models.user import User, UserCreate

from internal.database_setup import get_db

from sqlalchemy.orm import Session

from fastapi import Depends, HTTPException, Path

router = APIRouter(tags=["users"], prefix="/users")


@router.get("/", response_model=List[User])
async def get_users_route(
    skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
):
    users = get_users(db=db, skip=skip, limit=limit)
    return users


@router.get("/{id}")
async def get_user_route(id: int, db: Session = Depends(get_db)):
    user = get_user(db=db, user_id=id)
    return user


@router.get("/email/{email}", response_model=User)
async def get_user_by_email_route(email: str, db: Session = Depends(get_db)):
    user = get_user_by_email(db=db, email=email)
    return user


@router.delete("/delete/{id}")
async def delete_user_by_id_route(id: int, db: Session = Depends(get_db)):
    deleted = delete_user_by_id(db=db, id=id)
    return deleted


@router.get("/profile/{id}")
async def get_profile_route(id: int, db: Session = Depends(get_db)):
    user = get_user(db=db, user_id=id)
    return user.profile


@router.post("/create")
async def post_user_route(user: UserCreate, db: Session = Depends(get_db)):
    users = create_user(db=db, user=user)
    return {"user": users}
