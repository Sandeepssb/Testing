from fastapi import APIRouter
from app.services.inventory_service import list_stock
router = APIRouter()
@router.get("/stock")
def get_stock(): return {"stock": list_stock()}
