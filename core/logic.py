def get_max_expense(expenses):
    return max((e.get("amount", 0) for e in expenses), default=0)


def get_daily_average(total, current_day):
    return round(total / max(current_day, 1), 2)


def get_category_breakdown(expenses, categories):
    breakdown = []
    for cat in categories:
        total = sum(
            e["amount"]
            for e in expenses
            if e["category"] == cat["id"]
        )
        if total > 0:
            breakdown.append((cat, total))

    breakdown.sort(key=lambda x: x[1], reverse=True)
    return breakdown
