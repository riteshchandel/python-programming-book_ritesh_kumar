import tracemalloc

def max_with_slice(values):
    largest = values[0]
    for v in values[1:]:                 # the slice copies n - 1 refs
        if v > largest:
            largest = v
    return largest

def max_with_index(values):
    largest = values[0]
    for i in range(1, len(values)):      # no copy
        if values[i] > largest:
            largest = values[i]
    return largest

def peak_kb(func, data):
    tracemalloc.start()
    func(data)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak / 1024

for n in (10_000, 100_000, 1_000_000):
    data = list(range(n))
    print(f"n = {n:>9,}: slice {peak_kb(max_with_slice, data):9.1f} KB"
          f" | index {peak_kb(max_with_index, data):5.1f} KB")
