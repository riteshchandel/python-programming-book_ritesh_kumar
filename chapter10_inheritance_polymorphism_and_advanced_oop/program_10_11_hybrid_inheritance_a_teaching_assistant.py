class Person:
    def __init__(self, name, **kwargs):
        super().__init__(**kwargs)
        self.name = name

class Student(Person):
    def __init__(self, roll_no, **kwargs):
        super().__init__(**kwargs)
        self.roll_no = roll_no

class Employee(Person):
    def __init__(self, emp_id, **kwargs):
        super().__init__(**kwargs)
        self.emp_id = emp_id

class TeachingAssistant(Student, Employee):   # hybrid inheritance
    pass

ta = TeachingAssistant(name="Kabir", roll_no=31, emp_id="TA-07")
print(vars(ta))
print([c.__name__ for c in TeachingAssistant.__mro__])
