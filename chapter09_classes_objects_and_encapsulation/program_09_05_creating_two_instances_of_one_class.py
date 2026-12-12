class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

student_1 = Student("Asha", 21)
student_2 = Student("Ravi", 22)

print(student_1.name, student_1.roll_no)
print(student_2.name, student_2.roll_no)
print(type(student_1).__name__)
print(isinstance(student_2, Student))
print(student_1 is student_2)
