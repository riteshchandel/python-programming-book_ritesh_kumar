# Style 1: a special return value signals failure
def find_index(items, target):
    for i, x in enumerate(items):
        if x == target:
            return i
    return -1                        # "not found"

stations = ["Rajiv Chowk", "Kashmere Gate", "Hauz Khas"]
i = find_index(stations, "Saket")
print(stations[i])                   # -1 is valid: wrong answer

# Style 2: an exception cannot be ignored by accident
try:
    i = stations.index("Saket")
    print(stations[i])
except ValueError as e:
    print("ValueError:", e)
