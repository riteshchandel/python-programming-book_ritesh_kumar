def display_values(*args):
    print(args, type(args).__name__, len(args))

display_values(10, 20, 30)
display_values("Python", 3.13, True)
display_values()                     # an empty tuple

def calculate_average(*numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

# Live example: steps walked on each day of a week
print(calculate_average(8200, 10450, 6900, 12010, 9300, 4100, 7600))
print(calculate_average(5, 10))
print(calculate_average())
