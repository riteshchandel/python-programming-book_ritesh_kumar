class Classroom:                     # faulty design
    students = []                     # ONE list, shared by all

    def admit(self, name):
        self.students.append(name)    # mutates the shared list

cse = Classroom()
ece = Classroom()
cse.admit("Asha")
ece.admit("Ravi")
print(cse.students, ece.students, cse.students is ece.students)

class FixedClassroom:                # corrected design
    def __init__(self):
        self.students = []            # a new list for each object

    def admit(self, name):
        self.students.append(name)

cse = FixedClassroom()
ece = FixedClassroom()
cse.admit("Asha")
ece.admit("Ravi")
print(cse.students, ece.students, cse.students is ece.students)
