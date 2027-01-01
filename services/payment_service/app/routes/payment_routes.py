from fastapi import APIRouter
from app.services.payment_service import list_payments
router = APIRouter()
@router.get("/payments")
def get_payments(): return {"payments": list_payments()}
