import timeit

class GoodKey:
    def __init__(self, n): self.n = n
    def __eq__(self, o): return self.n == o.n
    def __hash__(self): return hash(self.n)

class BadKey(GoodKey):
    def __hash__(self): return 42          # every key collides

print(f"{'keys':>6}{'good hash us':>14}{'constant hash us':>18}")
for n in [250, 500, 1000, 2000, 4000]:
    times = []
    for cls in (GoodKey, BadKey):
        keys = [cls(i) for i in range(n)]
        d = {k: True for k in keys}
        probe = keys[n // 2]
        t = min(timeit.repeat(lambda: d[probe], number=200, repeat=5))
        times.append(t / 200 * 1e6)
    print(f"{n:>6}{times[0]:>14.3f}{times[1]:>18.1f}")
