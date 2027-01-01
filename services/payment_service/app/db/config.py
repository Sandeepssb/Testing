import sqlite3
DB_PATH = "/app/data/payments.db"
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    with get_conn() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS payments (order_id TEXT PRIMARY KEY, status TEXT NOT NULL)")
