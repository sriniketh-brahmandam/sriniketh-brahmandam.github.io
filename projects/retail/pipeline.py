"""Local synthetic retail ETL; no network or AWS credentials."""
import csv
import sqlite3
from pathlib import Path

def run(source, target):
    with open(source, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    records = [(r["order_id"], r["category"], int(r["quantity"]), int(r["unit_price_cents"])) for r in rows]
    if any(q <= 0 or p < 0 for _, _, q, p in records):
        raise ValueError("Invalid quantity or price")
    with sqlite3.connect(target) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS orders (order_id TEXT PRIMARY KEY, category TEXT NOT NULL, quantity INTEGER, unit_price_cents INTEGER)")
        conn.execute("DELETE FROM orders")
        conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", records)
        return conn.execute("SELECT category, SUM(quantity * unit_price_cents) FROM orders GROUP BY category ORDER BY category").fetchall()

if __name__ == "__main__":
    print(run(Path(__file__).with_name("orders.csv"), "retail.db"))
