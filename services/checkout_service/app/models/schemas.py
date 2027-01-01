from pydantic import BaseModel
class CheckoutReq(BaseModel):
    product_id: str
    qty: int = 1
