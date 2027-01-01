import os, uuid, httpx
from app.db.config import get_conn
ORDER_URL = os.getenv("ORDER_SERVICE_URL", "http://order_service:8000")
async def process_checkout(user_id: str, product_id: str, qty: int) -> dict:
    cid = str(uuid.uuid4())
    with get_conn() as conn:
        conn.execute("INSERT INTO checkouts VALUES (?, ?, ?)", (cid, user_id, "INITIATED"))
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{ORDER_URL}/orders", json={"product_id": product_id, "qty": qty}, headers={"X-User-Id": user_id})
        order_data = resp.json()
    with get_conn() as conn:
        conn.execute("UPDATE checkouts SET status = ? WHERE id = ?", ("ORDER_SUBMITTED", cid))
    return {"checkout_id": cid, "order": order_data}
