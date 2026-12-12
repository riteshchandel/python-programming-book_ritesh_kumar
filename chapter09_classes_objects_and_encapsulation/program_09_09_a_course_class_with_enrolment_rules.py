class Course:
    def __init__(self, code, title, capacity):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.students = []

    def add_student(self, name):
        name = name.strip()
        if not name or name in self.students:
            return False
        if len(self.students) >= self.capacity:
            return False
        self.students.append(name)
        return True

    def seats_left(self):
        return self.capacity - len(self.students)

    def __str__(self):
        return (f"{self.code}: {self.title} "
                f"({len(self.students)}/{self.capacity} enrolled)")

python = Course("ICT-104", "Python Programming", 3)
ai = Course("AID-205", "Introduction to AI", 2)

for name in ["Asha", "Ravi", " ", "Asha", "Meera", "Kabir"]:
    print(f"{name!r:8} ->", python.add_student(name))
ai.add_student("Meera")

print(python)
print(ai, "| seats left:", ai.seats_left())
