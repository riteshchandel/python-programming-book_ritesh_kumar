from operator import attrgetter, itemgetter
from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    dept: str
    salary: int

staff = [Employee("Asha", "IT", 82000),
         Employee("Ravi", "HR", 61000),
         Employee("Meera", "IT", 95000),
         Employee("Kabir", "HR", 61000),
         Employee("Nisha", "Finance", 78000)]

marks = [72, 91, 45, 88]
print(sorted(marks), marks)                   # new list, original kept
marks.sort(reverse=True)                      # in place, returns None
print(marks)

by_salary = sorted(staff, key=attrgetter("salary"), reverse=True)
print([e.name for e in by_salary])

# department ascending, then salary descending, in one pass ...
one = sorted(staff, key=lambda e: (e.dept, -e.salary))
# ... or in two stable passes: secondary key first
two = sorted(sorted(staff, key=attrgetter("salary"), reverse=True),
             key=attrgetter("dept"))
print([f"{e.dept}:{e.name}" for e in one], one == two)
fruits = ["banana", "apple", "Cherry"]
print(sorted(fruits), sorted(fruits, key=str.lower))
print(sorted({"Delhi": 3, "Agra": 7, "Pune": 5}.items(),
             key=itemgetter(1)))
