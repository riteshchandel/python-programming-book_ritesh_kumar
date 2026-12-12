class Employee:
    def __init__(self, employee_id, name):
        self._employee_id = employee_id
        self.name = name

    @property
    def employee_id(self):                # getter only: read-only
        return self._employee_id

e = Employee("E101", "Meera")
print(e.employee_id)
try:
    e.employee_id = "E999"
except AttributeError as err:
    print("AttributeError:", err)
e._employee_id = "E999"                   # still possible: convention
print(e.employee_id)
