class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_pay(self):
        return 12 * self.salary

    def describe(self):
        return f"{self.name}: Rs. {self.annual_pay():,} a year"

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
        self.team = []                       # new attribute

    def add_member(self, emp):               # new method
        self.team.append(emp)

    def annual_pay(self):                    # overridden method
        return super().annual_pay() + self.bonus

dev = Employee("Arun", 60000)
lead = Manager("Meera", 90000, 150000)
lead.add_member(dev)
for person in (dev, lead):
    print(person.describe())                 # describe() is shared
print(len(lead.team), "team member")
