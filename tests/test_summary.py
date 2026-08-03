# run with: python3 tests/test_summary.py
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.summary import build_summary


def test_empty():
    assert build_summary([]) == {"total": 0.0, "count": 0, "by_category": {}}


def test_single_category():
    expenses = [{"amount": 100, "category": "food"}, {"amount": 50, "category": "food"}]
    result = build_summary(expenses)
    assert result["total"] == 150
    assert result["by_category"]["food"] == 150


def test_multiple_categories():
    expenses = [
        {"amount": 1200, "category": "sport"},
        {"amount": 300, "category": "food"},
        {"amount": 800, "category": "sport"},
    ]
    result = build_summary(expenses)
    assert result["total"] == 2300
    assert result["by_category"]["sport"] == 2000
    assert result["by_category"]["food"] == 300
    assert result["count"] == 3


if __name__ == "__main__":
    test_empty()
    test_single_category()
    test_multiple_categories()
    print("all summary tests passed")
