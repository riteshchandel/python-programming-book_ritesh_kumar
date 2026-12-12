from operator import itemgetter, attrgetter, methodcaller
from collections import namedtuple

employees = [{"name": "Asha", "dept": "AI", "salary": 52000},
             {"name": "Ravi", "dept": "IT", "salary": 47000},
             {"name": "Neha", "dept": "AI", "salary": 61000},
             {"name": "Kabir", "dept": "IT", "salary": 47000}]

by_salary = sorted(employees, key=itemgetter("salary"))
print([e["name"] for e in by_salary])
by_dept_pay = sorted(employees, key=itemgetter("dept", "salary"))
print([(e["dept"], e["name"]) for e in by_dept_pay])

Train = namedtuple("Train", "number name departs")
trains = [Train(12951, "Rajdhani", "16:55"),
          Train(12002, "Shatabdi", "06:00"),
          Train(12260, "Duronto", "08:20")]
for t in sorted(trains, key=attrgetter("departs")):
    print(t.departs, t.number, t.name)

print(list(map(methodcaller("title"), ["new delhi", "navi mumbai"])))
