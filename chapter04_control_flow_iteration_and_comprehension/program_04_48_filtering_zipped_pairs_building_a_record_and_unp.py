students = ["Asha", "Ravi", "Neha", "Kabir"]
marks = [86, 54, 91, 73]
print([(n, m) for n, m in zip(students, marks) if m >= 70])

header = "roll_no,name,dept,sem".split(",")
row = "21,Isha,AI&DS,4".split(",")
record = dict(zip(header, row))
print(record)

class_records = [[("Asha", 82), ("Ravi", 76)],
                 [("Neha", 91), ("Kabir", 68)]]
print([(name, mark) for group in class_records
       for name, mark in group if mark >= 70])
