class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, w):
        self.width = w

    def area(self):
        return self.width * self.height

class Square(Rectangle):                 # "a square is a rectangle"
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, w):              # keep the sides equal
        self.width = self.height = w

def stretch(rect):
    """Doubles the width; callers expect the area to double too."""
    before = rect.area()
    rect.set_width(rect.width * 2)
    return rect.area() / before

print(stretch(Rectangle(3, 4)))           # 2.0, as expected
print(stretch(Square(3)))                 # 4.0: the promise breaks
