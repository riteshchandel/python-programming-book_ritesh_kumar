def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

gen = count_up_to(5)
print(type(gen).__name__, gen.__name__)
for value in gen:
    print(value, end=" ")
print()
