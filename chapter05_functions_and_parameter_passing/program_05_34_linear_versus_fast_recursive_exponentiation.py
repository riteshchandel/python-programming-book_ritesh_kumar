calls = 0

def power_linear(x, n):
    global calls
    calls += 1
    if n == 0:
        return 1
    return x * power_linear(x, n - 1)

def power_fast(x, n):
    global calls
    calls += 1
    if n == 0:
        return 1
    half = power_fast(x, n // 2)
    return half * half if n % 2 == 0 else x * half * half

for n in (10, 100, 900):
    calls = 0; a = power_linear(2, n); c1 = calls
    calls = 0; b = power_fast(2, n); c2 = calls
    print(f"n={n:4}  equal={a == b}  calls: {c1:4} vs {c2}")
