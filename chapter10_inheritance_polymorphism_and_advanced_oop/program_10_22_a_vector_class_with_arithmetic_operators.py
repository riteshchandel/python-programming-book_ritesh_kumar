import math

class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):                    # vector * number
        if not isinstance(k, (int, float)):
            return NotImplemented
        return Vector(self.x * k, self.y * k)

    __rmul__ = __mul__                       # number * vector

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):                       # length of the vector
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

wind = Vector(3, 4)                          # km/h east, north
drone = Vector(10, 0)
print(drone + wind, drone - wind, -wind)
print(wind * 2, 2 * wind, abs(wind))
print(drone + wind == Vector(13, 4))
try:
    drone + 5
except TypeError as e:
    print("TypeError:", e)
