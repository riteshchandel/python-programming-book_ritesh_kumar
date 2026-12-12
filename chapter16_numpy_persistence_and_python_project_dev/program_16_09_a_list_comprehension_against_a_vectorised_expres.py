import math, timeit
import numpy as np

def aqi_loop(values):                       # pure Python
    return [min(500.0, 1.4 * v + 12.0) for v in values]

def aqi_numpy(values):                      # vectorised
    return np.minimum(500.0, 1.4 * values + 12.0)

print(f"{'n':>9}{'loop us':>12}{'numpy us':>11}{'speed-up':>10}")
rng = np.random.default_rng(1)
for n in (10, 100, 1_000, 10_000, 100_000, 1_000_000):
    arr = rng.uniform(20, 400, n)
    lst = arr.tolist()
    assert np.allclose(aqi_loop(lst), aqi_numpy(arr))
    t = []
    for f, data in ((aqi_loop, lst), (aqi_numpy, arr)):
        timer = timeit.Timer(lambda: f(data))
        k = timer.autorange()[0]
        t.append(min(timer.repeat(5, k)) / k * 1e6)
    print(f"{n:>9,}{t[0]:>12.1f}{t[1]:>11.1f}{t[0] / t[1]:>10.1f}")
