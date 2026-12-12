from functools import reduce

cart = [
    {"item": "Headphones", "price": 1499, "qty": 1, "in_stock": True},
    {"item": "USB cable",  "price": 249,  "qty": 2, "in_stock": True},
    {"item": "Power bank", "price": 1899, "qty": 1, "in_stock": False},
    {"item": "Mouse pad",  "price": 199,  "qty": 3, "in_stock": True},
]

available = filter(lambda line: line["in_stock"], cart)
amounts = map(lambda line: line["price"] * line["qty"], available)
subtotal = reduce(lambda total, amt: total + amt, amounts, 0)

discount = 0.10 if subtotal >= 2000 else 0
payable = round(subtotal * (1 - discount) * 1.18, 2)
print("Subtotal:", subtotal)
print("Discount:", f"{discount:.0%}")
print("Payable incl. 18% GST:", payable)
