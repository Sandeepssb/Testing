import threading, uuid
from flask import Flask, request, jsonify
from common import publish, consume

app = Flask(__name__)
orders = {}  # in memory; use a database in production

def set_status(status):
    def handler(event):
        orders[event["order_id"]] = status
    return handler

@app.post("/checkout")
def checkout():
    body = request.get_json(silent=True) or {}
    order_id = str(uuid.uuid4())
    orders[order_id] = "PENDING"
    publish("order.created", {"order_id": order_id,
                              "inventory": body.get("inventory", "yes"),
                              "payment": body.get("payment", "yes")})
    return jsonify(order_id=order_id, status="PENDING"), 202

@app.get("/orders/<order_id>")
def get_order(order_id):
    return jsonify(order_id=order_id, status=orders.get(order_id, "NOT_FOUND"))

if __name__ == "__main__":
    threading.Thread(target=consume, daemon=True, args=("checkout", {
        "payment.success": set_status("CONFIRMED"),
        "payment.failed": set_status("CANCELLED_PAYMENT_FAILED"),
        "inventory.failed": set_status("CANCELLED_OUT_OF_STOCK"),
    })).start()
    app.run(host="0.0.0.0", port=5000)
