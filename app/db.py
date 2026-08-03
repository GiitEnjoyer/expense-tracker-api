import sqlite3
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    note TEXT,
    date TEXT NOT NULL  -- ISO format, YYYY-MM-DD
);
"""


def connect(db_path="expenses.db"):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute(SCHEMA)
    conn.commit()
    return conn


@contextmanager
def session(db_path="expenses.db"):
    conn = connect(db_path)
    try:
        yield conn
    finally:
        conn.close()


def add_expense(conn, amount, category, date, note=None):
    if amount <= 0:
        raise ValueError("amount must be positive")
    cur = conn.execute(
        "INSERT INTO expenses (amount, category, note, date) VALUES (?, ?, ?, ?)",
        (amount, category.strip().lower(), note, date),
    )
    conn.commit()
    return cur.lastrowid


def delete_expense(conn, expense_id):
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    return cur.rowcount > 0


def list_expenses(conn, month=None):
    if month:
        rows = conn.execute(
            "SELECT * FROM expenses WHERE date LIKE ? ORDER BY date DESC",
            (f"{month}%",),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM expenses ORDER BY date DESC").fetchall()
    return [dict(r) for r in rows]
