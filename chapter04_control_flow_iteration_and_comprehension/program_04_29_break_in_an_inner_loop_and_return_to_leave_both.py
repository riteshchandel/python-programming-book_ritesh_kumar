for row in range(1, 4):
    for column in range(1, 5):
        if column == 3:
            break                 # leaves only the inner loop
        print(f"({row},{column})", end=" ")
    print("<- end of row", row)

def find_product(target):
    """Return the first (row, column) whose product equals target."""
    for row in range(1, 5):
        for column in range(1, 5):
            if row * column == target:
                return row, column    # return leaves both loops
    return None

print("First match for 6:", find_product(6))
print("First match for 7:", find_product(7))
