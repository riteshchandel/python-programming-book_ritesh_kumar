values = (10, 20, 30)
print(list(values), set(values), tuple(list(values)))

numbers = [4, 2, 4, 1, 2]
print(sorted(set(numbers)))

pairs = [("name", "Asha"), ("semester", 4)]
student = dict(pairs)
print(student)
print(dict(student, department="AI&DS"))

record = {"id": 101, "name": "Kabir"}
print(list(record), list(record.values()), list(record.items()))
