import bisect, random, timeit

print(f"{'n':>9}{'linear us':>11}{'binary us':>11}{'set us':>8}")
rng = random.Random(3)
for n in [1_000, 10_000, 100_000, 1_000_000]:
    data = sorted(rng.sample(range(10 * n), n))
    s = set(data)
    targets = [rng.randrange(10 * n) for _ in range(200)]
    t_lin = min(timeit.repeat(
        lambda: [t in data for t in targets[:20]],
        number=1, repeat=3)) / 20
    t_bin = min(timeit.repeat(
        lambda: [bisect.bisect_left(data, t) for t in targets],
        number=20, repeat=5)) / 4000
    t_set = min(timeit.repeat(lambda: [t in s for t in targets],
                              number=20, repeat=5)) / 4000
    print(f"{n:>9,}{t_lin * 1e6:>11.2f}{t_bin * 1e6:>11.3f}"
          f"{t_set * 1e6:>8.3f}")
