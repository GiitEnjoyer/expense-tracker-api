def build_summary(expenses):
    """expenses is a list of dicts with 'amount' and 'category'. Pure function,
    no db/http here on purpose so it's trivial to unit test."""
    total = 0.0
    by_category = {}

    for e in expenses:
        total += e["amount"]
        cat = e["category"]
        by_category[cat] = round(by_category.get(cat, 0) + e["amount"], 2)

    return {
        "total": round(total, 2),
        "count": len(expenses),
        "by_category": by_category,
    }
