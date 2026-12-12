class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

room = Rectangle(8, 5)                # a classroom, in metres
hall = Rectangle(20, 12)
print(room.area(), room.perimeter())
print(hall.area(), hall.perimeter())
