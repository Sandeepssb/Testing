import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from aiokafka import AIOKafkaProducer
from app.db.config import init_db
from app.services import order_service
from app.routes.order_routes import router
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    order_service.producer = AIOKafkaProducer(bootstrap_servers=order_service.KAFKA)
    await order_service.producer.start()
    task = asyncio.create_task(order_service.consume_saga_events())
    yield
    task.cancel()
    await order_service.producer.stop()
app = FastAPI(title="Order Service", lifespan=lifespan)
app.include_router(router)
