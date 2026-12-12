import json

students = [
    {"roll": 101, "name": "Asha Verma", "branch": "CSE",
     "marks": [88, 92]},
    {"roll": 102, "name": "Ravi Kumar", "branch": "ECE",
     "marks": [74, 69]},
]
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, indent=2)        # Python -> file

with open("students.json", encoding="utf-8") as f:
    loaded = json.load(f)                   # file -> Python

print(loaded == students, type(loaded).__name__, len(loaded))
for s in loaded:
    print(s["name"], sum(s["marks"]) / len(s["marks"]))
with open("students.json", encoding="utf-8") as f:
    print("".join(f.readlines()[:7]), end="")
