import timeit

for n in (1_000, 10_000, 100_000):
    t_list = timeit.timeit("q.insert(0, 1); q.pop(0)",
                           f"q = list(range({n}))", number=2000)
    t_deque = timeit.timeit("q.appendleft(1); q.popleft()",
                            f"from collections import deque; "
                            f"q = deque(range({n}))", number=2000)
    print(f"n={n:>7,}: list {t_list / 2000 * 1e6:7.2f} us, "
          f"deque {t_deque / 2000 * 1e6:.3f} us per operation pair")
