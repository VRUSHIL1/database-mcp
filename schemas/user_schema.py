from pydantic import BaseModel
from typing import Optional

# -------------------- USER SCHEMAS --------------------
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    password: str

    class Config:
        from_attributes = True