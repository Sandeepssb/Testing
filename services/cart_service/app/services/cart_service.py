from app.db.config import get_conn
def add_item(user_id: str, product_id: str, qty: int) -> dict:
    with get_conn() as conn:
        conn.execute("INSERT INTO cart_items (user_id, product_id, qty) VALUES (?, ?, ?) ON CONFLICT(user_id, product_id) DO UPDATE SET qty = qty + excluded.qty", (user_id, product_id, qty))
    return {"message": "Added to cart"}
def get_items(user_id: str) -> list[dict]:
    with get_conn() as conn:
        return [dict(r) for r in conn.execute("SELECT product_id, qty FROM cart_items WHERE user_id = ?", (user_id,)).fetchall()]
def clear_cart(user_id: str) -> dict:
    with get_conn() as conn:
        conn.execute("DELETE FROM cart_items WHERE user_id = ?", (user_id,))
    return {"message": "Cart cleared"}
