shipping = lambda total: 0 if total >= 499 else 40
sign = lambda n: "positive" if n > 0 else (
                 "negative" if n < 0 else "zero")

for cart in (250, 499, 1200):
    print(f"Cart Rs. {cart}: shipping Rs. {shipping(cart)}")
print([sign(n) for n in (8, -3, 0)])
