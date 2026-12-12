from functools import wraps

def plain(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper

def careful(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper

@plain
def area_a(length, width):
    """Return the area of a rectangle."""
    return length * width

@careful
def area_b(length, width):
    """Return the area of a rectangle."""
    return length * width

print(area_a.__name__, "|", area_a.__doc__)
print(area_b.__name__, "|", area_b.__doc__)
print(area_b(5, 4), area_b.__wrapped__(5, 4))
print(area_b.__wrapped__.__name__, area_b is area_b.__wrapped__)
