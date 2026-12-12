class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
        return self                   # wrong: must return None

try:
    p = Point(2, 3)
except TypeError as e:
    print("TypeError:", e)
