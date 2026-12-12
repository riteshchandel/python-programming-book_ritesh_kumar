import functools, random
from collections import Counter

def ensures_sorted_permutation(func):
    """Runtime check: output is ordered and has the same items."""
    @functools.wraps(func)
    def wrapper(items):
        result = func(items)
        if not all(a <= b for a, b in zip(result, result[1:])):
            raise RuntimeError(f"{func.__name__}: output not sorted")
        if Counter(result) != Counter(items):
            raise RuntimeError(f"{func.__name__}: items lost or added")
        return result
    return wrapper

@ensures_sorted_permutation
def fast_sort(items):            # a "clever" optimisation with a bug
    return sorted(set(items))

print(fast_sort([42, 7, 19]))
scores = [random.Random(2).randint(0, 10) for _ in range(12)]
try:
    fast_sort(scores)
except RuntimeError as e:
    print("caught:", e)
