records = [
    {"name": "Asha", "attendance": 88, "marks": 76},
    {"name": "Ravi", "attendance": 72, "marks": 81},
    {"name": "Meera", "attendance": 95, "marks": 91},
    {"name": "Kabir", "attendance": 84, "marks": 48},
]

eligible = [
    record["name"]
    for record in records
    if record["attendance"] >= 75 and record["marks"] >= 50
]
print(eligible)
