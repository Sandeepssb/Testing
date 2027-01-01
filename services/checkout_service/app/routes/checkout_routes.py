from fastapi import APIRouter, Header, HTTPException
from app.models.schemas import CheckoutReq
from app.services.checkout_service import process_checkout
router = APIRouter()
@router.post("/start")
async def start_checkout(req: CheckoutReq, x_user_id: str | None = Header(default=None)):
    if not x_user_id: raise HTTPException(status_code=401, detail="Missing X-User-Id header")
    return await process_checkout(x_user_id, req.product_id, req.qty)
