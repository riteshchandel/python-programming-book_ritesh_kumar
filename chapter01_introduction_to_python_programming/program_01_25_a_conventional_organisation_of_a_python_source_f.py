"""A simple program to calculate the area of a circle."""

import math

PI_VALUE = math.pi

def calculate_area(radius):
    """Return the area of a circle."""
    return PI_VALUE * radius ** 2

def main():
    radius = 5
    print("Area:", round(calculate_area(radius), 2))

if __name__ == "__main__":
    main()
