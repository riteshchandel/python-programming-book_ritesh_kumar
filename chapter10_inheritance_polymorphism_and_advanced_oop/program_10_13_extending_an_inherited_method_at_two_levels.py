class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary

    def describe(self):
        return f"{self.name}, salary Rs. {self.salary:,}"

class Manager(Employee):
    def __init__(self, name, salary, team):
        super().__init__(name, salary)
        self.team = team

    def describe(self):                   # extends the base version
        base = super().describe()
        return f"{base}, manages {len(self.team)}"

class Director(Manager):
    def describe(self):
        return super().describe() + ", reports to the board"

d = Director("Nisha", 250000, ["Meera", "Arun", "Ravi"])
print(Employee("Arun", 60000).describe())
print(d.describe())
