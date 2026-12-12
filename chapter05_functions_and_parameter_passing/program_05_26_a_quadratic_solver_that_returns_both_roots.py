import cmath
import math

def solve_quadratic(a, b, c):
    """Return both roots of ax^2 + bx + c = 0 as a tuple."""
    if a == 0:
        raise ValueError("a must not be zero")
    d = b * b - 4 * a * c
    root = math.sqrt(d) if d >= 0 else cmath.sqrt(d)
    return (-b + root) / (2 * a), (-b - root) / (2 * a)

# A ball thrown upward: height h = 20t - 4.9t^2. When is h = 15 m?
t1, t2 = solve_quadratic(-4.9, 20, -15)
print(f"h = 15 m at t = {min(t1, t2):.2f} s and {max(t1, t2):.2f} s")
print(solve_quadratic(1, -5, 6))
print(solve_quadratic(1, 2, 5))
