# from pydantic import BaseModel
# from datetime import datetime

# from models.db_models.user import Role


# class UserBase(BaseModel):
#     email: str
#     role: Role


# class UserCreate(UserBase):
#     uuid: str


# class User(UserBase):
#     id: int
#     uuid: str
#     is_active: bool
#     created_at: datetime
#     updated_at: datetime

#     class Config:
#         orm_mode = True


# class UserUpdate(BaseModel):
#     email: str
#     updated_at: datetime
