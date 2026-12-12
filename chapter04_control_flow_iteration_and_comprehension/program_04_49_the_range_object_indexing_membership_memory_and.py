sequence = range(1, 1_000_001)
print(sequence[0], sequence[-1], len(sequence))
print(500_000 in sequence)

import sys
print(sys.getsizeof(sequence), "bytes for the range object")
print(sys.getsizeof(list(sequence)), "bytes for the equivalent list")

print(list(range(3, 9, 2)), list(range(9, 2, -2)), list(range(4, 4)))
try:
    range(1, 10, 0)
except ValueError as error:
    print("ValueError:", error)
