def record_marks(student, subject, *marks):
    print(student, "|", subject, "|", marks)

record_marks("Asha", "Python", 82, 91, 88)
record_marks("Ravi", "Maths")

def report(title, *items, separator=" | "):
    print(title + ": " + separator.join(str(i) for i in items))

report("Topics", "Functions", "Loops", "Classes")
report("Topics", "Functions", "Loops", separator=", ")
