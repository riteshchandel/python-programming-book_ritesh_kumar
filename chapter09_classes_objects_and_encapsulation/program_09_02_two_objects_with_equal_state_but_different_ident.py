class Student:
    def __init__(self, name, roll_number):
        self.name = name                  # state
        self.roll_number = roll_number    # state

    def introduce(self):                  # behaviour
        return f"I am {self.name} ({self.roll_number})."

student_a = Student("Asha", 21)
student_b = Student("Asha", 21)

print(student_a.introduce())
print(student_a is student_b)        # two identities
print(student_a == student_b)        # default == compares identity
print(id(student_a) != id(student_b))
