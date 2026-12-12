import sys
import tracemalloc

numbers = range(1_000_000)

lazy = filter(lambda n: n % 2 == 0, numbers)
eager = list(filter(lambda n: n % 2 == 0, numbers))
print("filter object:", sys.getsizeof(lazy), "bytes")
print("list object  :", sys.getsizeof(eager), "bytes (pointers only)")

for label, build in (("list", lambda: sum([n for n in numbers
                                          if n % 2 == 0])),
                     ("lazy", lambda: sum(n for n in numbers
                                          if n % 2 == 0))):
    tracemalloc.start()
    total = build()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print(f"{label}: total={total}, peak {peak / 1024:,.1f} KB")
