print("Student {} scored {} marks.".format("Aarav", 91))

template = "{0} obtained {1} marks. {0} is eligible."
print(template.format("Aarav", 91))

report = "Name: {name}, Average: {average:.2f}"
print(report.format(name="Aarav", average=86.4375))

value = 1234567.891
print("{:,.2f}".format(value))
print("[{:>14.2f}]".format(value))
