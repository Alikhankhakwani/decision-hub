# from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Enum, Text
# from internal.database_setup import Base
# from sqlalchemy.orm import relationship
# from helper.mixins import Timestamp


# class Profile(Timestamp, Base):
#     __tablename__ = "profiles"

#     id = Column(Integer, primary_key=True, index=True)
#     first_name = Column(String(50), nullable=False)
#     last_name = Column(String(50), nullable=True)
#     bio = Column(Text, nullable=True)
#     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

#     owner = relationship("User", back_populates="profile")
