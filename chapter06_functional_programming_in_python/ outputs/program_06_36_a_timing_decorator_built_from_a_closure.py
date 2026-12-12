import functools
import time

def timed(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        ms = (time.perf_counter() - start) * 1000
        print(f"{function.__name__} took {ms:.2f} ms")
        return result
    return wrapper

@timed
def total_of_squares(n):
    """Return 1^2 + 2^2 + ... + n^2."""
    return sum(i * i for i in range(1, n + 1))

print(total_of_squares(100_000))
print(total_of_squares.__name__, "|", total_of_squares.__doc__)
