# from models.schema_models.profile import ProfileCreate
# from fastapi.encoders import jsonable_encoder
# from models.db_models.profile import Profile
# from fastapi import HTTPException
# from models.db_models.user import User
# from sqlalchemy.orm import Session


# def create_profile(db: Session, profile: ProfileCreate):
#     user = db.query(User).filter(User.id == profile.user_id).first()
#     if user:
#         if not user.profile:
#             user_profile = Profile(
#                 first_name=profile.first_name,
#                 last_name=profile.last_name,
#                 bio=profile.bio,
#                 user_id=profile.user_id,
#             )
#             db.add(user_profile)
#             db.commit()
#             db.refresh(user_profile)
#             return user_profile
#         else:
#             raise HTTPException(status_code=404, detail="profile already exist")
#     else:
#         raise HTTPException(status_code=404, detail="user not exist")
