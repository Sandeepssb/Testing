from pydantic import BaseModel
class CartItemReq(BaseModel):
    product_id: str
    qty: int = 1
