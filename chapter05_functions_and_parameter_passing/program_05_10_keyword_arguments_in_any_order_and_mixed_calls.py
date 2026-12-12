def create_profile(name, age, department):
    print(name, age, department)

create_profile(name="Meera", age=20, department="AI&DS")
create_profile(department="CSE", name="Kabir", age=21)
create_profile("Ravi", department="IT", age=19)     # mixed

# A positional argument may not follow a keyword argument
try:
    call = 'create_profile(name="Meera", 20, "CSE")'
    compile(call, "<call>", "eval")
except SyntaxError as e:
    print("SyntaxError:", e.msg)
