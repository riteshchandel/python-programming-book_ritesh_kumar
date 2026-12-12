"""Numbered bill with enumerate() and zip(strict=True)."""
items = ["Notebook", "Gel pen (pack)", "Geometry box"]
prices = [45.0, 60.0, 115.0]
quantities = [4, 2, 1]

total = 0
print(f"{'No.':<4}{'Item':<16}{'Qty':>4}{'Amount':>10}")
for serial, (item, price, qty) in enumerate(
        zip(items, prices, quantities, strict=True), start=1):
    amount = price * qty
    total += amount
    print(f"{serial:<4}{item:<16}{qty:>4}{amount:>10.2f}")
print(f"{'Total':<24}{total:>10.2f}")
