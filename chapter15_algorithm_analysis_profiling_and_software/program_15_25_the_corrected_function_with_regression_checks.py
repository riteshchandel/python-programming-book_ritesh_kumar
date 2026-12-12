def bill_total(items, discount_from=500):
    """Canteen bill: 10% off when the total exceeds discount_from."""
    total = sum(price * qty for _, price, qty in items)
    if total > discount_from:
        total *= 0.9
    return round(total, 2)

# regression checks, kept with the program's tests
checks = [([("thali", 120, 3), ("lassi", 40, 2), ("samosa", 15, 6)],
           477.0),                         # the reported failure
          ([], 0),                         # empty order
          ([("tea", 12, 1)], 12),           # single item
          ([("thali", 125, 4)], 500),       # exactly at the limit
          ([("thali", 501, 1)], 450.9)]     # just above the limit
for order, expected in checks:
    assert bill_total(order) == expected, (order, bill_total(order))
print(f"all {len(checks)} regression checks passed")
