try:
    p, q, r = (1, 2)
except ValueError as error:
    print("ValueError:", error)

try:
    p, q = [1, 2, 3]
except ValueError as error:
    print("ValueError:", error)
