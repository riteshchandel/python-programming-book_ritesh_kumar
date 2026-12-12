from functools import wraps

def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"
    return greet

say_hello = make_greeter("Hello")
print(say_hello("Anita"), say_hello.__closure__[0].cell_contents)

def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper

@announce
def calculate_area(length, width):
    return length * width

print(calculate_area.__code__.co_name)        # really the wrapper
print(calculate_area.__code__.co_freevars)    # it closes over function
original = calculate_area.__closure__[0].cell_contents
print(original.__name__, original is calculate_area.__wrapped__)
