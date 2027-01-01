from fastapi import FastAPI
from app.db.config import init_db
from app.routes.search_routes import router
init_db()
app = FastAPI(title="Search Service")
app.include_router(router)
