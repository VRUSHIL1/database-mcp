from pydantic import BaseModel


# -------------------- ORDER SCHEMAS --------------------
class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int

class OrderResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int

class Config:
    from_attributes = True
