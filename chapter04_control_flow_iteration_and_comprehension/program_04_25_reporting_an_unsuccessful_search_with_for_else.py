numbers = [14, 21, 28, 35, 42]

for target in (30, 28):
    for number in numbers:
        if number == target:
            print(target, "-> target found")
            break
    else:
        print(target, "-> target not found")
