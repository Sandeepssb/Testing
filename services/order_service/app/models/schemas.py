from pydantic import BaseModel
class OrderReq(BaseModel):
    product_id: str
    qty: int = 1
