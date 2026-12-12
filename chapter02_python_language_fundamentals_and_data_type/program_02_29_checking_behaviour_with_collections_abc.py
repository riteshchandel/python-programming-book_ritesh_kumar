from collections.abc import Mapping, Sequence, Set

print(isinstance([1, 2, 3], Sequence))
print(isinstance((1, 2, 3), Sequence))
print(isinstance({"id": 10}, Mapping))
print(isinstance({1, 2, 3}, Set))
