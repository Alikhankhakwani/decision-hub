from fastapi import APIRouter, Path, Query
from pydantic import BaseModel
from typing import Optional


class User(BaseModel):
    name: str
    age: int
    address: str
    gender: bool | None


router = APIRouter(tags=["users"], prefix="/users")


@router.get("/")
async def read_users():
    return [{"username": "Rick"}, {"username": "Morty"}]


@router.get("/me")
async def read_user_me():
    return {"username": "fakecurrentuser"}


@router.get("/{username}")
async def read_user(username: str):
    return {"username": username}


@router.post("/create")
async def read_user(user: User):
    return {"user": user}
