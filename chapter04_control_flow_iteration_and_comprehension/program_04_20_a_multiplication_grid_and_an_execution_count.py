for row in range(1, 4):
    for column in range(1, 5):
        print(f"{row * column:4}", end="")
    print()                     # finish the row

count = 0
for i in range(3):
    for j in range(4):
        count += 1
print("Inner body executed", count, "times")
