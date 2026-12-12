import timeit

def make_classes(k):
    """k classes, each with its own fee() method."""
    return [type(f"Kind{i}", (), {"fee": lambda self, i=i: i})
            for i in range(k)]

def chain_fee(obj, classes):          # if-elif chain on the type
    for i, cls in enumerate(classes):
        if type(obj) is cls:
            return i

print(f"{'types':>6}{'if-chain ns':>13}{'method ns':>11}")
for k in [2, 4, 8, 16, 32, 64]:
    classes = make_classes(k)
    objs = [cls() for cls in classes]
    n = 64_000
    t_chain = min(timeit.repeat(
        lambda: [chain_fee(o, classes) for o in objs],
        number=n // k, repeat=9)) / (n // k * k)
    t_poly = min(timeit.repeat(
        lambda: [o.fee() for o in objs],
        number=n // k, repeat=9)) / (n // k * k)
    print(f"{k:>6}{t_chain * 1e9:>13.1f}{t_poly * 1e9:>11.1f}")
