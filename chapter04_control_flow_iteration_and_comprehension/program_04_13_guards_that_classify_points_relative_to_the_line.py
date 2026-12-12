for point in [(5, 5), (7, 2), (1, 8)]:
    match point:
        case (x, y) if x == y:
            print(point, "lies on the line y = x")
        case (x, y) if x > y:
            print(point, "lies below the line y = x")
        case (x, y):
            print(point, "lies above the line y = x")
