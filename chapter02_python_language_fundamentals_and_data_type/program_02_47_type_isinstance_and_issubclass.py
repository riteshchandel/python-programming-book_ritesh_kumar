value = True
print(type(value), type(value) is bool)
print(isinstance(value, bool), isinstance(value, int))

def process_count(value):
    """Accept a non-negative integer count, but not a Boolean."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("count must be an integer, not a Boolean")
    if value < 0:
        raise ValueError("count cannot be negative")
    return value

print(process_count(5))
try:
    process_count(True)
except TypeError as error:
    print("Rejected:", error)

print(issubclass(bool, int), issubclass(float, int),
      issubclass(list, object))
