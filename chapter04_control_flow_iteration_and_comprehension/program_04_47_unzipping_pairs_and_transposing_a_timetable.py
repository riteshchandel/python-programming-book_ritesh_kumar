pairs = [("Asha", 86), ("Ravi", 91), ("Neha", 88)]
names, marks = zip(*pairs)
print(names)
print(marks)

timetable = [            # rows = days, columns = periods
    ["Python", "Maths", "DBMS"],
    ["AI", "Python", "Lab"],
]
for period, subjects in enumerate(zip(*timetable), start=1):
    print(f"Period {period}: {subjects}")
