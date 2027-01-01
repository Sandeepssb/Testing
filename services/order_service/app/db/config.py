import sqlite3
DB_PATH = "/app/data/orders.db"
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    with get_conn() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS orders (id TEXT PRIMARY KEY, user_id TEXT NOT NULL, product_id TEXT NOT NULL, qty INTEGER NOT NULL, status TEXT NOT NULL)")
