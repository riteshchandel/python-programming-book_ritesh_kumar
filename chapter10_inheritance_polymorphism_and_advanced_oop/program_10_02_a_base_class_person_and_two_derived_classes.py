class Person:                         # base class
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def contact(self):
        return f"{self.name} <{self.email}>"

class Student(Person):                # derived class
    def __init__(self, name, email, roll_no):
        super().__init__(name, email)  # reuse Person's set-up
        self.roll_no = roll_no

class Faculty(Person):
    def __init__(self, name, email, department):
        super().__init__(name, email)
        self.department = department

s = Student("Asha", "asha@adgips.ac.in", 21)
f = Faculty("Dr. Rao", "rao@adgips.ac.in", "CSE")
print(s.contact())                    # inherited method
print(f.contact(), "|", f.department)
print(isinstance(s, Person), isinstance(s, Faculty))
print(issubclass(Student, Person), Student.__bases__)
print(Person.__bases__)               # every class derives from object
