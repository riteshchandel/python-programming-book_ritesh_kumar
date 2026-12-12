def f(n):
    return 3 * n * n + 5 * n + 8

N = range(1, 100_001)
print("16n^2 is an upper bound from n = 1:",
      all(f(n) <= 16 * n * n for n in N))
print(" 3n^2 is a lower bound from n = 1:",
      all(3 * n * n <= f(n) for n in N))
for c in (16, 5, 4, 3.5, 3.1):
    n0 = next(n for n in N if all(f(m) <= c * m * m
                                  for m in range(n, n + 1000)))
    print(f"c = {c:>4}: f(n) <= c*n^2 for all n >= {n0}")
print("ratio f(n)/n^2:", [round(f(n) / n**2, 4)
                          for n in (1, 10, 100, 1000, 10**6)])
