def create_message():
    text = "The task is complete"
    def get_message():
        return text
    return get_message

message_function = create_message()    # create_message has ended
print(message_function())              # ...but text is still there

def make_power(exponent):
    return lambda number: number ** exponent

square, cube = make_power(2), make_power(3)
print(square(5), cube(5))
print(square.__code__.co_freevars)
print(square.__closure__[0].cell_contents,
      cube.__closure__[0].cell_contents)
print(square.__code__ is cube.__code__)   # same code, other cells
