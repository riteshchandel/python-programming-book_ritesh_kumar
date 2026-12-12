import random

def partition(a, lo, hi, counter):
    pivot = a[hi]                          # Lomuto scheme: last item
    i = lo
    for j in range(lo, hi):
        counter[0] += 1
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]               # pivot to its final place
    return i

def quick_sort(a, rng=None):
    a, counter = list(a), [0]
    stack = [(0, len(a) - 1)]               # explicit stack: no deep
    while stack:                            # recursion on bad inputs
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        if rng:                             # random pivot: swap to end
            k = rng.randint(lo, hi)
            a[k], a[hi] = a[hi], a[k]
        p = partition(a, lo, hi, counter)
        stack += [(lo, p - 1), (p + 1, hi)]
    return a, counter[0]

data = [38, 27, 43, 3, 9, 82, 10]
print(quick_sort(data))
n = 2000
for name, d in [("random", random.Random(1).sample(range(n), n)),
                ("sorted", list(range(n)))]:
    print(f"{name:7} last-item pivot {quick_sort(d)[1]:>9,} | "
          f"random pivot {quick_sort(d, random.Random(5))[1]:>7,}")
