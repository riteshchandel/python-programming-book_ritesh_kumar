class Employee:                          # Java-style accessors
    def __init__(self, salary):
        self._salary = salary

    def get_salary(self):
        return self._salary

    def set_salary(self, value):
        if value < 0:
            raise ValueError("salary cannot be negative")
        self._salary = value

e = Employee(40000)
e.set_salary(e.get_salary() + 5000)       # clumsy to read
print(e.get_salary())
