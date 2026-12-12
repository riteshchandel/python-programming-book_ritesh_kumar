def calculate_statistics(numbers):
    total = sum(numbers)
    count = len(numbers)
    average = total / count if count else 0
    return total, count, average        # one tuple of three values

result = calculate_statistics([10, 20, 30, 40])
print(result, type(result).__name__)

total, count, average = result          # tuple unpacking
print(total, count, average)

def get_measurements():
    return 10, 20, 30, 40

first, *remaining = get_measurements()
print(first, remaining)

try:
    a, b = calculate_statistics([1, 2])
except ValueError as e:
    print("ValueError:", e)
