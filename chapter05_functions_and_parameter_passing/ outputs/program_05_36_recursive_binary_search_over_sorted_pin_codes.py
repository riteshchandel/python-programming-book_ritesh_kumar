def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1                          # base case: not found
    middle = (low + high) // 2
    print(f"  search [{low}..{high}], middle {middle}"
          f" -> {values[middle]}")
    if values[middle] == target:
        return middle                      # base case: found
    if target < values[middle]:
        return binary_search(values, target, low, middle - 1)
    return binary_search(values, target, middle + 1, high)

pins = [110001, 122001, 160017, 201301, 226010, 302017,
        400001, 500081, 560034, 600036, 700091, 751024]
print("Index:", binary_search(pins, 560034))
print("Index:", binary_search(pins, 380015))
