from typeguard import typechecked, TypeCheckError

def add_marks(a: int, b: int) -> int:     # hints only
    return a + b

@typechecked
def add_marks_checked(a: int, b: int) -> int:
    return a + b

@typechecked
def department_totals(scores: dict[str, list[int]]) -> dict[str, int]:
    return {dept: sum(marks) for dept, marks in scores.items()}

print("unchecked:", add_marks("4", "5"))  # runs, gives '45'
for call in (lambda: add_marks_checked("4", "5"),
             lambda: department_totals({"AI&DS": "91",
                                        "CSE": [78, 82]})):
    try:
        call()
    except TypeCheckError as e:
        print("TypeCheckError:", e)
print(department_totals({"CSE": [78, 82], "AI&DS": [91, 88]}))
