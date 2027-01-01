import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.config import init_db
from app.services.inventory_service import consume_inventory
from app.routes.inventory_routes import router
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    task = asyncio.create_task(consume_inventory())
    yield
    task.cancel()
app = FastAPI(title="Inventory Service", lifespan=lifespan)
app.include_router(router)
