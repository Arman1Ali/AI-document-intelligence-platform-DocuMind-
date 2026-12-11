from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime



class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field( min_length=5, max_length=64, )

class UserResponse(BaseModel):
    model_config = ConfigDict( from_attributes=True )

    id: int
    email: EmailStr
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"