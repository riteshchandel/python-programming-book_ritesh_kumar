from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self): ...

    @abstractmethod
    def perimeter(self): ...

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return math.pi * self.r ** 2
    def perimeter(self):
        return 2 * math.pi * self.r

try:
    Shape()
except TypeError as e:
    print("TypeError:", e)
c = Circle(7)
print(round(c.area(), 2), round(c.perimeter(), 2))
print(sorted(Shape.__abstractmethods__))
