import json, os
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from app.db.config import get_conn
KAFKA = os.getenv("KAFKA_BOOTSTRAP", "kafka:9092")
async def consume_payments():
    producer = AIOKafkaProducer(bootstrap_servers=KAFKA)
    consumer = AIOKafkaConsumer("payment.requested", bootstrap_servers=KAFKA, group_id="payment-group")
    await producer.start()
    await consumer.start()
    try:
        async for msg in consumer:
            data = json.loads(msg.value.decode())
            oid = data["order_id"]
            status, topic = ("FAILED", "payment.failed") if data.get("qty", 1) > 5 else ("COMPLETED", "payment.completed")
            with get_conn() as conn:
                conn.execute("INSERT OR REPLACE INTO payments VALUES (?, ?)", (oid, status))
            await producer.send_and_wait(topic, json.dumps(data).encode())
    finally:
        await consumer.stop()
        await producer.stop()
def list_payments() -> list[dict]:
    with get_conn() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM payments").fetchall()]
