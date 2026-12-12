def bsearch(items, target, lo=0, hi=None):
    if hi is None:
        hi = len(items) - 1
    if lo > hi:                              # base case: empty range
        return -1
    mid = (lo + hi) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return bsearch(items, target, mid + 1, hi)
    return bsearch(items, target, lo, mid - 1)

prices = [99, 149, 199, 249, 299, 349, 499, 599, 799, 999]
print([bsearch(prices, p) for p in (99, 499, 999, 500)])
print("empty list:", bsearch([], 5))
