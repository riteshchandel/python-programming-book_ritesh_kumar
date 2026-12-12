import math

def readable(seconds):
    for unit, size in (("years", 3.15e7), ("days", 86400),
                       ("hours", 3600), ("min", 60), ("s", 1),
                       ("ms", 1e-3), ("us", 1e-6)):
        if seconds >= size:
            return f"{seconds / size:,.1f} {unit}"
    return f"{seconds * 1e9:,.0f} ns"

growth = {"log2 n": lambda n: math.log2(n), "n": lambda n: n,
          "n log2 n": lambda n: n * math.log2(n),
          "n^2": lambda n: n ** 2, "n^3": lambda n: n ** 3,
          "2^n": lambda n: 2.0 ** n}
sizes = [10, 50, 1000, 10**6]
print(f"{'g(n)':9}" + "".join(f"{'n = ' + format(n, ','):>15}"
                              for n in sizes))
for name, g in growth.items():
    cells = []
    for n in sizes:
        ops = g(n) if name != "2^n" or n <= 1000 else math.inf
        cells.append("too long" if ops == math.inf or ops > 1e25
                     else readable(ops / 1e9))   # 10^9 ops per second
    print(f"{name:9}" + "".join(f"{c:>15}" for c in cells))
