values = [10, 20, 30]
iterator = iter(values)
print(type(values).__name__, type(iterator).__name__)
print(next(iterator), next(iterator), next(iterator))
print(next(iterator, "No more items"))

first = iter(values)
second = iter(values)
print(next(first), next(first), next(second))
print(iter(first) is first)        # an iterator returns itself
