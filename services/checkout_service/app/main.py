from fastapi import FastAPI
from app.db.config import init_db
from app.routes.checkout_routes import router
init_db()
app = FastAPI(title="Checkout Service")
app.include_router(router)
