quantity = 25
label = "25"

print(type(quantity), type(label))
print(quantity + 5)            # arithmetic addition
print(label + " units")        # string concatenation

print(isinstance(quantity, int))
print(isinstance(quantity, (int, float)))
