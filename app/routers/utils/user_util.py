# from models.schema_models.user import UserCreate, UserUpdate
# from fastapi.encoders import jsonable_encoder
# from models.db_models.user import User
# from sqlalchemy.orm import Session


# def get_user_by_id(db: Session, user_id: int):
#     user = db.query(User).filter(User.id == user_id).first()
#     return user


# def get_user_by_email(db: Session, email: str):
#     return db.query(User).filter(User.email == email).first()


# def get_users(db: Session, skip: int = 0, limit: int = 100):
#     return db.query(User).offset(skip).limit(limit).all()


# def create_user(db: Session, user: UserCreate):
#     db_user = User(email=user.email, role=user.role, uuid=user.uuid)
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)
#     return db_user


# def update_user(db: Session, user_id: int, user_update: UserUpdate):
#     db_user = db.query(User).filter(User.id == user_id).first()
#     if db_user is None:
#         return None
#     for field, value in user_update.model_dump(exclude_unset=True).items():
#         setattr(db_user, field, value)
#     db.commit()
#     db.refresh(db_user)
#     return db_user


# def delete_user_by_id(db: Session, id: int):
#     user = db.query(User).filter(User.id == id).first()
#     if user is None:
#         return None
#     profile = user.profile
#     if profile:
#         db.delete(profile)
#     db.delete(user)
#     db.commit()
#     return jsonable_encoder(user, exclude={"profile"})
