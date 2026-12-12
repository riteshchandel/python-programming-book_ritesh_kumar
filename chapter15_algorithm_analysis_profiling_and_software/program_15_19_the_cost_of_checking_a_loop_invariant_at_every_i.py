import timeit

def total_checked(values):
    total = 0
    for i, v in enumerate(values):
        total += v
        assert total == sum(values[:i + 1])     # costs O(i) each time
    return total

def total_plain(values):
    total = 0
    for v in values:
        total += v
    return total

print(f"{'n':>6}{'plain ms':>10}{'checked ms':>12}{'ratio':>8}")
for n in (500, 1000, 2000, 4000):
    data = list(range(n))
    tp = min(timeit.repeat(lambda: total_plain(data), number=5,
                           repeat=3)) / 5 * 1000
    tc = min(timeit.repeat(lambda: total_checked(data), number=1,
                           repeat=3)) * 1000
    print(f"{n:>6}{tp:>10.3f}{tc:>12.1f}{tc / tp:>8.0f}")
