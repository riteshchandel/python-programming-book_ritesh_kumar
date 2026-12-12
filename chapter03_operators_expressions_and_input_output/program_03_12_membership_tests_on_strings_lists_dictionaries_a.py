print("data" in "data science", "Data" in "data science")
print("cat" in "education")

subjects = ["Python", "AI", "Statistics"]
print("AI" in subjects, "Networks" not in subjects)

student = {"roll_no": 21, "name": "Asha", "marks": 88}
print("name" in student)               # dictionaries test keys
print("Asha" in student)
print("Asha" in student.values())

even_numbers = range(0, 20, 2)
print(12 in even_numbers, 13 in even_numbers)
