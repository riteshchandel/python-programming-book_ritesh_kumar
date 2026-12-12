from itertools import islice

def fibonacci():
    """Yield the Fibonacci numbers forever."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(islice(fibonacci(), 15)))

for f in fibonacci():               # stop as soon as we pass a crore
    if f > 10_000_000:
        print("First Fibonacci number above 1 crore:", f)
        break
