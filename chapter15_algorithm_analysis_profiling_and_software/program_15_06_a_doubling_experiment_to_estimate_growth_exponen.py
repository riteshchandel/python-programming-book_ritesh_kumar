import math, random, timeit

def total(values):                       # one pass: Theta(n)
    t = 0
    for v in values:
        t += v
    return t

def equal_pairs(values):                 # all pairs: Theta(n^2)
    count = 0
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] == values[j]:
                count += 1
    return count

def seconds(f, data):
    timer = timeit.Timer(lambda: f(data))
    number = timer.autorange()[0]          # enough runs for >= 0.2 s
    return min(timer.repeat(repeat=5, number=number)) / number

rng = random.Random(1)
print(f"{'n':>6}{'total ms':>11}{'pairs ms':>11}{'sorted ms':>11}")
prev = None
for n in [1000, 2000, 4000, 8000]:
    data = [rng.random() for _ in range(n)]
    row = [seconds(f, data) * 1000 for f in (total, equal_pairs,
                                              sorted)]
    print(f"{n:>6}" + "".join(f"{t:>11.3f}" for t in row))
    if prev:
        k = [math.log2(b / a) for a, b in zip(prev, row)]
        print(f"{'':6}" + "".join(f"{'k=' + format(x, '.2f'):>11}"
                                  for x in k))
    prev = row
