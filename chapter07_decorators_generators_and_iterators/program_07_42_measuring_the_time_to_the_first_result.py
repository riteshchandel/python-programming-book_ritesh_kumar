import time

def slow_square(n):
    return n * n

for n in (10_000, 1_000_000):
    t = time.perf_counter()
    first_eager = [slow_square(k) for k in range(n)][0]
    eager = (time.perf_counter() - t) * 1000

    t = time.perf_counter()
    first_lazy = next(slow_square(k) for k in range(n))
    lazy = (time.perf_counter() - t) * 1000
    print(f"n={n:>9,}: first result eager {eager:8.3f} ms, "
          f"lazy {lazy:.4f} ms")
