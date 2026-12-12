student, average = "Aarav", 86.4375
print("Student: " + student + ", Average: " + str(average))
print(f"Student: {student}, Average: {average:.2f}")

length, width = 12, 5
print(f"Area = {length * width}")

price, ratio = 1250.5, 0.82345
print(f"Price: Rs. {price:,.2f}   Completion: {ratio:.1%}")

text = "Python\nProgramming"
print(f"{text!r}")

count = 7
print(f"{count=}  {count * 2 = }")

name = "Python"
print(f"|{name:<12}|{name:>12}|{name:^12}|")
