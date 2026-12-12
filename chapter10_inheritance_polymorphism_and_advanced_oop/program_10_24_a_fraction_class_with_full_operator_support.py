from math import gcd
from functools import total_ordering
import fractions

@total_ordering
class Fraction:
    def __init__(self, num, den=1):
        if den == 0:
            raise ZeroDivisionError("denominator cannot be zero")
        if den < 0:
            num, den = -num, -den
        g = gcd(num, den)
        self.num, self.den = num // g, den // g

    @staticmethod
    def _coerce(value):
        if isinstance(value, Fraction):
            return value
        if isinstance(value, int):
            return Fraction(value)
        return NotImplemented

    def __add__(self, other):
        other = Fraction._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return Fraction(self.num * other.den + other.num * self.den,
                        self.den * other.den)

    __radd__ = __add__

    def __mul__(self, other):
        other = Fraction._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return Fraction(self.num * other.num, self.den * other.den)

    __rmul__ = __mul__

    def __eq__(self, other):
        other = Fraction._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return (self.num, self.den) == (other.num, other.den)

    def __lt__(self, other):
        other = Fraction._coerce(other)
        if other is NotImplemented:
            return NotImplemented
        return self.num * other.den < other.num * self.den

    def __hash__(self):
        return hash((self.num, self.den))

    def __float__(self):
        return self.num / self.den

    def __repr__(self):
        return f"Fraction({self.num}, {self.den})"

    def __str__(self):
        if self.den == 1:
            return str(self.num)
        return f"{self.num}/{self.den}"

a, b = Fraction(1, 3), Fraction(1, 6)
print(a + b, a * b, 2 * a, a + 1)
print(sorted([Fraction(3, 4), a, b, Fraction(2, 4)]))
print(a > b, a == Fraction(2, 6), float(a + b))
print(sum([Fraction(1, n) for n in range(1, 5)]))
print(sum([fractions.Fraction(1, n) for n in range(1, 5)]))  # stdlib
