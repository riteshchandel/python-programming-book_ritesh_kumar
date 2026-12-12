class Employee:
    organisation = "Northstar Systems"

emp_a = Employee()
emp_b = Employee()

emp_a.organisation = "Independent Consultant"   # shadows
print(emp_a.organisation)
print(emp_b.organisation)
print(Employee.organisation)

Employee.organisation = "Northstar Technologies"
print(emp_a.organisation, "|", emp_b.organisation)

del emp_a.organisation        # remove the shadow
print(emp_a.organisation)
