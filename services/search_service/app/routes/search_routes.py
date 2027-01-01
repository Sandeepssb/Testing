from fastapi import APIRouter
from app.services.search_service import search_products
router = APIRouter()
@router.get("/products")
def list_products(q: str | None = None): return {"products": search_products(q)}
