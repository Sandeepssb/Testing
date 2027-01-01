from fastapi import APIRouter, Header, HTTPException
from app.models.schemas import CartItemReq
from app.services.cart_service import add_item, get_items, clear_cart
router = APIRouter()
def _uid(x_user_id: str | None) -> str:
    if not x_user_id: raise HTTPException(status_code=401, detail="Missing X-User-Id header")
    return x_user_id
@router.post("/items")
def add_to_cart(req: CartItemReq, x_user_id: str | None = Header(default=None)): return add_item(_uid(x_user_id), req.product_id, req.qty)
@router.get("/items")
def list_cart(x_user_id: str | None = Header(default=None)):
    uid = _uid(x_user_id)
    return {"user_id": uid, "items": get_items(uid)}
@router.delete("/items")
def empty_cart(x_user_id: str | None = Header(default=None)): return clear_cart(_uid(x_user_id))
