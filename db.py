import sqlite3, datetime

def connect(path="leads.db"):
    conn = sqlite3.connect(path)
    conn.execute("""CREATE TABLE IF NOT EXISTS listings(
        key TEXT PRIMARY KEY, address TEXT, owner TEXT,
        amount REAL, sale_date TEXT, source TEXT, first_seen TEXT)""")
    return conn

def save_new(conn, rows, source):
    """Insert unseen rows, return only the new ones."""
    new = []
    today = datetime.date.today().isoformat()
    for r in rows:
        key = f"{r['address'].lower().strip()}|{r['sale_date']}"
        if conn.execute("SELECT 1 FROM listings WHERE key=?", (key,)).fetchone():
            continue
        conn.execute("INSERT INTO listings VALUES (?,?,?,?,?,?,?)",
                     (key, r["address"], r["owner"], r["amount"], r["sale_date"], source, today))
        new.append(r)
    conn.commit()
    return new
