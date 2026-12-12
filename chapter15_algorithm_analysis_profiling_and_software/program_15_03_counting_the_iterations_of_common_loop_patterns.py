def single(n):
    return sum(1 for i in range(n))

def two_passes(n):
    return sum(1 for i in range(n)) + sum(1 for i in range(n))

def nested(n):
    return sum(1 for i in range(n) for j in range(n))

def triangular(n):
    return sum(1 for i in range(n) for j in range(i))

def fixed_inner(n):
    return sum(1 for i in range(n) for j in range(5))

def doubling(n):
    count, i = 0, 1
    while i < n:
        i *= 2
        count += 1
    return count

patterns = [single, two_passes, fixed_inner, nested, triangular,
            doubling]
print(f"{'pattern':12}" + "".join(f"{n:>10}" for n in (10, 100, 1000)))
for f in patterns:
    print(f"{f.__name__:12}" +
          "".join(f"{f(n):>10,}" for n in (10, 100, 1000)))
