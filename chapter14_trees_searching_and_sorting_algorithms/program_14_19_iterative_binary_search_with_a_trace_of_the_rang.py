def binary_search(items, target, trace=False):
    lo, hi = 0, len(items) - 1
    while lo <= hi:                  # invariant: target, if present,
        mid = (lo + hi) // 2         # lies in items[lo..hi]
        if trace:
            print(f"   lo={lo:2} hi={hi:2} mid={mid:2}"
                  f" items[mid]={items[mid]}")
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

rolls = [3, 8, 11, 15, 19, 24, 31, 38, 42, 47, 55, 61, 70, 76, 84, 93]
for t in (61, 20):
    print(f"search {t}:")
    print("   result:", binary_search(rolls, t, trace=True))
