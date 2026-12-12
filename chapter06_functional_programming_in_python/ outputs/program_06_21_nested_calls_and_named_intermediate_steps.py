def remove_spaces(text):
    return text.replace(" ", "")

def to_lower(text):
    return text.lower()

def add_prefix(text):
    return "processed_" + text

value = "Functional Programming"
print(add_prefix(to_lower(remove_spaces(value))))   # nested calls

step_1 = remove_spaces(value)                       # named steps
step_2 = to_lower(step_1)
result = add_prefix(step_2)
print(step_1, step_2, result, sep="\n")
