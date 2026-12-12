try:
    number = int(input("Enter an integer: "))
    print("Double:", number * 2)
except ValueError:
    print("The input must be a valid integer.")
