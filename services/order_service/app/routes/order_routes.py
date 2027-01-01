from fastapi import APIRouter, Header, HTTPException
from app.models.schemas import OrderReq
from app.services.order_service import save_order, publish_order_created, fetch_order
router = APIRouter()
@router.post("/orders")
async def create_order(req: OrderReq, x_user_id: str | None = Header(default=None)):
    if not x_user_id: raise HTTPException(status_code=401, detail="Missing X-User-Id header")
    oid = save_order(x_user_id, req.product_id, req.qty)
    await publish_order_created(oid, x_user_id, req.product_id, req.qty)
    return {"order_id": oid, "status": "PENDING"}
@router.get("/orders/{oid}")
def get_order(oid: str):
    order = fetch_order(oid)
    if not order: raise HTTPException(status_code=404, detail="Order not found")
    return order
