def announce(function):
    def wrapper(*args, **kwargs):
        print(f"-> {function.__name__}{args} {kwargs}")
        result = function(*args, **kwargs)
        print(f"<- {function.__name__} returned {result!r}")
        return result
    return wrapper

def forgetful(function):                 # a common mistake
    def wrapper(*args, **kwargs):
        function(*args, **kwargs)        # result is thrown away
    return wrapper

def add(a, b):
    return a + b

def welcome(name, message="Welcome"):
    return f"{message}, {name}!"

add = announce(add)
welcome = announce(welcome)
add(10, 20)
welcome("Anita")
welcome(name="Rahul", message="Good morning")

def square(x):
    return x * x
print("forgetful decorator:", forgetful(square)(7))
