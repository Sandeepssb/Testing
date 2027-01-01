import sqlite3
DB_PATH = "/app/data/inventory.db"
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    with get_conn() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS stock (product_id TEXT PRIMARY KEY, qty INTEGER NOT NULL)")
        conn.executemany("INSERT OR IGNORE INTO stock (product_id, qty) VALUES (?, ?)", [("p1", 10), ("p2", 0)])
