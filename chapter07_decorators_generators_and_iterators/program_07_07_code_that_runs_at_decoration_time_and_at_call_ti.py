from functools import wraps

def identify(function):
    print("Applying decorator to", function.__name__)
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Executing", function.__name__)
        return function(*args, **kwargs)
    return wrapper

@identify
def process_data():
    print("Data processed")

print("Function definition has completed")
process_data()
process_data()
