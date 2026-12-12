def multiply(a, b):
    return a * b

def calculate_total(price, quantity):
    amount = multiply(price, quantity)
    return amount

result = calculate_total(50, 4)
print(result)
