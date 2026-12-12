def announce(function):
    def wrapper():
        print("Starting the operation")
        result = function()
        print("The operation has finished")
        return result
    return wrapper

def display_message():
    print("Processing a request")

print("Before decoration:", display_message.__name__)
display_message = announce(display_message)      # rebind the name
print("After decoration :", display_message.__name__)
display_message()
