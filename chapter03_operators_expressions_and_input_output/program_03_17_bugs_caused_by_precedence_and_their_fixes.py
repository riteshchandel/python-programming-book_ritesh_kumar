choice = "n"                     # the user typed n for "no"

if choice == "y" or "Y":         # (choice == "y") or "Y"
    print("Saving file...")      # runs for ANY answer
print(choice == "y" or "Y")
print(choice in ("y", "Y"))      # the correct test

x, y = 3, 5
print(not x == y)                # not (x == y)
print(-2 ** 2, (-2) ** 2)        # -(2 ** 2) versus (-2) ** 2
print(1 < 2 == 2)                # (1 < 2) and (2 == 2)
