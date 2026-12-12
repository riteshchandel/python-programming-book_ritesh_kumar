def greet():
    print("Welcome to Python programming!")

def display_message():
    print("  Function execution has started.")
    print("  The function body is running.")

print("Before the call")
display_message()                 # first call
print("Between the calls")
display_message()                 # second call: body runs again
print("After the calls")
greet()
