# run with: python3 tests/test_db.py
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import db


def test_add_and_list():
    conn = db.connect(":memory:")
    db.add_expense(conn, 500, "Sport", "2026-08-01", "гантели")
    db.add_expense(conn, 200, "food", "2026-08-02")
    db.add_expense(conn, 1000, "sport", "2026-07-15")

    august = db.list_expenses(conn, month="2026-08")
    assert len(august) == 2

    everything = db.list_expenses(conn)
    assert len(everything) == 3
    conn.close()


def test_category_is_normalized():
    conn = db.connect(":memory:")
    db.add_expense(conn, 100, "  Sport  ", "2026-08-01")
    row = db.list_expenses(conn)[0]
    assert row["category"] == "sport"
    conn.close()


def test_rejects_non_positive_amount():
    conn = db.connect(":memory:")
    try:
        db.add_expense(conn, -10, "food", "2026-08-01")
        assert False, "should have raised"
    except ValueError:
        pass
    conn.close()


def test_delete():
    conn = db.connect(":memory:")
    expense_id = db.add_expense(conn, 100, "food", "2026-08-01")
    assert db.delete_expense(conn, expense_id) is True
    assert db.delete_expense(conn, expense_id) is False  # already gone
    conn.close()


if __name__ == "__main__":
    test_add_and_list()
    test_category_is_normalized()
    test_rejects_non_positive_amount()
    test_delete()
    print("all db tests passed")
