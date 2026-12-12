def average(marks):
    return sum(marks) / len(marks)

def report(student, marks):
    print(f"{student}: average {average(marks):.1f}")

report("Asha", [78, 85, 91])
report("Ravi", [])                    # no marks entered yet
print("Report complete")              # never reached
