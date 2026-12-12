def sum_natural(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    return n + sum_natural(n - 1)

def gcd(a, b):
    print(f"  gcd({a}, {b})")
    if b == 0:
        return abs(a)
    return gcd(b, a % b)

def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)

print(sum_natural(5), sum_natural(100), 100 * 101 // 2)
print("GCD =", gcd(1071, 462))
print(digit_sum(2026), digit_sum(0), digit_sum(987654321))
