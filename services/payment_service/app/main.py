import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.config import init_db
from app.services.payment_service import consume_payments
from app.routes.payment_routes import router
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    task = asyncio.create_task(consume_payments())
    yield
    task.cancel()
app = FastAPI(title="Payment Service", lifespan=lifespan)
app.include_router(router)
