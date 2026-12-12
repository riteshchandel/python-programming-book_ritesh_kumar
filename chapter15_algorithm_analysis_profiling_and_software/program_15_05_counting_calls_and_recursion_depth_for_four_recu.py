import functools
calls = depth = deepest = 0

def track(f):                       # counts calls and nesting depth
    @functools.wraps(f)
    def wrapper(n):
        global calls, depth, deepest
        calls += 1
        depth += 1
        deepest = max(deepest, depth)
        try:
            return f(n)
        finally:
            depth -= 1
    return wrapper

@track
def minus_one(n):            # T(n) = T(n - 1) + c
    return 0 if n <= 0 else 1 + minus_one(n - 1)

@track
def halve(n):                # T(n) = T(n/2) + c
    return 0 if n <= 1 else 1 + halve(n // 2)

@track
def two_halves(n):           # T(n) = 2T(n/2) + c
    return 1 if n <= 1 else two_halves(n // 2) + two_halves(n - n // 2)

@track
def fib(n):                  # T(n) = T(n - 1) + T(n - 2) + c
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

print(f"{'function':11}{'n':>6}{'calls':>12}{'max depth':>11}")
for f, sizes in ((minus_one, (100, 400)), (halve, (100, 10**6)),
                 (two_halves, (100, 10**4)), (fib, (10, 20, 25))):
    for n in sizes:
        calls = deepest = 0
        f(n)
        print(f"{f.__name__:11}{n:>6}{calls:>12,}{deepest:>11,}")
