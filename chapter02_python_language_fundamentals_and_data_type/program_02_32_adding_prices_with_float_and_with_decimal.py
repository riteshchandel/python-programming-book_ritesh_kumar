from decimal import Decimal

prices = ["0.10", "0.20", "199.99"]

float_total = sum(float(p) for p in prices)
decimal_total = sum(Decimal(p) for p in prices)

print("Using float  :", float_total)
print("Using Decimal:", decimal_total)
