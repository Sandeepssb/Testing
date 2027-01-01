from fastapi import FastAPI
from app.db.config import init_db
from app.routes.cart_routes import router
init_db()
app = FastAPI(title="Cart Service")
app.include_router(router)
