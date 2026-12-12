parts = input("Enter three integers: ").split()
if len(parts) != 3:
    print("Exactly three values are required.")
else:
    try:
        a, b, c = map(int, parts)
        print("Sum:", a + b + c, " Average:", (a + b + c) / 3)
    except ValueError:
        print("All values must be integers.")
