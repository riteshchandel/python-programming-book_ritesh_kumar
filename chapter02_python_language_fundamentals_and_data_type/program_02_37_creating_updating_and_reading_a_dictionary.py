student = {"roll_no": 101, "name": "Asha", "marks": 88.5}
print(student["name"])
student["department"] = "AI&DS"
student["marks"] = 90.0
print(student)

print(student.get("cgpa", "Not available"))
for key, value in student.items():
    print(f"{key:10}: {value}")
