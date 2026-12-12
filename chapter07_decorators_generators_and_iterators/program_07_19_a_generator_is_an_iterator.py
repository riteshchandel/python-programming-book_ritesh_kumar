def letters():
    yield "A"
    yield "B"
    yield "C"

gen = letters()
print(iter(gen) is gen)            # a generator is its own iterator
print(hasattr(gen, "__next__"))

# What a for loop does behind the scenes
iterator = iter(letters())
while True:
    try:
        item = next(iterator)
    except StopIteration:
        break
    print(item, end=" ")
print()

print(next(letters(), "no value"), next(iter([]), "no value"))
