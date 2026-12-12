from functools import lru_cache

def memoize(function):
    cache = {}
    def wrapper(n):
        if n not in cache:
            cache[n] = function(n)
        return cache[n]
    wrapper.cache = cache
    return wrapper

calls = 0
@memoize
def ways(n):
    """Ways to climb n steps taking 1 or 2 steps at a time."""
    global calls
    calls += 1
    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)

print(ways(40), "computed with", calls, "real calls")
print(len(ways.cache), "results cached")

@lru_cache(maxsize=None)
def ways_std(n):
    return 1 if n <= 1 else ways_std(n - 1) + ways_std(n - 2)
print(ways_std(40), ways_std.cache_info())
