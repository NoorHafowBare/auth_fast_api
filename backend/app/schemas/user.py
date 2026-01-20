from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

# Signup request
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(..., max_length=72)
    profile_picture: Optional[str] = None

# Response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str
    last_login: Optional[datetime] = None
    profile_picture: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # <-- updated for Pydantic v2


# Login request
class UserLogin(BaseModel):
    identifier: str
    password: str = Field(..., max_length=72)
