def check_right():
    print("Right operand evaluated")
    return True

print(False and check_right())   # right side skipped
print(True or check_right())     # right side skipped
print(True and check_right())    # right side needed

items = []
if items and items[0] == "Python":
    print("Python is first")
else:
    print("List is empty or has another first item")
