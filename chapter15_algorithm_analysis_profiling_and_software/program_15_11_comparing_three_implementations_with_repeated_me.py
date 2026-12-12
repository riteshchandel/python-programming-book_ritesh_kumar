import statistics, timeit

def squares_loop(n):
    total = 0
    for v in range(n):
        total += v * v
    return total

def squares_generator(n):
    return sum(v * v for v in range(n))

def squares_formula(n):                 # closed form: Theta(1)
    return (n - 1) * n * (2 * n - 1) // 6

n = 50_000
assert squares_loop(n) == squares_generator(n) == squares_formula(n)
print(f"{'version':18}{'min us':>9}{'median us':>11}{'max us':>9}")
for f in (squares_loop, squares_generator, squares_formula):
    runs = timeit.repeat(lambda: f(n), repeat=7, number=20)
    us = [t / 20 * 1e6 for t in runs]           # per call
    print(f"{f.__name__:18}{min(us):>9.1f}"
          f"{statistics.median(us):>11.1f}{max(us):>9.1f}")
