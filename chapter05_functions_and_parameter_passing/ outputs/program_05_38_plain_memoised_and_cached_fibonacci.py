import time
from functools import lru_cache

calls = 0
def fib_naive(n):
    global calls
    calls += 1
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)

def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]

@lru_cache(maxsize=None)
def fib_cached(n):
    return n if n <= 1 else fib_cached(n - 1) + fib_cached(n - 2)

for n in (10, 20, 30):
    calls = 0
    t = time.perf_counter(); v = fib_naive(n)
    t = time.perf_counter() - t
    print(f"n={n}: F(n)={v}, naive calls={calls}, {t:.3f} s")

print(fib_memo(30), fib_cached(30), fib_memo(90))
print(fib_cached.cache_info())
