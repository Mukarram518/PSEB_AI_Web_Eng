def total_expense(*amounts, budget=5000):
    total = sum(amounts)
    money_left = budget - total

    if total <= budget:
        status = "Within budget"
    else:
        status = "Over budget"

    return (total, money_left, status)
print(total_expense(1200, 800, 2500))
print(total_expense(3000,2500))