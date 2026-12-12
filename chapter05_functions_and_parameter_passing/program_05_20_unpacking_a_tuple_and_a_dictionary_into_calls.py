def calculate_total(price, quantity, discount):
    return price * quantity * (1 - discount)

values = (500, 2, 0.10)
options = {"price": 500, "quantity": 2, "discount": 0.10}
print(calculate_total(*values))       # same as (500, 2, 0.10)
print(calculate_total(**options))     # keys become keywords

parts = (1, 10)
print(list(range(*parts, 3)))         # range(1, 10, 3)

marks = [72, 85, 91]
print(*marks, sep=" / ")              # print(72, 85, 91, sep=...)

try:
    calculate_total(*values, price=400)
except TypeError as e:
    print("TypeError:", e)
