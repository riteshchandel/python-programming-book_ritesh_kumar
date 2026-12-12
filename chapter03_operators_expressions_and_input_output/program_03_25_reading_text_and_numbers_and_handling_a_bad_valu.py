name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Welcome,", name)
print("Next year, you will be", age + 1)

marks_text = input("Enter marks: ")
try:
    marks = float(marks_text)
    print("Marks:", marks)
except ValueError:
    print("Please enter a valid numeric value.")
