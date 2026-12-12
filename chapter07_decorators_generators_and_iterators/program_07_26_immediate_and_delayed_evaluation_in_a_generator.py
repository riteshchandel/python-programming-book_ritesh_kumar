def mark(value):
    print("  processing", value)
    return value * 10

gen = (mark(v) for v in [1, 2, 3])
print("generator expression created")
print(next(gen))

try:
    bad_source = (x for x in 42)          # iterable checked at once
except TypeError as e:
    print("TypeError at creation:", e)

ratios = (100 / x for x in [5, 0, 4])     # body checked lazily
print("ratios created without error")
print(next(ratios))
try:
    next(ratios)
except ZeroDivisionError as e:
    print("ZeroDivisionError during iteration:", e)
