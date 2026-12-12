iterator = iter([2, 4, 6])
while True:
    try:
        value = next(iterator)
    except StopIteration:
        break
    print(value, end=" ")
print("<- what a for loop does behind the scenes")
