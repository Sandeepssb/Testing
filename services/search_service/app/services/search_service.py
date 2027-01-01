from app.db.config import get_conn
def search_products(q: str | None = None) -> list[dict]:
    with get_conn() as conn:
        rows = conn.execute("SELECT id, name, price FROM products WHERE name LIKE ?", (f"%{q}%",)).fetchall() if q else conn.execute("SELECT id, name, price FROM products").fetchall()
        return [dict(r) for r in rows]
