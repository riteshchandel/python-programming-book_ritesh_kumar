class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

room = Rectangle(8, 5)
print(room.area())                    # the usual call
print(Rectangle.area(room))           # the same call, made explicit

m = room.area                         # a bound method object
print(type(Rectangle.area).__name__, type(m).__name__)
print(m.__self__ is room, m.__func__ is Rectangle.area)
print(m())                            # self is already supplied
print(room.area == room.area, room.area is room.area)
