import tracemalloc

tracemalloc.start()
before = tracemalloc.take_snapshot()
# 50,000 smart-meter readings kept in two different forms
as_dicts = [{"meter": i % 500, "kwh": i * 0.01} for i in range(50_000)]
as_tuples = [(i % 500, i * 0.01) for i in range(50_000)]
after = tracemalloc.take_snapshot()

for stat in after.compare_to(before, "lineno")[:2]:
    frame = stat.traceback[0]
    print(f"line {frame.lineno}: +{stat.size_diff / 1024:,.0f} KB"
          f" in {stat.count_diff:,} blocks")
current, peak = tracemalloc.get_traced_memory()
print(f"current {current / 2**20:.1f} MB, peak {peak / 2**20:.1f} MB")
tracemalloc.stop()
