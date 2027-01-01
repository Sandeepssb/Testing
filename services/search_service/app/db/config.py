import sqlite3
DB_PATH = "/app/data/search.db"
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    with get_conn() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS products (id TEXT PRIMARY KEY, name TEXT NOT NULL, price REAL NOT NULL)")
        conn.executemany("INSERT OR IGNORE INTO products (id, name, price) VALUES (?, ?, ?)", [("p1", "Mechanical Keyboard", 3499.0), ("p2", "4K Monitor", 24999.0)])
