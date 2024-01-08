from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Enum, Text
from internal.database_setup import Base
from sqlalchemy.orm import relationship
from helper.mixins import Timestamp
import enum


class Role(enum.Enum):
    super_admin = 1
    admin = 2
    moderator = 3
    editor = 4
    user = 5


class User(Timestamp, Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(String(150), unique=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    role = Column(Enum(Role))
    is_active = Column(Boolean, default=True)
    profile = relationship("Profile", back_populates="owner", uselist=False)


class Profile(Timestamp, Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=True)
    bio = Column(Text, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    owner = relationship("User", back_populates="profile")
