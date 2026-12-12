class Course:
    def __init__(self, code):
        self.code = code
        self._students = []

    def add_student(self, name):
        if name.strip() and name not in self._students:
            self._students.append(name)

    def students_leaky(self):
        return self._students            # hands out the real list

    def students(self):
        return tuple(self._students)     # a read-only snapshot

c = Course("ICT-104")
c.add_student("Asha")
c.students_leaky().append("")            # bypasses the rules
print(c._students)

c2 = Course("ICT-154")
c2.add_student("Ravi")
view = c2.students()
try:
    view.append("")
except AttributeError as e:
    print("AttributeError:", e)
print(c2._students)
