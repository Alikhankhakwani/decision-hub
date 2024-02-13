# from models.schema_models.user import User, UserCreate, UserUpdate
# from fastapi import Depends, HTTPException, Path
# from internal.database_setup import get_db
# from fastapi import APIRouter
# from typing import List
# from sqlalchemy.orm import Session
# from routers.utils.user_util import (
#     get_user_by_email,
#     delete_user_by_id,
#     create_user,
#     update_user,
#     get_user_by_id,
#     get_users,
# )

# router = APIRouter(tags=["users"], prefix="/users")


# @router.get("/{id}")
# async def get_user_route(id: int, db: Session = Depends(get_db)):
#     user = get_user_by_id(db=db, user_id=id)
#     if user is None:
#         raise HTTPException(status_code=404, detail="user not found")
#     return user


# @router.get("/", response_model=List[User])
# async def get_users_route(s: int = 0, lim: int = 100, db: Session = Depends(get_db)):
#     users = get_users(db=db, skip=s, limit=lim)
#     if users is None:
#         raise HTTPException(status_code=404, detail="users not found")
#     return users


# @router.get("/email/{email}", response_model=User)
# async def get_user_by_email_route(email: str, db: Session = Depends(get_db)):
#     user = get_user_by_email(db=db, email=email)
#     if user is None:
#         raise HTTPException(status_code=404, detail="user not found")
#     return user


# @router.delete("/delete/{id}")
# async def delete_user_by_id_route(id: int, db: Session = Depends(get_db)):
#     deleted = delete_user_by_id(db=db, id=id)
#     if deleted is None:
#         raise HTTPException(status_code=404, detail="user not found")
#     return deleted


# @router.post("/create")
# async def post_user_route(user: UserCreate, db: Session = Depends(get_db)):
#     users = create_user(db=db, user=user)
#     return {"user": users}


# @router.put("/update/{user_id}")
# async def update_user_route(id: int, user: UserUpdate, db: Session = Depends(get_db)):
#     user = update_user(db, id, user)
#     if user is None:
#         raise HTTPException(status_code=404, detail="user not found")
#     return user
