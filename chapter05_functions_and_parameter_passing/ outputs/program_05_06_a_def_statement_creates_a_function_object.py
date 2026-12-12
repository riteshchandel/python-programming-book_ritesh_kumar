def display_welcome():
    message = "Welcome to the Python course"
    print(message)

# def has created a function object and bound it to a name
print(type(display_welcome))
print(display_welcome.__name__)
print(callable(display_welcome))

display_welcome()                   # now the body runs

# A second def with the same name simply rebinds the name
def display_welcome():
    print("Version 2 of the function")

display_welcome()
