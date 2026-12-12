def greet(name, message="Welcome"):
    print(f"{message}, {name}!")

greet("Asha")                       # default is used
greet("Ravi", "Good morning")       # default is replaced
print(greet.__defaults__)

# A required parameter may not follow a defaulted one
try:
    compile("def amount(quantity=1, price): pass", "<def>", "exec")
except SyntaxError as e:
    print("SyntaxError:")
    print("  ", e.msg)
