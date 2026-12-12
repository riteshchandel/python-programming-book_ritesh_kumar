def evaluate(records, grading_rule):
    return [(r["name"], grading_rule(r["marks"])) for r in records]

def pass_fail(marks):
    return "Pass" if marks >= 40 else "Fail"

def grade_band(marks):
    for limit, grade in ((80, "A"), (60, "B"), (40, "C")):
        if marks >= limit:
            return grade
    return "F"

students = [{"name": "Asha", "marks": 86},
            {"name": "Ravi", "marks": 37},
            {"name": "Neha", "marks": 72}]
print(evaluate(students, pass_fail))
print(evaluate(students, grade_band))
print(evaluate(students, lambda m: round(m / 10, 1)))   # GPA-like
