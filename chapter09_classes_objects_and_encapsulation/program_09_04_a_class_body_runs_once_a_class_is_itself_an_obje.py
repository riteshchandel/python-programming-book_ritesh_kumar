class Student:
    print("The class body is running")   # runs once, at definition
    college = "ADGIPS"

    def greet(self):
        print("This line runs only when greet() is called")

print(Student)
print(type(Student))
print(Student.__name__, Student.college)
print(type(Student.greet).__name__)      # a plain function object
