import timeit

setup = "data = list(range(100_000))"
tests = {
    "for loop": """
total = 0
for n in data:
    if n % 2 == 0:
        total += n * n""",
    "comprehension": "sum([n * n for n in data if n % 2 == 0])",
    "generator": "sum(n * n for n in data if n % 2 == 0)",
    "map + filter": ("sum(map(lambda n: n * n, "
                     "filter(lambda n: n % 2 == 0, data)))"),
}
for name, stmt in tests.items():
    best = min(timeit.repeat(stmt, setup, number=20, repeat=5))
    print(f"{name:14} {best / 20 * 1000:6.2f} ms per run")
