from pydantic import BaseModel
from typing import Optional

# -------------------- PRODUCT SCHEMAS --------------------
class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    stock: int

class Config:
    from_attributes = True
