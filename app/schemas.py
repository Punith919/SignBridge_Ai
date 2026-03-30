from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    full_name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: int

    class Config:
        orm_mode = True

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None

class UserFullResponse(UserBase):
    id: int
    # Add more fields here if needed (e.g. bio, location)

    class Config:
        orm_mode = True

# Post Schemas
class PostBase(BaseModel):
    title: str
    content: str
    category: str

class PostCreate(PostBase):
    user_id: int
    user_name: str

class PostResponse(PostBase):
    id: int
    user_id: int
    user_name: str
    likes_count: int
    created_at: datetime

    class Config:
        orm_mode = True
