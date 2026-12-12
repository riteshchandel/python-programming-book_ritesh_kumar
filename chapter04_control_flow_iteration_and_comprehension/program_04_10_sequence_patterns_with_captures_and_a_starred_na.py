for point in [(0, 0), (4, 0), (0, -3), (4, 9)]:
    match point:
        case (0, 0):
            print(point, "origin")
        case (x, 0):
            print(point, "on the x-axis at", x)
        case (0, y):
            print(point, "on the y-axis at", y)
        case (x, y):
            print(point, "general point", x, y)

values = [10, 20, 30, 40]
match values:
    case [first, *middle, last]:
        print("First:", first, "Middle:", middle, "Last:", last)
