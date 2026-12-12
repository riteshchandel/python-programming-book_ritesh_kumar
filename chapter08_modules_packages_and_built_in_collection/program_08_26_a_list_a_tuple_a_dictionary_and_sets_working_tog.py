student_order = [101, 102, 103]                         # list
course_offerings = ("Python", "DBMS", "Statistics")     # tuple
students = {                                            # dict
    101: {"name": "Asha", "courses": {"Python", "DBMS"}},
    102: {"name": "Ravi", "courses": {"Python", "Statistics"}},
    103: {"name": "Meera", "courses": {"DBMS", "Statistics"}},
}

for sid in student_order:
    record = students[sid]
    print(sid, record["name"], sorted(record["courses"]))

all_courses = set()                                     # set
for record in students.values():
    all_courses |= record["courses"]
print("Selected:", sorted(all_courses))
print("All valid:", all_courses <= set(course_offerings))
