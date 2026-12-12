class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, I am {self.name}"

class Employee(Person):
    def __init__(self, name, emp_id):
        super().__init__(name)
        self.emp_id = emp_id

    def badge(self):
        return f"[{self.emp_id}] {self.name}"

class Manager(Employee):
    def __init__(self, name, emp_id, team_size):
        super().__init__(name, emp_id)
        self.team_size = team_size

    def summary(self):
        return f"{self.badge()} leads {self.team_size} people"

m = Manager("Meera", "E204", 8)
print(m.greet())                  # two levels up: Person
print(m.badge())                  # one level up: Employee
print(m.summary())                # Manager itself
print([c.__name__ for c in Manager.__mro__])
print(isinstance(m, Person), issubclass(Manager, Employee))
