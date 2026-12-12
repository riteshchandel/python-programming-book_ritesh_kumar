def transpose(a):
    return [list(col) for col in zip(*a)]

def multiply(a, b):
    if len(a[0]) != len(b):
        raise ValueError("columns of a must equal rows of b")
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt]
            for row in a]

# units sold (rows: shops, columns: products) and price per product
sales = [[10, 4, 2],
         [ 6, 9, 0]]
prices = [[45],                         # notebook
          [12],                         # pen
          [149]]                        # stapler
print(transpose(sales))
print("revenue per shop:", multiply(sales, prices))
try:
    multiply(sales, sales)
except ValueError as e:
    print("ValueError:", e)
