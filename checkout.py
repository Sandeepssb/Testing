import threading, uuid
from typing import Literal
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from common import publish, consume

app = FastAPI(title="Checkout Service")
orders = {}

class Order(BaseModel):
    inventory: Literal["yes", "no"] = "yes"
    payment: Literal["yes", "no"] = "yes"

def set_status(status):
    def handler(event):
        orders[event["order_id"]] = status
    return handler

@app.post("/checkout", status_code=202)
def checkout(order: Order):
    order_id = str(uuid.uuid4())
    orders[order_id] = "PENDING"
    publish("order.created", {"order_id": order_id,
                              "inventory": order.inventory,
                              "payment": order.payment})
    return {"order_id": order_id, "status": "PENDING"}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    return {"order_id": order_id, "status": orders.get(order_id, "NOT_FOUND")}

if __name__ == "__main__":
    threading.Thread(target=consume, daemon=True, args=("checkout", {
        "payment.success": set_status("CONFIRMED"),
        "payment.failed": set_status("CANCELLED_PAYMENT_FAILED"),
        "inventory.failed": set_status("CANCELLED_OUT_OF_STOCK"),
    })).start()
    uvicorn.run(app, host="0.0.0.0", port=5000)