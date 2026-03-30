from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "logandreg"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column("fullname", String(255), index=True)
    email = Column(String(255), unique=True, index=True)
    password_hash = Column("password", String(255))
    profile_photo = Column(Text, nullable=True)

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("logandreg.id"), unique=True)
    fullname = Column(String(255))
    email = Column(String(255))
    phone_number = Column(String(20), nullable=True)
    date_of_birth = Column(String(50), nullable=True)

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("logandreg.id"))
    user_name = Column(String(255))
    title = Column(String(255))
    content = Column(Text)
    category = Column(String(255))
    likes_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("logandreg.id"), nullable=True)
    user_name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    category = Column(String(100), default="Feedback")
    message = Column(Text, nullable=False)
    rating = Column(Integer, default=5)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
