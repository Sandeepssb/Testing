import json, os
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from app.db.config import get_conn
KAFKA = os.getenv("KAFKA_BOOTSTRAP", "kafka:9092")
async def consume_inventory():
    producer = AIOKafkaProducer(bootstrap_servers=KAFKA)
    consumer = AIOKafkaConsumer("order.created", "inventory.release", bootstrap_servers=KAFKA, group_id="inventory-group")
    await producer.start()
    await consumer.start()
    try:
        async for msg in consumer:
            data = json.loads(msg.value.decode())
            pid, qty = data["product_id"], data["qty"]
            with get_conn() as conn:
                if msg.topic == "order.created":
                    row = conn.execute("SELECT qty FROM stock WHERE product_id = ?", (pid,)).fetchone()
                    if row and row["qty"] >= qty:
                        conn.execute("UPDATE stock SET qty = qty - ? WHERE product_id = ?", (qty, pid))
                        await producer.send_and_wait("inventory.reserved", json.dumps(data).encode())
                    else:
                        await producer.send_and_wait("inventory.failed", json.dumps(data).encode())
                elif msg.topic == "inventory.release":
                    conn.execute("UPDATE stock SET qty = qty + ? WHERE product_id = ?", (qty, pid))
    finally:
        await consumer.stop()
        await producer.stop()
def list_stock() -> list[dict]:
    with get_conn() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM stock").fetchall()]
