from fastapi import FastAPI
from app.db.config import init_db
from app.routes.auth_routes import router
init_db()
app = FastAPI(title="Auth Service")
app.include_router(router)
