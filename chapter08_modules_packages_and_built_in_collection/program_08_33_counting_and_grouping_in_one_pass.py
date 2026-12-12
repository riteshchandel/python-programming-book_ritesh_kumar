from collections import Counter, defaultdict

records = [("Asha", "Python"), ("Ravi", "DBMS"), ("Meera", "Python"),
           ("Kabir", "AI"), ("Neha", "DBMS"), ("Asha", "AI"),
           ("Ravi", "Python")]

course_counts = Counter()
students_by_course = defaultdict(list)
for student, course in records:            # a single pass
    course_counts[course] += 1
    students_by_course[course].append(student)

print("Course popularity:")
for course, n in course_counts.most_common():
    print(f"  {course:7}{n}")
print("Students in each course:")
for course, names in sorted(students_by_course.items()):
    print(f"  {course:7}{', '.join(names)}")
