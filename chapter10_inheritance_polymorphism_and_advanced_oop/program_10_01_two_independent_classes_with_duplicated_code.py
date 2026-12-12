class Student:
    def __init__(self, name, email, roll_no):
        self.name = name
        self.email = email
        self.roll_no = roll_no

    def contact(self):
        return f"{self.name} <{self.email}>"

class Faculty:
    def __init__(self, name, email, department):
        self.name = name              # repeated
        self.email = email            # repeated
        self.department = department

    def contact(self):                # repeated word for word
        return f"{self.name} <{self.email}>"

print(Student("Asha", "asha@adgips.ac.in", 21).contact())
print(Faculty("Dr. Rao", "rao@adgips.ac.in", "CSE").contact())
