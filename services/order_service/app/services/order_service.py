import json, os, uuid
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from app.db.config import get_conn
KAFKA = os.getenv("KAFKA_BOOTSTRAP", "kafka:9092")
producer = None
def save_order(user_id: str, product_id: str, qty: int) -> str:
    oid = str(uuid.uuid4())
    with get_conn() as conn:
        conn.execute("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", (oid, user_id, product_id, qty, "PENDING"))
    return oid
def update_order_status(oid: str, status: str):
    with get_conn() as conn:
        conn.execute("UPDATE orders SET status = ? WHERE id = ?", (status, oid))
def fetch_order(oid: str) -> dict | None:
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM orders WHERE id = ?", (oid,)).fetchone()
        return dict(row) if row else None
async def publish_order_created(oid: str, user_id: str, product_id: str, qty: int):
    await producer.send_and_wait("order.created", json.dumps({"order_id": oid, "user_id": user_id, "product_id": product_id, "qty": qty}).encode())
async def consume_saga_events():
    consumer = AIOKafkaConsumer("inventory.reserved", "inventory.failed", "payment.completed", "payment.failed", bootstrap_servers=KAFKA, group_id="order-saga-group")
    await consumer.start()
    try:
        async for msg in consumer:
            data = json.loads(msg.value.decode())
            oid = data["order_id"]
            if msg.topic == "inventory.reserved":
                update_order_status(oid, "INVENTORY_RESERVED")
                await producer.send_and_wait("payment.requested", json.dumps(data).encode())
            elif msg.topic == "inventory.failed":
                update_order_status(oid, "CANCELLED_NO_STOCK")
            elif msg.topic == "payment.completed":
                update_order_status(oid, "CONFIRMED")
            elif msg.topic == "payment.failed":
                update_order_status(oid, "CANCELLED_PAYMENT_FAILED")
                await producer.send_and_wait("inventory.release", json.dumps(data).encode())
    finally:
        await consumer.stop()
