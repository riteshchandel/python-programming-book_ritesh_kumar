values = [5, -2, 8, 0, 13, 4]

for target in (13, 7):
    for value in values:
        if value < 0:
            continue              # skip invalid readings
        if value == target:
            print(target, "-> found")
            break
    else:
        print(target, "-> not found (continue does not stop else)")
