import json
from datetime import date
from decimal import Decimal

for value in [{1, 2}, date(2026, 11, 14), Decimal("52000.50")]:
    try:
        json.dumps(value)
    except TypeError as e:
        print("TypeError:", e)

print(json.dumps([float("nan"), float("inf")]))  # not valid JSON!
try:
    json.dumps(float("nan"), allow_nan=False)
except ValueError as e:
    print("ValueError:", e)
