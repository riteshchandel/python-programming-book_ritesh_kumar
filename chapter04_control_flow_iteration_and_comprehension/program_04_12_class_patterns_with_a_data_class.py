from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float

for point in (Point(0, 0), Point(3, 0), Point(2, 5)):
    match point:
        case Point(0, 0):
            print("Origin")
        case Point(x, 0):
            print("On the x-axis at", x)
        case Point(x=x_value, y=y_value):
            print("General point:", x_value, y_value)

print(Point.__match_args__)
