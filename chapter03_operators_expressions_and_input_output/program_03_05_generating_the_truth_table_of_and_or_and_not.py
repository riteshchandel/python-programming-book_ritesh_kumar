from itertools import product

print(f"{'A':6}{'B':6}{'A and B':9}{'A or B':8}{'not A'}")
for a, b in product([False, True], repeat=2):
    print(f"{a!s:6}{b!s:6}{(a and b)!s:9}{(a or b)!s:8}{not a}")
