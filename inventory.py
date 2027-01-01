from common import publish, consume

reserved = set()

def reserve(event):
    if event["inventory"] == "yes":
        reserved.add(event["order_id"])
        publish("inventory.reserved", event)
    else:
        publish("inventory.failed", event)

def release(event):  # compensating transaction
    reserved.discard(event["order_id"])
    print(f"RELEASED stock for {event['order_id']}", flush=True)

if __name__ == "__main__":
    consume("inventory", {"order.created": reserve, "payment.failed": release})
