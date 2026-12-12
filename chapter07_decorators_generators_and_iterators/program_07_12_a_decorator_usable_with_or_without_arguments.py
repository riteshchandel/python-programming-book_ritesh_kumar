from functools import wraps
import time

def timed(function=None, *, unit="ms"):
    scale = {"s": 1, "ms": 1e3, "us": 1e6}[unit]
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            spent = (time.perf_counter() - start) * scale
            print(f"{func.__name__}: {spent:.1f} {unit}")
            return result
        return wrapper
    if function is None:          # used as @timed(...) with options
        return decorator
    return decorator(function)    # used as plain @timed

@timed
def build_list(n):
    return list(range(n))

@timed(unit="us")
def short_task():
    return sum(range(100))

print(len(build_list(1_000_000)), short_task())
