from common import publish, consume

def pay(event):
    result = "success" if event["payment"] == "yes" else "failed"
    publish(f"payment.{result}", event)

if __name__ == "__main__":
    consume("payment", {"inventory.reserved": pay})
