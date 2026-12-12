while True:
    text = input("Enter a quantity from 1 to 100: ")
    try:
        quantity = int(text)
        if 1 <= quantity <= 100:
            break
        print("Quantity must be between 1 and 100.")
    except ValueError:
        print("Enter a whole number.")

print("Accepted quantity:", quantity)
