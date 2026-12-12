import sys

items = []
last = sys.getsizeof(items)
print(f"{'length':>6}{'bytes':>7}{'capacity':>10}")
print(f"{0:>6}{last:>7}{0:>10}")
for n in range(1, 65):
    items.append(n)
    size = sys.getsizeof(items)
    if size != last:                      # the array was reallocated
        capacity = (size - sys.getsizeof([])) // 8
        print(f"{n:>6}{size:>7}{capacity:>10}")
        last = size
