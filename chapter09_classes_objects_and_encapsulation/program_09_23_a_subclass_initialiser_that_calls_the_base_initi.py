class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

class Student(Person):
    def __init__(self, name, phone, enrolment_no, branch):
        super().__init__(name, phone)        # common part
        self.enrolment_no = enrolment_no     # student-only part
        self.branch = branch

s = Student("Kabir", "98xxxxxx10", "0151", "CSE")
print(vars(s))
