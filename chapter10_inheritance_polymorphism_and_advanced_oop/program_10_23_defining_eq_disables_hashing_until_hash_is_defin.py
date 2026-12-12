class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return isinstance(other, Point) and (self.x, self.y) == (
            other.x, other.y)

print(Point.__hash__)                # __eq__ alone disables hashing
try:
    {Point(1, 2)}
except TypeError as e:
    print("TypeError:", e)

class FrozenPoint:
    __slots__ = ("_x", "_y")
    def __init__(self, x, y):
        self._x, self._y = x, y
    x = property(lambda self: self._x)
    y = property(lambda self: self._y)
    def __eq__(self, other):
        return (isinstance(other, FrozenPoint)
                and (self.x, self.y) == (other.x, other.y))
    def __hash__(self):                  # equal objects, equal hashes
        return hash((self.x, self.y))

stations = {FrozenPoint(28.6, 77.2): "Rajiv Chowk"}
print(stations[FrozenPoint(28.6, 77.2)])
