class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary              # goes through the setter

    @property
    def salary(self):                     # getter
        return self._salary

    @salary.setter
    def salary(self, value):              # setter
        if not isinstance(value, (int, float)):
            raise TypeError("salary must be a number")
        if value < 0:
            raise ValueError("salary cannot be negative")
        self._salary = value

e = Employee("Meera", 40000)
e.salary += 5000                          # reads like an attribute
print(e.salary, vars(e))
for bad in (-1, "fifty"):
    try:
        e.salary = bad
    except (TypeError, ValueError) as err:
        print(type(err).__name__ + ":", err)
try:
    Employee("Arun", -10)                 # constructor is checked too
except ValueError as err:
    print("ValueError:", err)
