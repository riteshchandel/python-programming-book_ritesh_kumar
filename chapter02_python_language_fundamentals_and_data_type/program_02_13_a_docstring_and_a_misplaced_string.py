def calculate_discount(price, rate):
    """Calculate the discount amount for a given price."""
    return price * rate

def example():
    value = 10
    "This is not the function docstring."
    return value

print(calculate_discount.__doc__)
print(example.__doc__)
