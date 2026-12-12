import timeit
from collections import deque

print(f"{'items':>8}{'list.pop(0) ms':>16}{'deque.popleft() ms':>20}")
for n in [10_000, 20_000, 40_000, 80_000, 160_000]:
    t_list = min(timeit.repeat(
        "while q: q.pop(0)", f"q = list(range({n}))",
        number=1, repeat=3))
    t_deque = min(timeit.repeat(
        "while q: q.popleft()",
        f"from collections import deque; q = deque(range({n}))",
        number=1, repeat=3))
    print(f"{n:>8}{t_list * 1e3:>16.1f}{t_deque * 1e3:>20.2f}")
