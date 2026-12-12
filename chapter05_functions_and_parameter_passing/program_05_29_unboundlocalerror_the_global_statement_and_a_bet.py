import textwrap
counter = 0

def increment_wrong():
    counter += 1             # assignment makes counter local

def increment():
    global counter
    counter += 1

try:
    increment_wrong()
except UnboundLocalError as e:
    print("UnboundLocalError:")
    print(textwrap.fill(str(e), 60, initial_indent="  ",
                        subsequent_indent="  "))

increment()
increment()
print("counter =", counter)

# A clearer design: pass the state in and return the new state
def next_value(current):
    return current + 1

print("next_value(counter) =", next_value(counter))
