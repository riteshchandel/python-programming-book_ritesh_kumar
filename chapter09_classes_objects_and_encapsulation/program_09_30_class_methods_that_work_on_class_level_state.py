class Employee:
    organisation = "Northstar Systems"
    headcount = 0

    def __init__(self, name):
        self.name = name
        Employee.headcount += 1

    @classmethod
    def rename_organisation(cls, new_name):
        cls.organisation = new_name          # class-level state

    @classmethod
    def report(cls):
        return f"{cls.organisation}: {cls.headcount} employees"

a, b = Employee("Meera"), Employee("Arun")
Employee.rename_organisation("Northstar Technologies")
print(a.organisation, "|", b.organisation)
print(Employee.report())
print(a.report())                  # also works through an instance
